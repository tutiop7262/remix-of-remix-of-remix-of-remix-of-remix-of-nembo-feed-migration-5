"""Build the embedded GGS Feed 74 "We Are Open" slide and its matching download."""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from build_promo_73 import COLORS, HEIGHT, ROOT, WIDTH, font, make_frame

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "open74.json").read_text())
PHOTO_BOTTOM = 1800  # the info panel starts here, over the photo's lower edge


def build(output=ROOT / "public/ggs-feed/ggs-feed-74-we-are-open.png"):
    frame, mask = make_frame()
    content = Image.new("RGB", (WIDTH, HEIGHT), COLORS["paper"])
    # AI portrait (owner asked for an AI model: Indonesian face, layered hair, nail art shown).
    photo = Image.open(HERE / "open74-inputs/model-ai.png").convert("RGB")
    size = 1860
    photo = photo.resize((size, size), Image.Resampling.LANCZOS).filter(
        ImageFilter.UnsharpMask(radius=3, percent=60, threshold=2)
    )
    content.paste(photo, ((WIDTH - size) // 2 - 20, 130))
    draw = ImageDraw.Draw(content)

    def center(y, value, size, face="body", color="ink"):
        draw.text((WIDTH // 2 - 20, y), value, font=font(size, face), fill=COLORS[color], anchor="ma")

    cx = WIDTH // 2 - 20
    # Solid panel with a soft arched top edge instead of a fade.
    draw.rounded_rectangle((100, PHOTO_BOTTOM, 2060, HEIGHT), radius=120, fill=COLORS["paper"])
    draw.rounded_rectangle((cx - 250, PHOTO_BOTTOM - 48, cx + 250, PHOTO_BOTTOM + 48), radius=48, fill=COLORS["accent"])
    center(PHOTO_BOTTOM - 27, "GGS Beauty", 46, "bold", "white")

    center(1890, DATA["title"], 150, "title", "accent")
    center(2100, DATA["days"], 44, "bold", "muted")
    center(2165, f"{DATA['open']} – {DATA['close']}", 132, "bold", "ink")
    center(2335, DATA["services"], 44, "bold", "accent")

    draw.rounded_rectangle((cx - 620, 2470, cx + 620, 2655), radius=48, fill=COLORS["accent"])
    draw.rounded_rectangle((cx - 560, 2490, cx + 20, 2570), radius=40, fill=COLORS["white"])
    draw.text((cx - 270, 2507), DATA["phone"], font=font(42, "bold"), fill=COLORS["accent"], anchor="ma")
    draw.text((cx + 310, 2507), "BOOKING NOW", font=font(42, "bold"), fill=COLORS["white"], anchor="ma")
    center(2583, DATA["instagram"], 38, "bold", "white")

    result = frame.copy()
    result.paste(content, (0, 0), mask)
    output.parent.mkdir(parents=True, exist_ok=True)
    result.save(output, optimize=True)
    print(output, result.size, output.stat().st_size)
    return result


if __name__ == "__main__":
    build()
