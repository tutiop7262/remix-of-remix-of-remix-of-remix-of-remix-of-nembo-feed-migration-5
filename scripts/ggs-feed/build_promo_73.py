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
    center(710, DATA["subtitle"], 37, "body", "muted")

    for index, offer in enumerate(DATA["offers"]):
        y = 815 + index * 425
        # Offset blush layer and fine border give each package a card-like lift.
        rounded((378, y + 18, 1800, y + 368), "soft", 42)
        rounded((360, y, 1782, y + 350), "white", 42, COLORS["line"], 4)
        draw.ellipse((408, y + 52, 516, y + 160), fill=COLORS["soft"])
        text(462, y + 78, f"{index + 1:02}", 40, "bold", "accent", "ma")
        text(560, y + 48, offer["name"], 57, "bold")
        text(560, y + 132, offer["detail"], 40, "body", "muted")
        if offer["original_price"] is not None:
            old = money(offer["original_price"])
            old_font = font(36)
            text(560, y + 228, old, 36, "body", "muted")
            old_width = draw.textlength(old, font=old_font)
            draw.line((554, y + 253, 566 + old_width, y + 253), fill=COLORS["accent"], width=4)
            rounded((850, y + 210, 1045, y + 280), "soft", 32)
            text(947, y + 226, "HEMAT", 29, "bold", "accent", "ma")
            price_size = 68
        else:
            rounded((560, y + 218, 855, y + 282), "soft", 30)
            text(707, y + 232, "HARGA PAKET", 28, "bold", "accent", "ma")
            price_size = 68
        text(1720, y + 222, money(offer["price"]), price_size, "bold", "accent", "ra")

    # Compact booking panel, leaving the complete lower braid and plaque visible.
    rounded((430, 2140, 1730, 2555), "accent", 48)
    center(2200, "BOOKING SEKARANG", 54, "bold", "white")
    center(2290, "Akhiri minggu dengan relaksasi yang kamu suka.", 36, "body", "white")
    rounded((600, 2380, 1560, 2460), "white", 40)
    center(2398, DATA["phone"], 45, "bold", "accent")
    center(2492, DATA["instagram"], 39, "bold", "white")

    result = frame.copy()
    result.paste(content, (0, 0), mask)
    output.parent.mkdir(parents=True, exist_ok=True)
    result.save(output, optimize=True)
    print(output, result.size, output.stat().st_size)
    return result


if __name__ == "__main__":
    build()
