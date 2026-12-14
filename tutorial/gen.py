from PIL import Image, ImageDraw, ImageFont
import os
W,H=360,640
F=lambda s,b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def phone(title,kind='iphone'):
 im=Image.new('RGB',(W,H),(242,243,245));d=ImageDraw.Draw(im)
 # Marco diferenciado: iPhone isla dinamica flotante; Android notch pegado arriba
 d.rounded_rectangle([8,8,W-8,H-8],42 if kind=='iphone' else 28,fill=(255,255,255),outline=(25,25,27),width=6)
 if kind=='iphone':
  d.rounded_rectangle([126,20,234,48],14,fill=(12,12,14)) # Dynamic Island
  d.ellipse([208,29,218,39],fill=(45,55,75))
 else:
  d.rounded_rectangle([132,8,228,38],14,fill=(12,12,14)) # notch Android
  d.rectangle([132,8,228,22],fill=(12,12,14))
  d.ellipse([174,16,186,28],fill=(45,55,75))
 d.text((28,62),title,font=F(24,True),fill=(20,20,20));return im,d
def pill(d,x,y,w,h,txt,bg,fg=(255,255,255),fs=19):
 d.rounded_rectangle([x,y,x+w,y+h],h//2,fill=bg);d.text((x+w/2,y+h/2),txt,font=F(fs,True),fill=fg,anchor='mm')
def row(d,y,icon,name,sub,btn=None,bg=(1,135,95)):
 d.rounded_rectangle([28,y,92,y+64],16,fill=(20,24,40));d.text((60,y+32),icon,font=F(24,True),fill=(120,220,255),anchor='mm')
 d.text((106,y+8),name,font=F(20,True),fill=(20,20,20));d.text((106,y+38),sub,font=F(15),fill=(95,99,104))
 if btn:pill(d,248,y+14,84,36,btn,bg,fs=16)
def note(d,txt,y=540):
 d.rounded_rectangle([28,y,W-28,y+64],16,fill=(230,244,234))
 for i,l in enumerate(txt.split('\n')):d.text((W/2,y+20+i*24),l,font=F(16,True),fill=(1,100,70),anchor='mm')
def save(im,n):
 os.makedirs(os.path.dirname(n),exist_ok=True);im.save(n,'WEBP',quality=72,method=6);print(n,os.path.getsize(n))
base=os.path.expanduser('~/workspace/valdoria-site/tutorial/')
shot=Image.open(os.path.expanduser('~/workspace/valdoria-site/lucha/entrega-fases-selector.jpg')).convert('RGB')
# iPhone
im,d=phone('App Store');d.rounded_rectangle([28,96,W-28,142],23,fill=(240,240,242));d.text((48,119),'⌕  PPSSPP',font=F(19),fill=(60,60,60),anchor='lm')
row(d,180,'P','PPSSPP','Henrik Rydgård','Obtener',(0,122,255));note(d,'Toca OBTENER\ne instala PPSSPP');save(im,base+'iphone-1-tienda.webp')
im,d=phone('felixvaldoria.github.io');d.text((28,100),'STEEL & SHADOW',font=F(23,True),fill=(20,20,20))
for i,(t,on) in enumerate([('iPhone',1),('Android',0),('PSP',0)]):pill(d,28+i*104,160,96,44,t,(1,135,95) if on else (241,243,244),(255,255,255) if on else (60,60,60),16)
pill(d,28,240,W-56,56,'Descargar',(1,135,95));note(d,'Elige iPhone\ny toca Descargar');save(im,base+'iphone-2-web.webp')
im,d=phone('Descargas');row(d,140,'▣','SteelAndShadow…','Safari');note(d,'El archivo .PBP\nqueda en Descargas');save(im,base+'iphone-3-archivo.webp')
im,d=phone('Archivo .PBP');d.text((28,110),'Abrir con PPSSPP',font=F(20,True),fill=(20,20,20));row(d,170,'P','PPSSPP','Emulador PSP');note(d,'Toca el archivo\ny ábrelo con PPSSPP');save(im,base+'iphone-4-abrir.webp')
im,d=phone('PPSSPP');im.paste(shot.resize((304,171)),(28,150));d.text((28,350),'STEEL & SHADOW',font=F(22,True),fill=(20,20,20));note(d,'El juego abre directo\nsin descomprimir');save(im,base+'iphone-5-juego.webp')
# Android
im,d=phone('Google Play','android');d.rounded_rectangle([28,96,W-28,142],23,fill=(240,240,242));d.text((48,119),'⌕  PPSSPP',font=F(19),fill=(60,60,60),anchor='lm')
row(d,180,'P','PPSSPP','Henrik Rydgård','Instalar');note(d,'Toca Instalar\ne instala PPSSPP');save(im,base+'android-1-tienda.webp')
im,d=phone('felixvaldoria.github.io','android');d.text((28,100),'STEEL & SHADOW',font=F(23,True),fill=(20,20,20))
for i,(t,on) in enumerate([('iPhone',0),('Android',1),('PSP',0)]):pill(d,28+i*104,160,96,44,t,(1,135,95) if on else (241,243,244),(255,255,255) if on else (60,60,60),16)
pill(d,28,240,W-56,56,'Descargar',(1,135,95));note(d,'Elige Android\ny toca Descargar');save(im,base+'android-2-web.webp')
im,d=phone('Descargas','android');row(d,140,'ZIP','steel-and-sh…','Descargas','Extraer');note(d,'Toca el ZIP\ny extráelo');save(im,base+'android-3-zip.webp')
im,d=phone('Carpeta extraída','android')
for i,t in enumerate(['PSP','  GAME','    SteelAndShadow','      EBOOT.PBP']):d.text((40,150+i*52),('▸ '+t),font=F(20,True),fill=(20,20,20))
note(d,'Dentro va PSP/GAME\nsin renombrar nada');save(im,base+'android-4-carpeta.webp')
im,d=phone('PPSSPP');row(d,130,'S','STEEL & SHADOW','PSP/GAME/SteelAndShadow');im.paste(shot.resize((304,171)),(28,240));note(d,'Elige el juego\nen la lista de PPSSPP');save(im,base+'android-5-juego.webp')
