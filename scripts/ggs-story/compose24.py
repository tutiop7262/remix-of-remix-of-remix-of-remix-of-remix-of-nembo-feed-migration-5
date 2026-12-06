"""Build GGS Story 24: second Nail Art cover (same layout as Story 23).

Botanical "Nail Art" lettering like Story 17, on the taller, lifted plaque of
Story 21/22. The picture is an AI clean-up of the salon's own reel cover with
no faces in it (hands holding the GGS coaster).
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from normalize_titles import prepare_title
from scipy.ndimage import binary_fill_holes, gaussian_filter, label

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
INPUTS = HERE / "title-inputs"
W, H = 2160, 3840

BLUSH = (253, 240, 245)
PLAQUE_LIFT = 150  # same plaque height and position as Story 22 (owner request)


def build():
    base = Image.open(ROOT / "public/ggs-story/ggs-story-18-massage.png").convert("RGB")
    previous = Image.open(ROOT / "public/ggs-story/ggs-story-17-nail-art.png").convert("RGB")
    diff = np.max(np.abs(np.asarray(base).astype(np.int16) - np.asarray(previous).astype(np.int16)), axis=2)
    x0, x1, y0, y1 = 193, 1977, 631, 3184
    region = np.zeros((H, W), dtype=bool)
    region[y0:y1, x0:x1] = diff[y0:y1, x0:x1] > 12
    lab, _ = label(region)
    sizes = np.bincount(lab.ravel())
    sizes[0] = 0
    win = binary_fill_holes(lab == sizes.argmax())

    photo = Image.open(INPUTS / "nailart24-photo.png").convert("RGB")
    bw, bh = x1 - x0, y1 - y0
    scale = max(bw / photo.width, bh / photo.height)
    resized = photo.resize((int(photo.width * scale) + 1, int(photo.height * scale) + 1), Image.Resampling.LANCZOS)
    resized = resized.filter(ImageFilter.UnsharpMask(1.0, 40, 2))
    ox = (resized.width - bw) // 2
    oy = int((resized.height - bh) * 0.85)
    crop = resized.crop((ox, oy, ox + bw, oy + bh))

    mask = np.clip(gaussian_filter(win.astype(float), 2.4) * 1.6 - 0.3, 0, 1)
    full = np.asarray(base).astype(float)
    layer = full.copy()
    layer[y0:y1, x0:x1] = np.asarray(crop)
    img = Image.fromarray((full * (1 - mask[..., None]) + layer * mask[..., None]).astype("uint8"))

    # Same plaque geometry and colours as Story 17-20.
    pw, ph = int(bw * 0.86), 400
    px0 = (x0 + x1 - pw) // 2
    py0 = min(y1 - 220, 3000) - PLAQUE_LIFT
    # The base still carries Story 18's plaque lower down: cover the part that would
    # peek out below the lifted plaque with a mirror of the plain background under it.
    arr = np.asarray(img).astype(float)
    clean_row = min(y1 - 220, 3000) + 380 + 24 + 50  # plain background below the old plaque
    top = py0 + ph - 40
    fill = arr.copy()
    fill[top:clean_row] = gaussian_filter(arr[clean_row:clean_row + 12].mean(axis=0), (40, 0))[None]
    cover = np.zeros((H, W))
    cover[top:clean_row - 20, px0 - 10:px0 + pw + 10] = 1
    cover = np.clip(gaussian_filter(cover, 14) * 1.6 - 0.2, 0, 1)[..., None]
    arr = (arr * (1 - cover) + fill * cover).astype("uint8")
    img = Image.fromarray(arr)
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle((px0, py0 + 24, px0 + pw, py0 + ph + 24), radius=68, fill=(196, 30, 96))
    draw.rounded_rectangle((px0, py0 + 14, px0 + pw, py0 + ph + 14), radius=68, fill=(244, 150, 190))
    draw.rounded_rectangle((px0, py0, px0 + pw, py0 + ph), radius=68, fill=(255, 255, 255))
    draw.rounded_rectangle((px0 + 12, py0 + 12, px0 + pw - 12, py0 + ph - 12), radius=58, fill=BLUSH)

    # Botanical "Nail Art" lettering from Story 17, same capital height, moved up with the plaque.
    title, tx, ty, _ = prepare_title("nail-art")
    shift = (py0 + ph // 2) - (min(y1 - 220, 3000) + 190)  # this plaque's centre vs Story 17's
    img.paste(title, (tx, ty + shift))

    output = ROOT / "public/ggs-story/ggs-story-24-nail-art.png"
    img.save(output, optimize=True)
    print("saved", output, img.size)


if __name__ == "__main__":
    build()
