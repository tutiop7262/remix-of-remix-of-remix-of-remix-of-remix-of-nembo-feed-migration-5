"""Build GGS Story 22: second POV cover in the braid frame (same look as Story 21).

The picture is an AI clean-up of the salon's own reel frame (caption overlay
removed, sharper) with the original face pixels blended back in. Instead of the
botanical one-word title, the plaque carries a POV-style caption.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import binary_fill_holes, gaussian_filter, label

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
INPUTS = HERE / "title-inputs"
W, H = 2160, 3840

POV_TAG = "POV"
POV_LINE_1 = "Creambath sambil reflexy"
POV_LINE_2 = ("", "dimanjain dobel", " di GGS")  # middle part is highlighted

PLUM = (92, 22, 58)
MAGENTA = (214, 36, 110)
BLUSH = (253, 240, 245)
PLAQUE_LIFT = 150  # owner found the POV plaque too close to the bottom of the story


def font(size, face="bold"):
    return ImageFont.truetype(str(HERE / "promo-inputs" / f"{face}.ttf"), size)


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

    photo = Image.open(INPUTS / "pov22-photo.png").convert("RGB")
    bw, bh = x1 - x0, y1 - y0
    scale = max(bw / photo.width, bh / photo.height)
    resized = photo.resize((int(photo.width * scale) + 1, int(photo.height * scale) + 1), Image.Resampling.LANCZOS)
    resized = resized.filter(ImageFilter.UnsharpMask(1.0, 40, 2))
    ox = (resized.width - bw) // 2
    oy = int((resized.height - bh) * 0.97)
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

    # POV tag: tilted magenta sticker straddling the plaque's top-left edge.
    tag_font = font(92)
    tw = int(draw.textlength(POV_TAG, font=tag_font))
    tag = Image.new("RGBA", (tw + 150, 170), (0, 0, 0, 0))
    td = ImageDraw.Draw(tag)
    td.rounded_rectangle((6, 16, tw + 144, 164), radius=74, fill=(150, 20, 76, 255))
    td.rounded_rectangle((0, 0, tw + 138, 148), radius=74, fill=MAGENTA + (255,), outline=(255, 255, 255, 255), width=8)
    td.text(((tw + 138) // 2, 72), POV_TAG, font=tag_font, fill="white", anchor="mm")
    tag = tag.rotate(6, expand=True, resample=Image.Resampling.BICUBIC)
    img.paste(tag, (px0 + 40, py0 - 112), tag)

    # Caption: two centred lines, the key word in a highlight box (reel-caption look).
    draw = ImageDraw.Draw(img)
    cx = px0 + pw // 2
    size = 96
    f1 = font(size)
    while draw.textlength(POV_LINE_1, font=f1) > pw - 160:  # longer lines shrink to fit the plaque
        size -= 2
        f1 = font(size)
    draw.text((cx, py0 + 130), POV_LINE_1, font=f1, fill=PLUM, anchor="mm")
    f2 = font(88)
    pad = 26
    widths = [draw.textlength(part, font=f2) for part in POV_LINE_2]
    total = sum(widths) + 2 * pad
    x = cx - total / 2
    y = py0 + 256
    draw.text((x, y), POV_LINE_2[0], font=f2, fill=PLUM, anchor="lm")
    x += widths[0]
    draw.rounded_rectangle((x, y - 62, x + widths[1] + 2 * pad, y + 62), radius=28, fill=MAGENTA)
    draw.text((x + pad, y), POV_LINE_2[1], font=f2, fill="white", anchor="lm")
    x += widths[1] + 2 * pad
    draw.text((x, y), POV_LINE_2[2], font=f2, fill=PLUM, anchor="lm")
    if total > pw - 120:
        raise ValueError("POV caption does not fit inside the plaque")

    output = ROOT / "public/ggs-story/ggs-story-22-pov-creambath.png"
    img.save(output, optimize=True)
    print("saved", output, img.size)


if __name__ == "__main__":
    build()
