# Adds the event date pill to the bottom of GGS Story 11 (Family Gathering).
# Usage: python3 add_date_11.py <base.png> <out.png>
import sys
from PIL import Image, ImageDraw, ImageFont
base = Image.open(sys.argv[1]).convert("RGBA")
W, H = base.size
ov = Image.new("RGBA", base.size, (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
f = ImageFont.truetype("/usr/share/fonts/noto/NotoSans.ttf", 64)
f.set_variation_by_name("ExtraBold")
small = ImageFont.truetype("/usr/share/fonts/noto/NotoSans.ttf", 30)
small.set_variation_by_name("ExtraBold")
text = "9–10 Desember 2026"
tw = d.textlength(text, font=f)
pw, ph = int(tw + 120), 150
x0, y0 = (W - pw) // 2, H - ph - 56
d.rounded_rectangle((x0 + 6, y0 + 10, x0 + pw + 6, y0 + ph + 10), 75, fill=(60, 10, 40, 140))
d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), 75, fill=(233, 30, 120, 255), outline=(255, 255, 255, 255), width=7)
lab = "TANGGAL ACARA"
d.text((W / 2, y0 + 38), lab, font=small, fill=(255, 255, 255, 255), anchor="mm")
d.text((W / 2, y0 + 96), text, font=f, fill=(255, 221, 0, 255), anchor="mm", stroke_width=4, stroke_fill=(120, 0, 60, 255))
Image.alpha_composite(base, ov).convert("RGB").save(sys.argv[2], optimize=True)
