"""Embedded Feed 72: original portraits on the complete Feed 71 hair frame."""
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FONTS = ROOT / 'scripts/ggs-story/promo-inputs'
PALETTE = {'paper': '#fff4f8', 'ink': '#381225', 'accent': '#bf145b',
           'line': '#edc7d7', 'white': '#ffffff', 'shadow': '#c78ba6'}
cover = Image.open(ROOT / 'public/ggs-story/ggs-story-17-nail-art.png').convert('RGB')
other = Image.open(ROOT / 'public/ggs-story/ggs-story-18-massage.png').convert('RGB')
opening = np.max(np.abs(np.asarray(cover).astype(int)-np.asarray(other).astype(int)), axis=2)>24
edges = []
for y in range(500,3184):
    xs = np.flatnonzero(opening[y])
    if xs.size:
        edges.extend([(int(xs[0]),y),(int(xs[-1]),y)])
hull = ConvexHull(edges)
mask = Image.new('L', cover.size)
ImageDraw.Draw(mask).polygon([edges[i] for i in hull.vertices], fill=255)
ImageDraw.Draw(mask).rounded_rectangle((330,2976,1830,3328),radius=52,fill=255)
cover.paste(Image.new('RGB',cover.size,PALETTE['paper']),(0,0),mask)
# Same emblem-free satin top as slide 71.
pixels = np.asarray(cover).copy()
blend = np.linspace(0,1,360)[None,:,None]
patch = Image.fromarray((pixels[80:420,900:901]*(1-blend)+pixels[80:420,1259:1260]*blend).astype('uint8'))
feather = Image.new('L',patch.size)
ImageDraw.Draw(feather).rectangle((12,12,348,328),fill=255)
cover.paste(patch,(900,80),feather.filter(ImageFilter.GaussianBlur(8)))
layer = Image.new('RGB',cover.size,PALETTE['paper'])
draw = ImageDraw.Draw(layer)

def text(x,y,label,size=60,face='bold',color='accent',anchor='mt'):
    font = ImageFont.truetype(str(FONTS/(face+'.ttf')),size)
    draw.text((x,y),label,font=font,fill=PALETTE[color],anchor=anchor)

def portrait(name,rect,crop=None):
    source = ImageOps.exif_transpose(Image.open(HERE/'therapist-inputs'/f'{name}.jpeg')).convert('RGB')
    if crop:
        source = source.crop(crop)
    x,y,w,h = rect
    # No generation, face replacement, skin smoothing or colour changes.
    photo = ImageOps.fit(source,(w,h),method=Image.Resampling.LANCZOS,centering=(.5,.40))
    photo = photo.filter(ImageFilter.UnsharpMask(radius=1.2,percent=75,threshold=4))
    layer.paste(photo,(x,y))

text(1080,720,'GGS BEAUTY',46)
text(1080,808,'Kenalan dengan',88,'title')
text(1080,922,'Terapis Kami',140,'title')
draw.line((855,1098,1305,1098),fill=PALETTE['line'],width=5)
for name,label,x in [('siti','Teh Siti',390),('anggi','Teh Anggi',1110)]:
    y,w,h = 1190,660,1060
    draw.rounded_rectangle((x+10,y+16,x+w+10,y+h+16),radius=16,fill=PALETTE['shadow'])
    draw.rounded_rectangle((x,y,x+w,y+h),radius=16,fill=PALETTE['white'],outline=PALETTE['line'],width=3)
    portrait(name,(x+22,y+22,w-44,866))
    text(x+w//2,y+928,label,66)
    text(x+w//2,y+1011,'TERAPIS GGS BEAUTY',24,'body','ink')
# A broad third card keeps Deni's face as readable as the two upper portraits.
draw.rounded_rectangle((400,2320,1780,2930),radius=16,fill=PALETTE['shadow'])
draw.rounded_rectangle((390,2304,1770,2914),radius=16,fill=PALETTE['white'],outline=PALETTE['line'],width=3)
portrait('deni',(412,2326,510,566),(90,35,680,880))
text(1350,2488,'A Deni',86)
text(1350,2610,'TERAPIS',35,'body','ink')
text(1350,2662,'GGS BEAUTY',35,'body','ink')
text(1080,3050,'Kenal lebih dekat,',48,'title')
text(1080,3123,'nyaman saat perawatan.',48,'title')
text(1080,3221,'@ggsbeauty.hair.co',32,'bold','ink')
cover.paste(layer,(0,0),mask)
feed = cover.crop((0,430,2160,3430)).resize((2160,2880),Image.Resampling.LANCZOS)
output = ROOT/'public/ggs-feed/ggs-feed-72-terapis.png'
output.parent.mkdir(parents=True,exist_ok=True)
feed.save(output,optimize=True)
print(output,feed.size,output.stat().st_size)