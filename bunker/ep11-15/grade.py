import sys
from PIL import Image, ImageDraw, ImageFont
# uso: grade.py saida.jpg povy_grid.jpg "titulo" nossa1 nossa2 nossa3
AN="/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
out,gridf,tit,*nossas=sys.argv[1:]
g=Image.open(gridf).convert('RGB')
W,H=g.size; cw=360; ch=int(cw*9/16)
# recorta as capas do POVY da tela (grade de 360 px)
povy=[g.crop((c*cw,r*ch+ r*0, c*cw+cw, r*ch+ch)) for r,c in [(0,0),(0,1),(0,2),(1,2),(2,2),(1,0)]]
tw,th=360,203; pad=16
F=ImageFont.truetype(AN,28); f2=ImageFont.truetype(AN,22)
canvas=Image.new('RGB',(pad+3*(tw+pad), 70+2*(th+60)+ 40+ 3*(160+30)),(15,15,15))
d=ImageDraw.Draw(canvas)
d.text((pad,18),tit,font=F,fill=(255,255,255))
y=70
d.text((pad,y-4),"POVY (modelo, capas reais)",font=f2,fill=(170,170,170)); y+=28
for i,p in enumerate(povy[:3]):
    canvas.paste(p.resize((tw,th)),(pad+i*(tw+pad),y))
y+=th+30
d.text((pad,y-4),"BEN ÜBERLEBT (nossas 3, A/B)",font=f2,fill=(255,214,40)); y+=28
for i,n in enumerate(nossas):
    im=Image.open(n).convert('RGB').resize((tw,th),Image.LANCZOS)
    canvas.paste(im,(pad+i*(tw+pad),y)); d.text((pad+i*(tw+pad)+6,y+th+4),f"Capa {i+1}",font=f2,fill=(255,255,255))
y+=th+40
d.text((pad,y-4),"Tamanho de celular (feed), misturadas com o POVY",font=f2,fill=(170,170,170)); y+=28
mix=[povy[3],Image.open(nossas[0]),povy[4],Image.open(nossas[1]),povy[5],Image.open(nossas[2])]
sw,sh=168,95
for i,m in enumerate(mix):
    canvas.paste(m.convert('RGB').resize((sw,sh),Image.LANCZOS),(pad+i*(sw+12),y))
canvas=canvas.crop((0,0,canvas.width,y+sh+20))
canvas.save(out,quality=92); print(out,canvas.size)
