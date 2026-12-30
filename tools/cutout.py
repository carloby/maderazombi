# Saca el fondo blanco de los recortes de piezas: alfa real por relleno desde los bordes
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC=ROOT+'/img'; OUT=ROOT+'/img/w'
CROP={'p-peces':(0,300,285,1317)}
def cut(name):
    im=Image.open(f'{SRC}/{name}.jpg').convert('RGB')
    if name in CROP: im=im.crop(CROP[name])
    a=np.asarray(im).astype(np.int16)
    mn=a.min(2); sat=a.max(2)-mn
    white=(mn>222)&(sat<22)
    lab,n=ndi.label(white)
    edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    bg=np.isin(lab,list(edge))
    bg=ndi.binary_opening(bg,iterations=1)
    fg=~bg
    fg=ndi.binary_fill_holes(fg)
    keep,_=ndi.label(fg); sizes=ndi.sum(fg,keep,range(1,keep.max()+1))
    big=np.argmax(sizes)+1 if len(sizes) else 0
    # conserva componentes grandes (piezas con varias maderas)
    ok=[i+1 for i,s in enumerate(sizes) if s>0.01*fg.size]
    fg=np.isin(keep,ok)
    fg=ndi.binary_erosion(fg,iterations=1)
    al=Image.fromarray((fg*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    rgba=im.copy(); rgba.putalpha(al)
    bb=rgba.getbbox(); rgba=rgba.crop(bb)
    for suf,L in (('',1300),('-s',640)):
        r=rgba.copy(); r.thumbnail((L,L),Image.LANCZOS)
        r.save(f'{OUT}/{name}{suf}.webp','WEBP',quality=84,method=6)
    return rgba.size
import os; os.makedirs(OUT,exist_ok=True)
for n in ['p-ballena','p-caballas','p-cruz','p-fabrica','p-masso','p-peces','p-warhol']:
    print(n,cut(n))
