"""Genera thumb.jpg (1200x630). Uso: python3 tools/thumb.py PROMETIDAS CUMPLIDAS ABIERTOS TOTAL DIAS_PROM MEDIANA"""
import sys
from PIL import Image, ImageDraw, ImageFont
pr,cu,ab,tot,dp,med=sys.argv[1:7]
W,H=1200,630
im=Image.new('RGB',(W,H),'#f4f2ec');d=ImageDraw.Draw(im)
F='/usr/share/fonts/opentype/inter/'
def f(n,s): return ImageFont.truetype(F+n,s)
d.rectangle([0,0,W,14],fill='#c4221b')
d.text((64,58),'EDIFICIO ESPACIO FREIRE · LOS ÁNGELES',font=f('Inter-SemiBold.otf',26),fill='#555')
d.text((64,110),'Inmobiliaria Aitue',font=f('Inter-ExtraBold.otf',64),fill='#16181d')
d.text((64,186),f'prometió con fecha {pr} arreglos.',font=f('Inter-ExtraBold.otf',64),fill='#16181d')
d.text((64,262),f'Cumplió {cu}.',font=f('Inter-ExtraBold.otf',64),fill='#c4221b')
d.line([64,380,1136,380],fill='#16181d',width=4)
for i,(n,l,r) in enumerate([(f'{ab} de {tot}','casos abiertos',1),(dp,'días abiertos en promedio',1),(med,'días en responder (mediana)',0)]):
  x=64+i*370
  d.text((x,400),n,font=f('Inter-ExtraBold.otf',72),fill='#c4221b' if r else '#16181d')
  d.text((x,490),l,font=f('Inter-Medium.otf',26),fill='#555')
d.text((64,566),'espaciofreire.cl',font=f('Inter-Bold.otf',28),fill='#16181d')
im.save('thumb.jpg',quality=88)
