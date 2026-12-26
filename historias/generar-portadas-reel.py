#!/usr/bin/env python3
"""Genera portadas-reel/<id>.jpg: recorte cuadrado de la portada
horizontal, centrado en las caras (campo foco) y cortando por arriba del
texto gigante de abajo. Ejecutar tras añadir historias nuevas."""
import json, os
from PIL import Image
base = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(base, 'historias.json')))
os.makedirs(os.path.join(base, 'portadas-reel'), exist_ok=True)
hechas = 0
for h in data['historias']:
    src = os.path.join(base, 'portadas-hd', h['id'] + '.jpg')
    if not os.path.exists(src):
        src = os.path.join(base, 'portadas', h['id'] + '.jpg')
    if not os.path.exists(src):
        print('sin portada', h['id']); continue
    im = Image.open(src).convert('RGB')
    w, hh = im.size
    ch = int(hh * 0.63)          # por encima del texto gigante inferior
    cw = ch
    foco = h.get('foco', 50)
    cx = foco / 100 * (w - 340) + 170   # centro estimado de las caras
    x = max(0, min(w - cw, int(cx - cw / 2)))
    crop = im.crop((x, 0, x + cw, ch)).resize((520, 520), Image.LANCZOS)
    crop.save(os.path.join(base, 'portadas-reel', h['id'] + '.jpg'), quality=78)
    hechas += 1
print('portadas-reel generadas:', hechas)
