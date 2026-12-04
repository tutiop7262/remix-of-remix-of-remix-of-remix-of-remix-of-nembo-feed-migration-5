from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import binary_fill_holes, gaussian_filter, label

ROOT = Path(__file__).resolve().parents[2]
W, H = 2160, 3840

# Slide 18 already contains the approved braid background and plaque geometry.
base = Image.open(ROOT / 'public/ggs-story/ggs-story-18-massage.png').convert('RGB')
previous = Image.open(ROOT / 'public/ggs-story/ggs-story-17-nail-art.png').convert('RGB')

# Recover the exact arch opening by comparing the two approved slides. Their
# background is identical; only the photos differ inside this region.
diff = np.max(np.abs(np.asarray(base).astype(np.int16) - np.asarray(previous).astype(np.int16)), axis=2)
region = np.zeros((H, W), dtype=bool)
region[631:3184, 193:1977] = diff[631:3184, 193:1977] > 12
lab, _ = label(region)
sizes = np.bincount(lab.ravel())
sizes[0] = 0
win = binary_fill_holes(lab == sizes.argmax())
# A dark, nearly identical strip in the two source photos ends at y=3160;
# the approved white-plate geometry continues to y=3184.
has_opening = win[:3160].any(axis=0)
win[3160:3184] = has_opening[None, :]
ys, xs = np.where(win)
x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
print('window', x0, x1, y0, y1)

# Owner's original reflexology photo: colour unchanged, only resize and sharpen.
photo = Image.open('/mnt/user-uploads/projects/587c821c-6030-485c-9d0d-34848ed0e390/IMG_5165.jpeg').convert('RGB')
bw, bh = x1 - x0, y1 - y0
scale = max(bw / photo.width, bh / photo.height)
resized = photo.resize((int(photo.width * scale) + 1, int(photo.height * scale) + 1), Image.LANCZOS)
resized = resized.filter(ImageFilter.UnsharpMask(1.2, 60, 2))
ox = (resized.width - bw) // 2
# Raise the foot slightly so the ankle clears the plaque while the toes stay visible.
oy = int((resized.height - bh) * 0.30)
crop = resized.crop((ox, oy, ox + bw, oy + bh))

mask = np.clip(gaussian_filter(win.astype(float), 2.4) * 1.6 - 0.3, 0, 1)
full = np.asarray(base).astype(float)
photo_layer = full.copy()
photo_layer[y0:y1, x0:x1] = np.asarray(crop)
img = Image.fromarray((full * (1 - mask[..., None]) + photo_layer * mask[..., None]).astype('uint8'))

# Same plaque geometry and colours as slides 17 and 18.
pw = int(bw * 0.86)
ph = 380
px0 = (x0 + x1 - pw) // 2
py0 = min(y1 - 220, 3000)
draw = ImageDraw.Draw(img)
draw.rounded_rectangle((px0, py0 + 24, px0 + pw, py0 + ph + 24), radius=68, fill=(196, 30, 96))
draw.rounded_rectangle((px0, py0 + 14, px0 + pw, py0 + ph + 14), radius=68, fill=(244, 150, 190))
draw.rounded_rectangle((px0, py0, px0 + pw, py0 + ph), radius=68, fill=(255, 255, 255))
draw.rounded_rectangle((px0 + 12, py0 + 12, px0 + pw - 12, py0 + ph - 12), radius=58, fill=(253, 240, 245))

# Botanical "Reflexy" lettering: remove white, trim and centre on the plaque.
lettering = np.asarray(Image.open('/tmp/reflexy/reflexy-lettering-final.png').convert('RGB')).astype(float)
alpha = gaussian_filter(np.clip((248 - lettering.min(axis=2)) / 20, 0, 1), 1.4)
rgb = np.clip((lettering - 255 * (1 - alpha[..., None])) / np.clip(alpha, 1e-2, 1)[..., None], 0, 255)
title = Image.fromarray(np.dstack([rgb, alpha * 255]).astype('uint8'), 'RGBA')
title = title.crop(title.getbbox())
th = int(ph * 0.88)
tw = int(title.width * th / title.height)
if tw > pw * 0.86:
    tw = int(pw * 0.86)
    th = int(title.height * tw / title.width)
title = title.resize((tw, th), Image.LANCZOS)
img.paste(title, (px0 + (pw - tw) // 2, py0 + (ph - th) // 2), title)
print('plaque', px0, py0, pw, ph, 'text', tw, th)

output = ROOT / 'public/ggs-story/ggs-story-19-reflexy.png'
img.save(output, optimize=True)
print('saved', output, img.size)
