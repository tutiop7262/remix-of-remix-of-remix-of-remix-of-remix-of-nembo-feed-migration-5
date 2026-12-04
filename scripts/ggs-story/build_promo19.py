"""Compose the embedded Story 19 promo from tested data and local source material."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
from scipy.spatial import ConvexHull

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = json.loads((HERE / 'promo19.json').read_text())
S = 2
# Poster palette, shared by every element of this print composition.
COLORS = {'paper': '#fff4f8', 'ink': '#381225', 'accent': '#bf145b',
          'pink': '#ee3d85', 'white': '#ffffff', 'muted': '#885169', 'line': '#edc7d7'}
canvas = Image.new('RGB', (1080*S, 1920*S), COLORS['paper'])
draw = ImageDraw.Draw(canvas)
def box(rect, color, radius=0):
    draw.rounded_rectangle(tuple(int(v*S) for v in rect), radius=radius*S, fill=COLORS[color])
def text(x, y, value, size=30, face='body', color='ink', anchor=None):
    font = ImageFont.truetype(str(HERE / 'promo-inputs' / (face+'.ttf')), size*S)
    draw.text((x*S,y*S), value, font=font, fill=COLORS[color], anchor=anchor)
def center(y, value, size, face='body', color='ink'):
    text(540,y,value,size,face,color,'mt')

# Use the existing vivid hair-braid artwork, not a faded photo backdrop.
# The two covers share their frame; differences identify only the photo opening.
cover = Image.open(ROOT/'public/ggs-story/ggs-story-17-nail-art.png').convert('RGB')
other = Image.open(ROOT/'public/ggs-story/ggs-story-18-massage.png').convert('RGB')
opening = np.max(np.abs(np.asarray(cover).astype(int) - np.asarray(other).astype(int)), axis=2) > 24
# Fill identical-colour islands in the photos without extending into the braid.
edges = []
for y in range(500,3184):
    xs = np.flatnonzero(opening[y])
    if xs.size:
        edges.extend([(int(xs[0]), y), (int(xs[-1]), y)])
# A convex arch opening bridges nearly identical edge pixels in both photos.
hull = ConvexHull(edges)
mask = Image.new('L', cover.size)
ImageDraw.Draw(mask).polygon([edges[i] for i in hull.vertices], fill=255)
cover.paste(Image.new('RGB', cover.size, COLORS['paper']), (0,0), mask)
# Remove the cover's emblem while retaining its satin background.
pixels = np.asarray(cover).copy()
blend = np.linspace(0,1,360)[None,:,None]
fill = pixels[80:420,900:901] * (1-blend) + pixels[80:420,1259:1260] * blend
patch = Image.fromarray(fill.astype('uint8'))
feather = Image.new('L',patch.size)
ImageDraw.Draw(feather).rectangle((12,12,348,328),fill=255)
feather = feather.filter(ImageFilter.GaussianBlur(8))
cover.paste(patch,(900,80),feather)
# Keep the original lower plaque as part of the uncut frame, without its title.
ImageDraw.Draw(cover).rounded_rectangle((330,2976,1830,3328),radius=52,fill=COLORS['paper'])
center(105,'GGS Beauty',38,'bold','accent')
center(150,'your style, your crown',24,'title','accent')
box((354,198,726,248),'accent',25)
center(208,'COWOK & CEWEK',26,'bold','white')
center(278,'Daftar Promo',69,'title','accent')

for i, offer in enumerate(DATA['offers']):
    y=404+i*132
    box((58,y,1022,y+118),'line',8)
    box((60,y+2,1020,y+116),'white',8)
    text(88,y+40,f'{i+1:02}',25,'bold','accent')
    text(151,y+20,offer['name'],31,'bold')
    text(151,y+68,offer['detail'],24,'body','muted')
    if offer['start']:
        text(986,y+10,'start',19,'body','muted','rt')
    text(986,y+40,f"{offer['price']:,}".replace(',','.'),42,'bold','accent','rt')

box((58,1228,1022,1666),'accent',8)
text(90,1258,'PAKET HAPPY',25,'bold','white')
text(986,1251,'Rp 250.000',45,'bold','white','rt')
text(90,1314,'Ujung rambut sampai ujung kaki',30,'title','white')
for j, label in enumerate(DATA['package']['services']):
    yy=1384+j*60
    text(92,yy,label,29,'body','white')
    if j<2:
        duration=DATA['package']['massage_minutes'] if j==0 else DATA['package']['lulur_minutes']
        text(984,yy,f'{duration} menit',26,'bold','white','rt')
box((82,1583,998,1642),'white',5)
center(1597,DATA['package']['period'],24,'bold','accent')
center(1720,'BOOKING NOW',37,'bold','accent')
center(1783,DATA['instagram'],28,'bold')
center(1833,DATA['phone'],31,'bold','accent')
# Fit all promo content inside the complete arch; never crop the hair frame.
inner = canvas.resize((1500,2667),Image.Resampling.LANCZOS)
layer = Image.new('RGB',cover.size,COLORS['paper'])
layer.paste(inner,(330,650))
ImageDraw.Draw(mask).rounded_rectangle((330,2976,1830,3328),radius=52,fill=255)
cover.paste(layer,(0,0),mask)
canvas = cover
output=ROOT/'public/ggs-story/ggs-story-19-promo.png'
canvas.save(output,optimize=True)
print(output,canvas.size,output.stat().st_size)
# Feed keeps the entire braid and plaque, trimming only outer satin bands.
feed = canvas.crop((0,430,2160,3430)).resize((2160,2880),Image.Resampling.LANCZOS)
feed_output = ROOT/'public/ggs-feed/ggs-feed-71-promo.png'
feed_output.parent.mkdir(parents=True,exist_ok=True)
feed.save(feed_output,optimize=True)
print(feed_output,feed.size,feed_output.stat().st_size)