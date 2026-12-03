"""GGS Feed 70: pad the square highlight artwork to 1080x1440 by stretching its smooth edge rows.
Usage: python3 build_highlight_70.py <square.png> <out.png>"""
import sys
from PIL import Image, ImageFilter
src = Image.open(sys.argv[1]).convert('RGB').resize((1080, 1080), Image.LANCZOS)
pad = (1440 - 1080) // 2
out = Image.new('RGB', (1080, 1440))
blur = lambda strip: strip.resize((1080, pad), Image.BILINEAR).filter(ImageFilter.GaussianBlur(40))
out.paste(blur(src.crop((0, 0, 1080, 6))), (0, 0))
out.paste(blur(src.crop((0, 1074, 1080, 1080))), (0, 1440 - pad))
out.paste(src, (0, pad))
# soften the two seams
for y in (pad, 1440 - pad):
    band = out.crop((0, y - 24, 1080, y + 24)).filter(ImageFilter.GaussianBlur(10))
    mask = Image.linear_gradient('L').resize((1080, 24))
    m = Image.new('L', (1080, 48)); m.paste(mask, (0, 0)); m.paste(mask.transpose(Image.FLIP_TOP_BOTTOM), (0, 24))
    out.paste(band, (0, y - 24), m)
out.save(sys.argv[2])
