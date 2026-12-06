"""Build the embedded GGS Feed 74 "We Are Open" slide and its matching download."""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from build_promo_73 import COLORS, HEIGHT, ROOT, WIDTH, font, make_frame

HERE = Path(__file__).resolve().parent
INPUTS = HERE / "open74-inputs"
DATA = json.loads((HERE / "open74.json").read_text())
CX = WIDTH // 2 - 20
CARD_TOP = 1800


def trimmed(name):
    image = Image.open(INPUTS / name).convert("RGBA")
    return image.crop(image.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox())


def backdrop():
    """Plain pink studio backdrop: the owner asked for no photo background."""
    top, bottom = (255, 214, 230), (255, 240, 246)
    base = Image.new("RGB", (WIDTH, HEIGHT))
    px = ImageDraw.Draw(base)
    for y in range(HEIGHT):
        t = min(1, y / CARD_TOP)
        px.line((0, y, WIDTH, y), fill=tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)))
    glow = Image.new("L", (WIDTH, HEIGHT))
    g = ImageDraw.Draw(glow)
    g.ellipse((CX - 760, 330, CX + 760, 1850), fill=235)
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    base.paste(Image.new("RGB", (WIDTH, HEIGHT), "#fff7fa"), (0, 0), glow)
    ring = ImageDraw.Draw(base)
    ring.ellipse((CX - 800, 290, CX + 800, 1890), outline="#f7a9c8", width=6)
    ring.ellipse((CX - 850, 240, CX + 850, 1940), outline="#fbd0e0", width=3)
    return base


def sparkle(draw, x, y, r, color):
    draw.polygon([(x, y - r), (x + r * 0.22, y - r * 0.22), (x + r, y), (x + r * 0.22, y + r * 0.22),
                  (x, y + r), (x - r * 0.22, y + r * 0.22), (x - r, y), (x - r * 0.22, y - r * 0.22)], fill=color)


def build(output=ROOT / "public/ggs-feed/ggs-feed-74-we-are-open.png"):
    frame, mask = make_frame()
    content = backdrop().convert("RGBA")
    draw = ImageDraw.Draw(content)
    for x, y, r in [(330, 620, 46), (410, 760, 22), (1790, 520, 40), (1730, 690, 20), (300, 1480, 26), (1820, 1420, 30)]:
        sparkle(draw, x, y, r, COLORS["white"] if r > 28 else COLORS["pink"])

    # AI model cut out of her background (Indonesian face, layered hair, nail art shown).
    model = trimmed("model-cutout.png")
    width = 1700
    model = model.resize((width, round(model.height * width / model.width)), Image.Resampling.LANCZOS)
    shadow = Image.new("RGBA", content.size)
    shadow.paste(Image.new("RGBA", model.size, (150, 30, 80, 90)), (CX - width // 2 + 18, 252), model)
    content.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(28)))
    content.alpha_composite(model, (CX - width // 2, 228))

    # Info card with soft shadow, rising over the model's waist.
    card = Image.new("RGBA", content.size)
    ImageDraw.Draw(card).rounded_rectangle((150, CARD_TOP + 14, 1970, HEIGHT), radius=150, fill=(150, 30, 80, 110))
    content.alpha_composite(card.filter(ImageFilter.GaussianBlur(30)))
    draw = ImageDraw.Draw(content)
    draw.rounded_rectangle((150, CARD_TOP, 1970, HEIGHT), radius=150, fill=COLORS["paper"])

    title = trimmed("title-botanical.png")
    tw = 1500
    title = title.resize((tw, round(title.height * tw / title.width)), Image.Resampling.LANCZOS)
    content.alpha_composite(title, (CX - tw // 2, CARD_TOP - 70))
    y = CARD_TOP - 70 + title.height + 40

    label = font(46, "bold")
    lw = draw.textlength(DATA["days"], font=label)
    draw.rounded_rectangle((CX - lw / 2 - 60, y, CX + lw / 2 + 60, y + 88), radius=44, fill=COLORS["soft"])
    draw.text((CX, y + 18), DATA["days"], font=label, fill=COLORS["accent"], anchor="ma")
    for side in (-1, 1):
        x0 = CX + side * (lw / 2 + 90)
        draw.line((x0, y + 44, x0 + side * 330, y + 44), fill=COLORS["line"], width=5)
    y += 112
    draw.text((CX, y), f"{DATA['open']} – {DATA['close']}", font=font(170, "bold"), fill=COLORS["ink"], anchor="ma")
    y += 235

    draw.rounded_rectangle((CX - 640, y, CX + 640, y + 190), radius=95, fill=COLORS["accent"])
    draw.rounded_rectangle((CX - 600, y + 28, CX - 10, y + 108), radius=40, fill=COLORS["white"])
    draw.text((CX - 305, y + 44), DATA["phone"], font=font(44, "bold"), fill=COLORS["accent"], anchor="ma")
    draw.text((CX + 310, y + 44), "BOOKING NOW", font=font(44, "bold"), fill=COLORS["white"], anchor="ma")
    draw.text((CX, y + 124), DATA["instagram"], font=font(38, "bold"), fill=COLORS["white"], anchor="ma")
    print("bar bottom", y + 190)

    result = frame.copy()
    result.paste(content.convert("RGB"), (0, 0), mask)
    output.parent.mkdir(parents=True, exist_ok=True)
    result.save(output, optimize=True)
    print(output, result.size, output.stat().st_size)
    return result


if __name__ == "__main__":
    build()
