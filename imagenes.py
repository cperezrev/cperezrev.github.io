#!/usr/bin/env python3
"""Genera assets/<nombre>-<ancho>.jpg y .webp desde originales/ (recortes fijos)."""
import os
from PIL import Image
O,A='originales','assets'
def crop_ref(im,box,ref_w):  # box en coordenadas de una imagen de ancho ref_w
    k=im.width/ref_w; return im.crop(tuple(int(v*k) for v in box))
SPECS={
 'foto':  (lambda im: crop_ref(im,(155,300,1305,1450),1500),[240,480]),
 'equipo':(lambda im: im.crop((0,962,1376,962+917)),[400,700,1000]),   # equipo centrado, 3:2
 'arrodillado':(lambda im: im.crop((0,20,720,1100)),[300,450,700]),    # vertical 2:3, con marca de agua
 'cuenca':(lambda im: im.crop((305,1322,1754,2288)),[400,700,1000]),
 'gato':  (lambda im: crop_ref(im,(230,330,1330,1705),1500),[300,450,700]),
}
SRC={'foto':'foto.jpg','equipo':'equipo.jpg','cuenca':'cuenca-montaje.jpg','gato':'gato.jpg','arrodillado':'cuenca-arrodillado.jpg'}
for n,(fn,ws) in SPECS.items():
    base=fn(Image.open(f'{O}/{SRC[n]}').convert('RGB'))
    for w in ws:
        h=round(base.height*w/base.width); im=base.resize((w,h),Image.LANCZOS)
        im.save(f'{A}/{n}-{w}.jpg',quality=80,optimize=True,progressive=True)
        im.save(f'{A}/{n}-{w}.webp',quality=78,method=6)
    print(n,base.size,ws)
