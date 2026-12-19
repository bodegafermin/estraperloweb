# -*- coding: utf-8 -*-
"""Genera iconos, logo y og-image provisional (se puede sustituir por la foto de la fachada)."""
import os, io, cairosvg
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); A=os.path.join(W,'assets')
DOOR='''<g fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round">
<path d="M6 160V30h72v130"/><path d="M2 30h80M28 30V14l8-8h8l8 8v16"/>
<path d="M14 38h56v68H14zM14 112h56v42H14z"/><path d="M42 38v68M22 46h12v52H22zM50 46h12v52H50z" stroke-width="1.4"/>
<path d="M84 160V30l30 10v120"/>
<rect x="90" y="42" width="18" height="18"/><rect x="90" y="70" width="18" height="18"/><rect x="90" y="98" width="18" height="18"/><rect x="90" y="126" width="18" height="18"/></g>'''
open(os.path.join(A,'door.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 118 164" width="118" height="164" color="#F3EFE6">%s</svg>'%DOOR)
# --- iconos a partir del logo ORIGINAL (tarjeta): _fuente/logo-original-tarjeta.jpg
from PIL import ImageFilter
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'logo-original-tarjeta.jpg')
_g=Image.open(SRC).convert('L').crop((19,22,238,336))          # solo la puerta, sin el marco de la tarjeta
_m=_g.point(lambda v:0 if (255-v)<55 else min(255,int(((255-v)-55)*2.6)))                # líneas -> máscara
def logo_img(size,pad=0.12,bg=(43,52,56),fg=(243,239,230),thick=None):
    H=int(size*(1-2*pad)); W=round(H*_m.width/_m.height); k=4
    m=_m.resize((W*k,H*k),Image.BICUBIC)
    t=thick if thick else max(1,round(k*size/110))
    if t>1: m=m.filter(ImageFilter.MaxFilter(t*2+1 if t*2+1<=9 else 9))
    m=m.resize((W,H),Image.LANCZOS)
    im=Image.new('RGB',(size,size),bg); im.paste(Image.new('RGB',m.size,fg),((size-W)//2,(size-H)//2),m); return im
for n,sz in [('favicon-48',48),('favicon-96',96),('favicon-144',144),('favicon-192',192),('apple-touch-icon',180),('logo',512)]:
    logo_img(sz).save(os.path.join(A,n+'.png'),optimize=True)
logo_img(256).save(os.path.join(W,'favicon.ico'),sizes=[(16,16),(32,32),(48,48)])
for old in ('favicon-32.png',):
    f=os.path.join(A,old)
    if os.path.exists(f): os.remove(f)
if os.path.exists(os.path.join(A,'og-image.jpg')):
    print('og-image.jpg ya existe (foto real): no se sobrescribe'); raise SystemExit
# og-image provisional con la marca (TTF temporal desde woff2)
f=TTFont(os.path.join(A,'fonts','playfair-display-latin-700-normal.woff2')); f.flavor=None; b=io.BytesIO(); f.save(b); open('/tmp/pf.ttf','wb').write(b.getvalue())
f=TTFont(os.path.join(A,'fonts','inter-latin-400-normal.woff2')); f.flavor=None; b=io.BytesIO(); f.save(b); open('/tmp/inter.ttf','wb').write(b.getvalue())
im=Image.new('RGB',(1200,630),'#2B3438'); d=ImageDraw.Draw(im)
cairosvg.svg2png(bytestring=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 118 164"><g color="#A9B665">%s</g></svg>'%DOOR).encode(),write_to='/tmp/door.png',output_height=430)
door=Image.open('/tmp/door.png').convert('RGBA'); im.paste(door,(90,100),door)
def spaced(text,font,x,y,sp,fill):
    for ch in text:
        d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+sp
    return x
spaced('ESTRAPERLO',ImageFont.truetype('/tmp/pf.ttf',84),400,215,16,'#F3EFE6')
spaced('CUINA DE MERCAT · TAPES I PLATETS',ImageFont.truetype('/tmp/inter.ttf',24),404,330,5,'#A9B665')
spaced('BARCELONETA · BARCELONA',ImageFont.truetype('/tmp/inter.ttf',22),404,385,5,'#C9CFCA')
im.save(os.path.join(A,'og-image.jpg'),quality=82,optimize=True)
print('assets ok')
