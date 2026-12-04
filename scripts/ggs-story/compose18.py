from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from scipy.ndimage import gaussian_filter, binary_fill_holes, binary_opening, label

W, H = 2160, 3840
L = np.load('/tmp/s17/lut.npy')          # 256x3 tone curve (approved brightening)

def apply_lut(im):
    a = np.asarray(im.convert('RGB')).astype(np.uint8)
    idx = np.arange(256, dtype=float)
    return Image.fromarray(np.stack([np.interp(a[..., c], idx, L[:, c]) for c in range(3)], axis=-1).astype('uint8'))

# --- background: 4K plate, resized to canvas ---
plate = Image.open('/tmp/s17/plate-4k.png').convert('RGB').resize((W, H), Image.LANCZOS)
plate = plate.filter(ImageFilter.UnsharpMask(1.4, 55, 2))
a = np.asarray(plate).astype(np.int32)

# --- arch opening ---
win = binary_opening(a.min(axis=2) >= 246, iterations=2)
lab, n = label(win); s = np.bincount(lab.ravel()); s[0] = 0
win = binary_fill_holes(lab == s.argmax())
ys, xs = np.where(win)
x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
print('window', x0, x1, y0, y1)

# --- hand photo: original upload, tone-matched, cover-fit into window ---
hand = Image.open('/mnt/user-uploads/project/IMG_4383.jpeg').convert('RGB')
bw, bh = x1 - x0, y1 - y0
k = max(bw / hand.width, bh / hand.height)
hr = hand.resize((int(hand.width * k) + 1, int(hand.height * k) + 1), Image.LANCZOS)
hr = hr.filter(ImageFilter.UnsharpMask(1.2, 60, 2))
ox = (hr.width - bw) // 2
oy = int((hr.height - bh) * 0.55)
hc = hr.crop((ox, oy, ox + bw, oy + bh))

m = np.clip(gaussian_filter(win.astype(float), 2.4) * 1.6 - 0.3, 0, 1)
full = np.asarray(plate).astype(float)
ph = full.copy(); ph[y0:y1, x0:x1] = np.asarray(hc)
img = Image.fromarray((full * (1 - m[..., None]) + ph * m[..., None]).astype('uint8'))

# --- plaque (same geometry as the approved 1x build, doubled) ---
pw = int(bw * 0.86); phh = 380
px0 = (x0 + x1 - pw) // 2
py0 = min(y1 - 220, 3000)
d = ImageDraw.Draw(img)
d.rounded_rectangle((px0, py0 + 24, px0 + pw, py0 + phh + 24), radius=68, fill=(196, 30, 96))
d.rounded_rectangle((px0, py0 + 14, px0 + pw, py0 + phh + 14), radius=68, fill=(244, 150, 190))
d.rounded_rectangle((px0, py0, px0 + pw, py0 + phh), radius=68, fill=(255, 255, 255))
d.rounded_rectangle((px0 + 12, py0 + 12, px0 + pw - 12, py0 + phh - 12), radius=58, fill=(253, 240, 245))

# --- botanical "Nail Art" lettering: key out white, trim, centre on plaque ---
lt = np.asarray(Image.open('/tmp/s17/judul-massage3.png').convert('RGB')).astype(float)
al = gaussian_filter(np.clip((248 - lt.min(axis=2)) / 20, 0, 1), 1.4)
rgb = np.clip((lt - 255 * (1 - al[..., None])) / np.clip(al, 1e-2, 1)[..., None], 0, 255)
Limg = Image.fromarray(np.dstack([rgb, al * 255]).astype('uint8'), 'RGBA')
Limg = Limg.crop(Limg.getbbox())
th = int(phh * 0.88); tw = int(Limg.width * th / Limg.height)
if tw > pw * 0.86:
    tw = int(pw * 0.86); th = int(Limg.height * tw / Limg.width)
Limg = Limg.resize((tw, th), Image.LANCZOS)
img.paste(Limg, (px0 + (pw - tw) // 2, py0 + (phh - th) // 2), Limg)
print('plaque', px0, py0, pw, phh, 'text', tw, th)

img.save('/dev-server/public/ggs-story/ggs-story-18-massage.png', optimize=True)
print('saved', img.size)
