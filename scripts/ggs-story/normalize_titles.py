"""Keep the botanical titles' capital height and baseline consistent.

Uses embedded original plaque crops, not temporary or external media. Run after
recomposing any of these slides. Photos and the outer plaque remain untouched.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
INPUTS = Path(__file__).resolve().parent / "title-inputs"
BACKGROUND = (253, 240, 245)
CAPITAL_HEIGHT = 158
BASELINE = 3245
TITLES = ((17, "nail-art"), (18, "massage"), (19, "reflexy"), (20, "smoothing"))


def prepare_title(name):
    """Return the trimmed artwork at the shared capital height and baseline."""
    original = Image.open(INPUTS / f"{name}.png").convert("RGB")
    pixels = np.asarray(original)
    ink = ((pixels[:, :, 0].astype(float) > pixels[:, :, 1] * 1.5)
           & (pixels[:, :, 1] < 100)
           & (pixels[:, :, 2] > pixels[:, :, 1] * 1.2))
    _, xs = np.where(ink)
    cap_y, _ = np.where(ink[:, xs.min():xs.min() + 140])
    source_capital_height = cap_y.max() - cap_y.min() + 1
    scale = CAPITAL_HEIGHT / source_capital_height
    # Ignore tiny background variations from generated lettering while retaining pale petals.
    content = np.max(np.abs(pixels.astype(int) - BACKGROUND), axis=2) > 8
    ys, xs = np.where(content)
    left, top, right, bottom = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    title = original.crop((left, top, right, bottom))
    title = title.resize((round(title.width * scale), round(title.height * scale)), Image.Resampling.LANCZOS)
    x = (2160 - title.width) // 2
    y = BASELINE - round((cap_y.max() - top) * scale)
    if x < 400 or y < 2976 or y + title.height > 3332:
        raise ValueError(f"Title {name} does not fit inside the plaque")
    return title, x, y, round(source_capital_height * scale)


def normalize(number, name):
    title, x, y, _ = prepare_title(name)
    path = ROOT / f"public/ggs-story/ggs-story-{number}-{name}.png"
    image = Image.open(path).convert("RGB")
    # Original title pixels all sit inside this straight portion of the plaque.
    ImageDraw.Draw(image).rectangle((400, 2980, 1769, 3331), fill=BACKGROUND)
    image.paste(title, (x, y))
    image.save(path, optimize=True)
    print(number, "capital", CAPITAL_HEIGHT, "baseline", BASELINE, "artwork", title.size)


if __name__ == "__main__":
    for number, name in TITLES:
        normalize(number, name)