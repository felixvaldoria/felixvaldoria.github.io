#!/usr/bin/env python3
"""Genera portadas-reel/<id>.jpg: recorte VERTICAL a pantalla completa
(9:19.5, como un reel de Facebook) de la portada horizontal, centrado en
las caras (campo foco). Se corta por el 86% de la altura para dejar fuera
la franja inferior donde suele ir el texto gigante, y el velo inferior de
la página termina de taparlo. Sin bandas ni fondo difuminado: la imagen
llena la pantalla. Ejecutar tras añadir historias nuevas."""
import json, os
from PIL import Image, ImageFilter
base = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(base, 'historias.json')))
os.makedirs(os.path.join(base, 'portadas-reel'), exist_ok=True)
os.makedirs(os.path.join(base, 'portadas-mini'), exist_ok=True)
hechas = 0
for h in data['historias']:
    src = os.path.join(base, 'portadas-hd', h['id'] + '.jpg')
    if not os.path.exists(src):
        src = os.path.join(base, 'portadas', h['id'] + '.jpg')
    if not os.path.exists(src):
        print('sin portada', h['id']); continue
    im = Image.open(src).convert('RGB')
    w, hh = im.size
    ch = int(hh * 0.86)               # fuera la franja del texto gigante
    cw = int(ch * 9 / 19.5)           # vertical de pantalla de teléfono
    foco = h.get('foco', 50)
    cx = foco / 100 * (w - 340) + 170  # centro estimado de las caras
    x = max(0, min(w - cw, int(cx - cw / 2)))
    crop = im.crop((x, 0, x + cw, ch)).resize((420, 910), Image.LANCZOS)
    crop = crop.filter(ImageFilter.UnsharpMask(radius=2, percent=65, threshold=2))
    crop.save(os.path.join(base, 'portadas-reel', h['id'] + '.jpg'), quality=68, optimize=True, progressive=True)
    crop.resize((200, 433), Image.LANCZOS).save(os.path.join(base, 'portadas-mini', h['id'] + '.jpg'), quality=68, optimize=True, progressive=True)
    hechas += 1
print('portadas-reel 420x910 y portadas-mini 200x433 generadas:', hechas)
