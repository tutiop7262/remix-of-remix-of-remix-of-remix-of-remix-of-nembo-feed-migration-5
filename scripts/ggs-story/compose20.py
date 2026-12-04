"""Build GGS Story 20: the owner's Smoothing photo in the approved braid cover."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import binary_fill_holes, gaussian_filter, label

ROOT = Path(__file__).resolve().parents[2]
INPUTS = Path(__file__).resolve().parent / "title-inputs"
W, H = 2160, 3840

# Slide 18 contains the approved braid background, logo and plaque geometry.
base = Image.open(ROOT / "public/ggs-story/ggs-story-18-massage.png").convert("RGB")
previous = Image.open(ROOT / "public/ggs-story/ggs-story-17-nail-art.png").convert("RGB")

# Recover only the true arch opening. Do not extend its bottom into the braid.
diff = np.max(
    np.abs(np.asarray(base).astype(np.int16) - np.asarray(previous).astype(np.int16)),
    axis=2,
)
region = np.zeros((H, W), dtype=bool)
region[631:3184, 193:1977] = diff[631:3184, 193:1977] > 12
lab, _ = label(region)
sizes = np.bincount(lab.ravel())
sizes[0] = 0
win = binary_fill_holes(lab == sizes.argmax())
x0, x1, y0, y1 = 193, 1977, 631, 3184

# Owner's original hair photo: no generated hair, face or colour changes.
photo = Image.open(INPUTS / "smoothing-photo.jpeg").convert("RGB")
bw, bh = x1 - x0, y1 - y0
scale = max(bw / photo.width, bh / photo.height)
resized = photo.resize(
    (int(photo.width * scale) + 1, int(photo.height * scale) + 1),
    Image.Resampling.LANCZOS,
)
resized = resized.filter(ImageFilter.UnsharpMask(1.2, 60, 2))
ox = (resized.width - bw) // 2
oy = int((resized.height - bh) * 0.30)
crop = resized.crop((ox, oy, ox + bw, oy + bh))

mask = np.clip(gaussian_filter(win.astype(float), 2.4) * 1.6 - 0.3, 0, 1)
full = np.asarray(base).astype(float)
photo_layer = full.copy()
photo_layer[y0:y1, x0:x1] = np.asarray(crop)
img = Image.fromarray(
    (full * (1 - mask[..., None]) + photo_layer * mask[..., None]).astype("uint8")
)

# Same plaque geometry and colours as slides 17–19; normalize_titles.py adds the title.
pw = int(bw * 0.86)
ph = 380
px0 = (x0 + x1 - pw) // 2
py0 = min(y1 - 220, 3000)
draw = ImageDraw.Draw(img)
draw.rounded_rectangle((px0, py0 + 24, px0 + pw, py0 + ph + 24), radius=68, fill=(196, 30, 96))
draw.rounded_rectangle((px0, py0 + 14, px0 + pw, py0 + ph + 14), radius=68, fill=(244, 150, 190))
draw.rounded_rectangle((px0, py0, px0 + pw, py0 + ph), radius=68, fill=(255, 255, 255))
draw.rounded_rectangle((px0 + 12, py0 + 12, px0 + pw - 12, py0 + ph - 12), radius=58, fill=(253, 240, 245))

output = ROOT / "public/ggs-story/ggs-story-20-smoothing.png"
img.save(output, optimize=True)
print("saved", output, img.size, "window", (x0, y0, x1, y1), "plaque", (px0, py0, pw, ph))
