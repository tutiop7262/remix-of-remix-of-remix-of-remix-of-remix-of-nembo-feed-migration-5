"""Build the embedded GGS Feed 75 "Home Service" slide and its matching download."""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from build_open_74 import CX, backdrop, sparkle
from build_promo_73 import COLORS, HEIGHT, ROOT, WIDTH, font, make_frame

HERE = Path(__file__).resolve().parent
INPUTS = HERE / "home75-inputs"
DATA = json.loads((HERE / "home75.json").read_text())
CARD_TOP = 1790


def trimmed(name):
    image = Image.open(INPUTS / name).convert("RGBA")
    return image.crop(image.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox())


def build(output=ROOT / "public/ggs-feed/ggs-feed-75-home-service.png"):
    frame, mask = make_frame()
    content = backdrop().convert("RGBA")
    draw = ImageDraw.Draw(content)
    for x, y, r in [(340, 640, 44), (420, 780, 22), (1780, 560, 38), (1700, 420, 20), (1010, 330, 30)]:
        sparkle(draw, x, y, r, COLORS["white"] if r > 28 else COLORS["pink"])
    # Speed lines behind the scooter.
    for y, x0, x1 in [(1120, 250, 520), (1230, 220, 440), (1340, 270, 560)]:
        draw.rounded_rectangle((x0, y, x1, y + 14), radius=7, fill="#f7a9c8")

    # AI picture: male and female therapist on the GGS scooter, cut out (no photo background).
    motor = trimmed("motor-ai.png")
    width = 1640
    motor = motor.resize((width, round(motor.height * width / motor.width)), Image.Resampling.LANCZOS)
    top = CARD_TOP + 40 - motor.height
    ground = Image.new("RGBA", content.size)
    ImageDraw.Draw(ground).ellipse((CX - 700, CARD_TOP - 70, CX + 700, CARD_TOP + 60), fill=(150, 30, 80, 120))
    content.alpha_composite(ground.filter(ImageFilter.GaussianBlur(40)))
    content.alpha_composite(motor, (CX - width // 2 + 10, top))

    card = Image.new("RGBA", content.size)
    ImageDraw.Draw(card).rounded_rectangle((150, CARD_TOP + 14, 1970, HEIGHT), radius=150, fill=(150, 30, 80, 110))
    content.alpha_composite(card.filter(ImageFilter.GaussianBlur(30)))
    draw = ImageDraw.Draw(content)
    draw.rounded_rectangle((150, CARD_TOP, 1970, HEIGHT), radius=150, fill=COLORS["paper"])

    title = trimmed("title-botanical.png")
    tw = 1500
    title = title.resize((tw, round(title.height * tw / title.width)), Image.Resampling.LANCZOS)
    content.alpha_composite(title, (CX - tw // 2, CARD_TOP - 60))
    y = CARD_TOP - 60 + title.height + 40

    label = font(46, "bold")
    lw = draw.textlength(DATA["label"], font=label)
    draw.rounded_rectangle((CX - lw / 2 - 60, y, CX + lw / 2 + 60, y + 88), radius=44, fill=COLORS["soft"])
    draw.text((CX, y + 18), DATA["label"], font=label, fill=COLORS["accent"], anchor="ma")
    for side in (-1, 1):
        x0 = CX + side * (lw / 2 + 90)
        draw.line((x0, y + 44, x0 + side * 280, y + 44), fill=COLORS["line"], width=5)
    y += 122
    draw.text((CX, y), DATA["booking"], font=font(124, "bold"), fill=COLORS["ink"], anchor="ma")
    y += 205

    draw.rounded_rectangle((CX - 640, y, CX + 640, y + 150), radius=75, fill=COLORS["accent"])
    draw.rounded_rectangle((CX - 600, y + 30, CX - 10, y + 120), radius=45, fill=COLORS["white"])
    draw.text((CX - 305, y + 48), DATA["phone"], font=font(46, "bold"), fill=COLORS["accent"], anchor="ma")
    draw.text((CX + 310, y + 50), DATA["instagram"], font=font(42, "bold"), fill=COLORS["white"], anchor="ma")
    print("motor top", top, "bar bottom", y + 150)

    result = frame.copy()
    result.paste(content.convert("RGB"), (0, 0), mask)
    output.parent.mkdir(parents=True, exist_ok=True)
    result.save(output, optimize=True)
    print(output, result.size, output.stat().st_size)
    return result


if __name__ == "__main__":
    build()
