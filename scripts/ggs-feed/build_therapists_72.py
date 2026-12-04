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

def card(name,label,number,x,y,angle,crop=None,scale=1):
    portrait_files = {'siti': 'siti-pink.png', 'anggi': 'anggi-pink.png', 'deni': 'deni-cream.png'}
    source = ImageOps.exif_transpose(Image.open(HERE/'therapist-inputs'/portrait_files[name])).convert('RGB')
    if crop:
        source = source.crop(crop)
    w,h = 660,1030
    panel = Image.new('RGBA',(w,h))
    pd = ImageDraw.Draw(panel)
    pd.rounded_rectangle((0,0,w-1,h-1),radius=18,fill=PALETTE['white'],outline=PALETTE['line'],width=4)
    # Clothing colours are prepared separately; every portrait keeps its original facial pixels.
    photo = ImageOps.fit(source,(612,822),method=Image.Resampling.LANCZOS,centering=(.5,.40))
    photo = photo.filter(ImageFilter.UnsharpMask(radius=1.2,percent=75,threshold=4))
    pm = Image.new('L',photo.size)
    ImageDraw.Draw(pm).rounded_rectangle((0,0,611,821),radius=170,fill=255)
    panel.paste(photo,(24,24),pm)
    pd.text((330,883),label,font=ImageFont.truetype(str(FONTS/'title.ttf'),72),fill=PALETTE['accent'],anchor='mt')
    pd.line((210,980,450,980),fill=PALETTE['line'],width=3)
    pd.ellipse((43,42,133,132),fill=PALETTE['paper'],outline=PALETTE['line'],width=3)
    pd.text((88,66),number,font=ImageFont.truetype(str(FONTS/'bold.ttf'),32),fill=PALETTE['accent'],anchor='mt')
    if scale != 1:
        panel=panel.resize((round(w*scale),round(h*scale)),Image.Resampling.LANCZOS)
    panel=panel.rotate(angle,Image.Resampling.BICUBIC,expand=True)
    alpha=panel.getchannel('A')
    shadow=Image.new('RGBA',panel.size,PALETTE['shadow'])
    shadow.putalpha(alpha.point(lambda a: int(a*.35)))
    shadow=shadow.filter(ImageFilter.GaussianBlur(18))
    layer.paste(shadow,(x+12,y+26),shadow)
    layer.paste(panel,(x,y),panel)

text(1080,720,'GGS BEAUTY',46)
text(1080,820,'Kenalan',135,'title')
text(1080,978,'lebih dekat',80,'title')
draw.line((855,1096,1305,1096),fill=PALETTE['line'],width=5)
# A fanned portrait collection: equal photo scale, no horizontal empty card.
card('siti','Teh Siti','01',335,1180,5)
card('anggi','Teh Anggi','02',1085,1180,-5)
card('deni','A Deni','03',842,2260,0,(90,35,680,1060),.72)
# Key the lettering's white plate without modifying the botanical colours.
art=Image.open(HERE/'therapist-inputs/terapis-botanical.png').convert('RGBA')
ap=np.asarray(art).copy()
alpha=np.clip((255-ap[:,:,:3].min(axis=2).astype(float))*5,0,255).astype('uint8')
ap[:,:,3]=alpha
art=Image.fromarray(ap)
bounds=art.getbbox()
if bounds:
    art=art.crop(bounds)
art.thumbnail((1350,306),Image.Resampling.LANCZOS)
layer.paste(art,((2160-art.width)//2,3020),art)
cover.paste(layer,(0,0),mask)
feed = cover.crop((0,430,2160,3430)).resize((2160,2880),Image.Resampling.LANCZOS)
output = ROOT/'public/ggs-feed/ggs-feed-72-terapis.png'
output.parent.mkdir(parents=True,exist_ok=True)
feed.save(output,optimize=True)
print(output,feed.size,output.stat().st_size)