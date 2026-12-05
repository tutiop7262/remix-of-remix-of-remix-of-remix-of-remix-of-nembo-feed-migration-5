"""Build the embedded GGS Feed 73 Saturday-night promo and its matching download."""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.spatial import ConvexHull

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STORY = ROOT / "scripts/ggs-story"
DATA = json.loads((HERE / "promo73.json").read_text())
WIDTH, HEIGHT = 2160, 2880
COLORS = {
    "paper": "#fff4f8",
    "white": "#ffffff",
    "ink": "#381225",
    "accent": "#bf145b",
    "pink": "#ee3d85",
    "muted": "#885169",
    "line": "#edc7d7",
    "soft": "#fde4ee",
}


# AI-generated service illustrations (owner asked for AI art instead of reused photos).
PHOTOS = ["reflexy-ai.jpg", "hair-ai.jpg", "pedicure-ai.jpg"]


def font(size, face="body"):
    return ImageFont.truetype(str(STORY / "promo-inputs" / f"{face}.ttf"), size)


def money(value):
    return f"Rp {value:,}".replace(",", ".")


def make_frame():
    """Reuse the exact Feed 71 braid while clearing only its photo opening."""
    cover = Image.open(ROOT / "public/ggs-story/ggs-story-17-nail-art.png").convert("RGB")
    other = Image.open(ROOT / "public/ggs-story/ggs-story-18-massage.png").convert("RGB")
    changed = np.max(
        np.abs(np.asarray(cover).astype(int) - np.asarray(other).astype(int)), axis=2
    ) > 24
    edges = []
    for y in range(500, 3184):
        xs = np.flatnonzero(changed[y])
        if xs.size:
            edges.extend([(int(xs[0]), y), (int(xs[-1]), y)])
    hull = ConvexHull(edges)
    opening = Image.new("L", cover.size)
    ImageDraw.Draw(opening).polygon([edges[i] for i in hull.vertices], fill=255)
    ImageDraw.Draw(opening).rounded_rectangle((330, 2976, 1830, 3328), radius=52, fill=255)
    crop = (0, 430, 2160, 3430)
    frame = cover.crop(crop).resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    mask = opening.crop(crop).resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    return frame, mask


def build(output=ROOT / "public/ggs-feed/ggs-feed-73-promo-malam-minggu.png"):
    frame, mask = make_frame()
    content = Image.new("RGB", (WIDTH, HEIGHT), COLORS["paper"])
    draw = ImageDraw.Draw(content)

    def text(x, y, value, size, face="body", color="ink", anchor="la"):
        draw.text((x, y), value, font=font(size, face), fill=COLORS[color], anchor=anchor)

    def center(y, value, size, face="body", color="ink"):
        text(WIDTH // 2, y, value, size, face, color, "ma")

    def rounded(rect, color, radius=24, outline=None, width=1):
        draw.rounded_rectangle(rect, radius=radius, fill=COLORS[color], outline=outline, width=width)

    # A more distinctive evening-promo hierarchy inside the familiar braid.
    center(270, "GGS Beauty", 66, "bold", "accent")
    center(365, DATA["eyebrow"], 42, "bold", "muted")
    center(445, DATA["title"], 126, "title", "accent")
    center(605, DATA["tagline"], 76, "bold", "ink")

    for index, offer in enumerate(DATA["offers"]):
        y = 815 + index * 425
        # Offset blush layer and fine border give each package a card-like lift.
        rounded((378, y + 18, 1800, y + 368), "soft", 42)
        rounded((360, y, 1782, y + 350), "white", 42, COLORS["line"], 4)
        photo = Image.open(HERE / "promo73-inputs" / PHOTOS[index]).convert("RGB").resize((290, 290), Image.Resampling.LANCZOS)
        round_mask = Image.new("L", (290, 290))
        ImageDraw.Draw(round_mask).rounded_rectangle((0, 0, 290, 290), radius=36, fill=255)
        content.paste(photo, (390, y + 30), round_mask)
        # "Creambath" is the headline of every package (owner asked for it larger).
        text(720, y + 26, "Creambath", 84, "bold", "accent")
        addon = offer["name"].replace("Creambath + ", "+ ")
        text(720, y + 136, addon, 50, "bold")
        if offer["minutes"]:
            addon_width = draw.textlength(addon, font=font(50, "bold"))
            text(720 + addon_width + 24, y + 147, f"· {offer['minutes']} menit", 38, "body", "muted")
        if offer["original_price"] is not None:
            old = money(offer["original_price"])
            old_font = font(36)
            text(720, y + 242, old, 36, "body", "muted")
            old_width = draw.textlength(old, font=old_font)
            draw.line((714, y + 267, 726 + old_width, y + 267), fill=COLORS["accent"], width=4)
            rounded((1010, y + 228, 1205, y + 294), "soft", 32)
            text(1107, y + 243, "HEMAT", 29, "bold", "accent", "ma")
            price_size = 68
        else:
            rounded((720, y + 230, 1015, y + 294), "soft", 30)
            text(867, y + 244, "HARGA PAKET", 28, "bold", "accent", "ma")
            price_size = 68
        text(1720, y + 228, money(offer["price"]), price_size, "bold", "accent", "ra")

    # Compact booking panel, leaving the complete lower braid and plaque visible.
    rounded((430, 2140, 1730, 2530), "accent", 48)
    center(2195, "BOOKING SEKARANG", 54, "bold", "white")
    rounded((600, 2290, 1560, 2370), "white", 40)
    center(2308, DATA["phone"], 45, "bold", "accent")
    center(2410, DATA["instagram"], 39, "bold", "white")

    result = frame.copy()
    result.paste(content, (0, 0), mask)
    output.parent.mkdir(parents=True, exist_ok=True)
    result.save(output, optimize=True)
    print(output, result.size, output.stat().st_size)
    return result


if __name__ == "__main__":
    build()
