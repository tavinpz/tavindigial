# Hot Pan, Cold Butter: motor v3 (hp002, hp003, hp004) — código

Gerado em 30/12/2026. Ordem: `parse.py` → `gen.py` + `conv.py` (voz) → `prof.py` (profundidade) → `filme.py V seg w nw` → `mix.py V` → `final.py V video`. Pasta original `/home/claude/motor`. Roteiros em `hot-pan-hp002-004-roteiros.md`.

## tudo.sh
```
cd /home/claude/motor
for V in potato beef cabbage; do
 for w in 0 1; do python3 filme.py $V seg $w 2 > log_$V$w.txt 2>&1 & done; wait
 python3 mix.py $V > log_mix_$V.txt 2>&1; python3 final.py $V video > log_fin_$V.txt 2>&1; echo PRONTO $V $(date +%H:%M)
done

```

## voz.sh
```
cd /home/claude/motor
for w in 0 1; do OMP_NUM_THREADS=1 python3 gen.py $w 2 beef potato cabbage & done; wait
for w in 0 1; do python3 conv.py $w 2 beef potato cabbage & done; wait; echo VOZ_OK

```

## parse.py
```python
import re,json,sys
SAY=[('El Reno','El Reeno'),('Parmentier','Par-mahn-tyay'),('Salisbury','Sawlsbury'),('griddle cook','griddle cook')]
def parse(f):
    out=[]
    for ln in open(f+'.txt'):
        ln=ln.strip()
        if not ln:continue
        h,x=ln.split('|',1);h=h.split();i,k=h[0],h[1];arg=h[2] if len(h)>2 else None
        pre=[]
        if k in 'QA':
            m=re.match(r'\{([^}]*)\}',x);pre=m.group(1).split(',');x=x[m.end():]
        ch=[];pos=0
        for m in re.finditer(r'\{([^}]*)\}(?:\[([^\]]*)\])?',x):
            t=x[pos:m.start()].strip();pos=m.end()
            ch.append(dict(txt=t,shots=m.group(1).split(','),over=m.group(2)))
        r=x[pos:].strip()
        if r:ch.append(dict(txt=r,shots=pre,over=None))
        # overlay as vezes vem depois de outro texto: [..] solto
        for c in ch:
            assert '[' not in c['txt'] and '{' not in c['txt'],(i,c['txt'])
        S=[]
        for c in ch:
            ss=[z.strip() for z in re.split(r'(?<=[.!?])\s+',c['txt']) if z.strip()]
            c['n']=[len(S),len(S)+len(ss)];S+=ss
        out.append(dict(id=i,k=k,arg=arg,ch=ch,sents=S))
    assert len({o['id'] for o in out})==len(out);return out
if __name__=='__main__':
    for f in ('beef','potato','cabbage'):
        L=parse(f);json.dump(L,open(f'v/{f}.json','w'),indent=1)
        w=sum(len(s.split()) for o in L for s in o['sents']);n=sum(len(c['shots']) for o in L for c in o['ch'])
        print(f,len(L),'blocos',w,'palavras ~%.1f min'%((w/2.62+len(L)*.5+30)/60),n,'planos')

```

## gen.py
```python
import json,sys,os,hashlib,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from parse import SAY,parse
K=Kokoro('kokoro.onnx','voices.bin');w,nw=int(sys.argv[1]),int(sys.argv[2])
J=[]
for f in sys.argv[3:]:
    os.makedirs(f'v/{f}',exist_ok=True)
    for o in parse(f):J.append((f,o))
for n,(f,o) in enumerate(J):
    if n%nw!=w:continue
    h=hashlib.md5(json.dumps(o['sents']).encode()).hexdigest()[:8];p=f"v/{f}/{o['id']}"
    if os.path.exists(p+'.json') and json.load(open(p+'.json'))['h']==h:continue
    P=[];tm=[];c=0
    for s in o['sents']:
        q=s
        for a,b in SAY:q=q.replace(a,b)
        if o['k']=='T':q=q.replace(': ','. ')
        a,sr=K.create(q,voice='af_bella',speed=0.89,lang='en-us');a=np.asarray(a,np.float32);i=np.where(np.abs(a)>.008)[0];a=a[max(0,i[0]-200):i[-1]+500]
        k=len(s.split());g=.36 if k<=3 else (.5 if k<=9 else .64)
        tm.append([c/sr,(c+len(a))/sr,s]);z=np.zeros(int(g*sr),np.float32);P+=[a,z];c+=len(a)+len(z)
    sf.write(p+'.wav',np.concatenate(P),24000);json.dump(dict(h=h,tm=tm),open(p+'.json','w'))
    if os.path.exists(p+'.c.wav'):os.remove(p+'.c.wav')
print('gen ok',w)

```

## conv.py
```python
import warnings;warnings.filterwarnings('ignore')
import sys,types,os,glob
sys.path.insert(0,'/home/claude/OpenVoice');w=types.ModuleType('wavmark');sys.modules['wavmark']=w;w.load_model=lambda:type('M',(),{'to':lambda s,d:None})()
from openvoice.api import ToneColorConverter
import torch;torch.set_num_threads(1)
C=ToneColorConverter('conv/config.json',device='cpu');C.watermark_model=None;C.load_ckpt('conv/checkpoint.pth')
T=C.extract_se(['ref/f01.wav','ref/f02.wav']);W,NW=int(sys.argv[1]),int(sys.argv[2])
F=sorted(x for f in sys.argv[3:] for x in glob.glob(f'v/{f}/*.wav') if not x.endswith('.c.wav'))
for f in F[W::NW]:
    o=f[:-4]+'.c.wav'
    if os.path.exists(o):continue
    C.convert(audio_src_path=f,src_se=C.extract_se([f]),tgt_se=T,output_path=o+'.t.wav',message='x');os.replace(o+'.t.wav',o)
print('conv ok')

```

## prof.py
```python
"""profundidade de cada foto (MiDaS small, github isl-org) -> dep/<nome>.png ; foto ampliada -> big/<nome>.jpg"""
import cv2,glob,os,sys,numpy as np,onnxruntime as ort
os.makedirs('dep',exist_ok=True);os.makedirs('big',exist_ok=True)
o=ort.SessionOptions();o.intra_op_num_threads=1;S=ort.InferenceSession('midas.onnx',o);inp=S.get_inputs()[0].name
M,D=np.array([.485,.456,.406],np.float32),np.array([.229,.224,.225],np.float32)
for f in sorted(glob.glob('img/*.jpg')):
    n=os.path.basename(f)[:-4]
    if os.path.exists(f'dep/{n}.png') and os.path.getmtime(f'dep/{n}.png')>os.path.getmtime(f):continue
    im=cv2.imread(f);h,w=im.shape[:2];r=16/9
    if w/h>r:x=int((w-h*r)/2);im=im[:,x:w-x]
    else:y=int((h-w/r)/2);im=im[y:h-y]
    b=cv2.resize(im,(2304,1296),interpolation=cv2.INTER_LANCZOS4);g=cv2.GaussianBlur(b,(0,0),1.6);b=cv2.addWeighted(b,1.45,g,-.45,0);cv2.imwrite(f'big/{n}.jpg',b,[1,94])
    x=((cv2.cvtColor(cv2.resize(im,(256,256),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)/255.-M)/D).astype(np.float32).transpose(2,0,1)[None]
    d=S.run(None,{inp:x})[0].squeeze();a,c=np.percentile(d,2),np.percentile(d,98);d=np.clip((d-a)/(c-a+1e-6),0,1);d=cv2.resize(d,(480,270),interpolation=cv2.INTER_CUBIC);d=cv2.GaussianBlur(d,(0,0),5);cv2.imwrite(f'dep/{n}.png',(np.clip(d,0,1)*255).astype(np.uint8))
print(len(glob.glob('dep/*.png')))

```

## core.py
```python
import json,sys,os,glob,subprocess,random,zlib,math,numpy as np,skia
from PIL import Image,ImageFilter
W,H,FPS=1920,1080,30
TF=lambda f:skia.Typeface.MakeFromFile('fonts/'+f+'.ttf')
ALFA,DM,DB,DX,ANT=TF('Alfa'),TF('DM-M'),TF('DM-B'),TF('DM-X'),TF('Anton-Regular')
YEL,INK,RED,CREAM,CHAR='#FFCF40','#1D1512','#C8260F','#FFF6DF','#17120F'
def C(h,a=255): h=h.lstrip('#'); return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(max(0,min(255,a))))
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
def ease(x): x=clamp(x); return x*x*(3-2*x)
def eout(x): x=clamp(x); return 1-(1-x)**3
def back(x):
    x=clamp(x); return 0 if x<=0 else 1+2.4*(x-1)**3+1.4*(x-1)**2
def P(col,a=255,st=0,blur=0):
    p=skia.Paint(AntiAlias=True,Color=C(col,a))
    if st: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(st);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
fw=lambda s,tf,z:skia.Font(tf,z).measureText(s)
def text(c,s,x,y,tf,z,col=CREAM,a=255,al='l',sh=True):
    f=skia.Font(tf,z);f.setSubpixel(True);w=f.measureText(s);x=x-w/2 if al=='c' else (x-w if al=='r' else x)
    if sh: c.drawString(s,x+2,y+4,f,P('#000000',a*.55,0,9))
    c.drawString(s,x,y,f,P(col,a));return w
def wrap(s,tf,z,mw):
    out,cur=[],''
    for w in s.split():
        t=(cur+' '+w).strip()
        if fw(t,tf,z)<=mw or not cur: cur=t
        else: out.append(cur);cur=w
    return out+[cur]
def rr(c,x,y,w,h,r,p): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),p)
def shadow(c,x,y,w,h,r,a=150,b=24): rr(c,x+4,y+14,w,h,r,P('#000000',a,0,b))
SMP=skia.SamplingOptions(skia.CubicResampler.Mitchell())
_I={}
def img(p):
    if p not in _I:
        if len(_I)>30:_I.clear()
        im=skia.Image.open(p)
        if p.startswith('img/') and im.width()<2300 and 'bg_' not in p:
            sf=skia.Surface(2304,round(2304*im.height()/im.width()));sf.getCanvas().drawImageRect(im,skia.Rect.MakeWH(sf.width(),sf.height()),SMP,skia.Paint());im=sf.makeImageSnapshot()
        _I[p]=im.makeRasterImage()
    return _I[p]
_B={}
def blur(p):
    if p not in _B:
        im=Image.open(p).convert('RGB').resize((480,270),Image.BILINEAR).filter(ImageFilter.GaussianBlur(9));a=np.ascontiguousarray(np.dstack([np.asarray(im),np.full((270,480),255,np.uint8)]));_B[p]=skia.Image.fromarray(a,colorType=skia.kRGBA_8888_ColorType)
    return _B[p]
def cover(c,im,z=1.,cx=.5,cy=.5,a=255):
    iw,ih=im.width(),im.height();s=max(W/iw,H/ih)*z;dw,dh=iw*s,ih*s;mx,my=(dw-W)/2,(dh-H)/2
    x=-mx+clamp((.5-cx)*dw,-mx,mx);y=-my+clamp((.5-cy)*dh,-my,my);p=skia.Paint(AntiAlias=True);p.setAlphaf(a/255);c.drawImageRect(im,skia.Rect.MakeXYWH(x,y,dw,dh),LIN if iw>=1900 else SMP,p)
LIN=skia.SamplingOptions(skia.FilterMode.kLinear)
VIG=skia.Paint(Shader=skia.GradientShader.MakeRadial((W/2,H/2),W*.8,[C('#000000',0),C('#000000',0),C('#000000',80)],[0,.62,1]))
def lin(x0,y0,x1,y1,cols,pos=None): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],cols,pos))
NAMES={1:'THE SLIDE',2:'THE HISS',3:'THE QUIET',4:'THE NUT',5:'THE SMOKE'}
SCOL={1:'#FFE28A',2:'#FFF6DF',3:'#FFCF40',4:'#C77A23',5:'#4A403B'}
def meter(c,n,a=1.,pulse=0):
    """Assinatura: régua dos 5 sinais no canto."""
    if a<=0:return
    bw=5*62+44;x0=W-60-bw;y0=44;rr(c,x0,y0,bw,76,38,P(CHAR,200*a))
    for i in range(1,6):
        x=x0+22+31+(i-1)*62;y=y0+38;on=i==n;done=i<n
        c.drawCircle(x,y,25 if on else 15,P(YEL if on else ('#C9A23A' if done else '#6B5C50'),255*a))
        if on:text(c,str(i),x,y+12,ALFA,34,INK,255*a,'c',False)
    if n: 
        w=fw(NAMES[n],ALFA,34);rr(c,x0-w-64,y0,w+48,76,38,P(YEL,255*a));text(c,NAMES[n],x0-w-40,y0+50,ALFA,34,INK,255*a,'l',False)

_V=[]
def vig(c):
    if not _V:
        sf=skia.Surface(W,H);sf.getCanvas().clear(0);sf.getCanvas().drawPaint(VIG);_V.append(sf.makeImageSnapshot().makeRasterImage())
    c.drawImage(_V[0],0,0)

```

## diag.py
```python
"""animações do porquê, por cima do motor de cortes da panela (dia.py)."""
from core import *
from dia import bg,flame,pan,layer,bubbles,foam,steam,thermo,cap,BASE,lin
import random
R=random.Random
def say(c,s,u,y=300,x=180):
    if u<=0:return
    k=eout(u/.4);w=fw(s,ALFA,62)+80;rr(c,x,y-78,w*k,110,20,P(YEL));c.save();c.clipRect(skia.Rect.MakeXYWH(x,y-90,w*k,130));text(c,s,x+40,y,ALFA,62,INK,255,'l',False);c.restore()
def blob(c,x,y,s,col,seed,sq=1.,edge='#00000055'):
    r=R(seed);p=skia.Path();n=9;pts=[]
    for i in range(n):
        a=i/n*math.tau;q=s*(.82+.3*r.random());pts.append((x+q*math.cos(a)*1.25,y+q*math.sin(a)*sq))
    p.moveTo((pts[-1][0]+pts[0][0])/2,(pts[-1][1]+pts[0][1])/2)
    for i in range(n):b=pts[(i+1)%n];p.quadTo(*pts[i],(pts[i][0]+b[0])/2,(pts[i][1]+b[1])/2)
    c.drawPath(p,P(col));c.drawPath(p,P('#000000',60,4))
def mix(a,b,q):
    a=[int(a[i:i+2],16) for i in(1,3,5)];b=[int(b[i:i+2],16) for i in(1,3,5)];q=clamp(q);return '#%02X%02X%02X'%tuple(int(a[i]+(b[i]-a[i])*q) for i in range(3))
def carne(c,t,q,brown,n=9,sq=.8):
    r=R(5)
    for i in range(n):blob(c,120+i*(1680/(n-1))+r.uniform(-14,14),BASE-82-r.uniform(0,36),112*(1-.16*q),mix(mix('#C2414A','#A79A93',q),'#5A2A12',brown),i+3,sq)
def batata(c,t,brown,h=120,n=120,soft=0):
    r=R(8)
    for i in range(n):
        x=r.uniform(-10,W+10);y=BASE-8-r.random()*h;a=r.uniform(-.5,.5)+soft*.4*math.sin(t+i);L=r.uniform(70,130);near=1-(BASE-y)/h;col=mix('#F6E7B4','#B8651B',brown*clamp(near*1.7));dx,dy=L*math.cos(a)/2,L*math.sin(a)/2;p=P(col,255,17);c.drawLine(x-dx,y-dy,x+dx,y+dy,P('#7A5A20',90,21));c.drawLine(x-dx,y-dy,x+dx,y+dy,p)
def gotas(c,t,k,seed=4,n=46,y0=0,cor='#8CCBF0'):
    r=R(seed)
    for i in range(int(n*k)):
        q=(t*r.uniform(.35,.7)+r.random())%1;x=r.uniform(40,W-40);y=BASE-70+y0+q*66;c.drawCircle(x,y,7+5*q,P(cor,230));c.drawCircle(x-3,y-3,3,P('#FFFFFF',220))
def wet(c,t,D,S,bat=False):
    bg(c,t);flame(c,t);pan(c,t);q=ease((t-S[1])/3);h=130*q
    if bat:batata(c,t,0,250,230,.3)
    else:carne(c,t,q,0)
    gotas(c,t,q)
    if h>2:layer(c,t,h,'#A9C4CF',150);bubbles(c,t,h,1.2*q,3)
    steam(c,t,BASE-150,1.4*q);v=.3+.32*ease(t/5);thermo(c,1640,190,400,v,'212°F' if v>.61 else f'{int(70+142*(v-.3)/.32)}°F')
    say(c,'WATER RUNS OUT' if t<S[2] else 'STUCK AT 212',t-(S[1] if t<S[2] else S[2]))
def wetp(c,t,D,S):wet(c,t,D,[S[0],S[1],S[2]],True)
def dry(c,t,D,S,cab=False):
    bg(c,t);flame(c,t);pan(c,t);q=ease((t-S[1])/4);layer(c,t,16,'#E9B63A',amp=2)
    if cab:
        for j in range(3):
            x0=90+j*470
            for l in range(9):
                p=skia.Path();y=BASE-14-l*30;p.moveTo(x0+l*18,y);p.quadTo(x0+190,y-16+6*math.sin(l),x0+380-l*18,y);c.drawPath(p,P(mix('#CFE7A0','#8A3F10',q*clamp(1.15-l*.33)),255,26));c.drawPath(p,P('#5E8A3A',120,3))
    else:carne(c,t,.35,q,7,.95)
    r=R(2)
    for i in range(int(26*q)):x=r.uniform(60,W-60);k=(t*2+r.random())%1;c.drawCircle(x,BASE-20-k*70,4*(1-k)+1,P('#FFE9B0',255*(1-k)))
    v=.62+.26*q;thermo(c,1640,190,400,v,'212°F' if q<.05 else f'{int(212+100*q)}°F',255,q>.4);say(c,'NOW IT CAN BROWN',t-S[2 if len(S)>2 and S[2]<90 else 1]-.4)
def dryc(c,t,D,S):dry(c,t,D,S,True)
def soda(c,t,D,S):
    bg(c,t);q=ease((t-S[1])/2.2)
    for sd in (0,1):
        cx=W*(.27+.46*sd);cl=q if sd==0 else q*.22;c.save();c.translate(cx,H*.56);
        for i in range(10):
            a=i/10*math.tau+.2;rad=250-120*cl;p=skia.Path();p.moveTo(rad*math.cos(a),rad*.8*math.sin(a));p.cubicTo(rad*.7*math.cos(a+.7),rad*.6*math.sin(a+.7),rad*.5*math.cos(a+1.2),rad*.5*math.sin(a+1.2),rad*.25*math.cos(a+2),rad*.25*math.sin(a+2));c.drawPath(p,P('#7C2D12',255,34));c.drawPath(p,P('#E0635A' if sd else '#C98B84',255,24))
        r=R(3)
        for i in range(26):
            a=r.random()*math.tau;d=r.uniform(20,170);out=(cl if sd==0 else 0)*ease((t-S[1]-i*.05)/1.6);d+=out*330;c.drawCircle(d*math.cos(a),d*.8*math.sin(a)+out*140,17,P('#8CCBF0',255*(1-.75*out)));c.drawCircle(d*math.cos(a)-5,d*.8*math.sin(a)+out*140-5,5,P('#FFFFFF',230*(1-.75*out)))
        c.restore();text(c,'PLAIN' if sd==0 else '+ BAKING SODA',cx,190,ALFA,74,CREAM if sd==0 else YEL,255*eout(t/.4),'c')
    k=eout((t-S[2])/.4) if S[2]<90 else 0;text(c,'WATER OUT',W*.27,H-60,ALFA,62,'#8CCBF0',255*k,'c');text(c,'WATER STAYS IN',W*.73,H-60,ALFA,62,YEL,255*k,'c');c.drawRect(skia.Rect.MakeXYWH(W/2-3,120,6,H-200),P(CREAM,110))
def starch(c,t,D,S):
    bg(c,t);flame(c,t,.7);pan(c,t);q=ease((t-S[0]-.6)/3);k=ease((t-S[2])/2.4) if S[2]<90 else 0;layer(c,t,300,mix('#E3B25A','#D98A1E',k),200);r=R(6)
    for i in range(9):
        x=120+i*212;y=BASE-90-(i%3)*62+8*math.sin(t*1.6+i);c.save();c.translate(x,y);c.rotate(-30+i*37);c.drawArc(skia.Rect.MakeLTRB(-62,-62,62,62),20,250,False,P('#B98A32',255,46));c.drawArc(skia.Rect.MakeLTRB(-62,-62,62,62),20,250,False,P('#F7DD93',255,36));c.restore()
    for i in range(int(150*q)):
        a=r.uniform(0,W);y=BASE-r.uniform(10,290);c.drawCircle(a+10*math.sin(t*2+i),y,r.uniform(5,11)*(1+.5*k),P('#FFFFFF',215-70*k))
    bubbles(c,t,290,.6,2);say(c,'STARCH COMES OUT' if t<S[2] else 'BROTH TURNS TO SAUCE',(t-.6) if t<S[2] else t-S[2])
def glue(c,t,D,S):
    bg(c,t)
    for sd in(0,1):
        c.save();c.clipRect(skia.Rect.MakeXYWH(sd*W/2,0,W/2,H));r=R(4+sd);n=26
        for i in range(n):
            x=sd*W/2+r.uniform(30,W/2-30);y=r.uniform(330,900);a=r.uniform(-.7,.7);L=150;dx,dy=L*math.cos(a),L*math.sin(a);c.drawLine(x-dx,y-dy,x+dx,y+dy,P('#9A7428',255,36));c.drawLine(x-dx,y-dy,x+dx,y+dy,P('#F4E2A6',255,28))
        m=46 if sd==0 else int(260*ease((t-S[1])/2));
        for i in range(m):c.drawCircle(sd*W/2+r.uniform(10,W/2-10),r.uniform(290,940),r.uniform(8,15 if sd==0 else 34),P('#FFFFFF',235 if sd==0 else 170))
        c.restore()
    c.drawRect(skia.Rect.MakeXYWH(W/2-4,100,8,H-160),P(CREAM,150));text(c,'A LITTLE: HOLDS',W/4,190,ALFA,66,YEL,255*eout(t/.4),'c');text(c,'TOO MUCH: GUMMY',W*.75,190,ALFA,66,CREAM,255*eout((t-S[1])/.4),'c')
def chill(c,t,D,S):
    bg(c,t);q=ease((t-S[1])/2.5) if S[1]<90 else 0;r=R(9);c.drawRect(skia.Rect.MakeWH(W,H),P('#2C6FA8',70*q))
    for i in range(24):
        a=i%8;b=i//8;x=170+a*226;y=330+b*230;gap=1;jx=(1-q)*16*math.sin(t*2.4+i);rr(c,x-92+jx,y-86,184,172,38,P('#F6E7B4' if q<.5 else '#EFE3BE'));rr(c,x-92+jx,y-86,184,172,38,P('#B9974A',255,7))
        for j in range(5):
            u=r.random()*math.tau;rad=58*(1-.25*q);wob=(1-q)*26*math.sin(t*3+j+i);c.drawCircle(x+jx+rad*math.cos(u)+wob,y+rad*math.sin(u),15,P('#6DB9E8',235))
        if q>.3:
            for j in range(3):c.drawLine(x-70,y-40+j*40,x+70,y-40+j*40,P('#FFFFFF',150*q,5))
    cap(c,'HOT: LOOSE AND WET' if q<.4 else 'COLD: SET. WATER LOCKED IN.',t if q<.4 else t-S[1],160,82,CREAM if q<.4 else YEL)
def rough(c,t,D,S):
    bg(c,t);q=ease((t-S[1])/2.4) if S[1]<90 else 0;k=ease((t-S[2])/2.2) if S[2]<90 else 0
    for sd in(0,1):
        cx=W*(.28+.44*sd);cy=600;n=220;p=skia.Path();r=R(3)
        for i in range(n+1):
            a=i/n*math.tau;j=r.uniform(-1,1);rad=240+ (0 if sd==0 else 38*q*j)+8*math.sin(a*4);x,y=cx+rad*math.cos(a)*1.25,cy+rad*math.sin(a)
            p.moveTo(x,y) if i==0 else p.lineTo(x,y)
        p.close();c.drawPath(p,P('#F6E7B4'));c.drawPath(p,P(mix('#E9D48F','#A9560F',k*(1 if sd else .45)),255,20 if sd==0 else 34));text(c,'SMOOTH' if sd==0 else 'FUZZY',cx,250,ALFA,78,CREAM if sd==0 else YEL,255*eout(t/.4),'c')
    if k>0:text(c,'MORE EDGES = MORE CRUNCH',W/2,H-60,ALFA,72,YEL,255*eout((t-S[2])/.4),'c')
def sulfur(c,t,D,S):
    bg(c,t);cl=1 if t<S[1] else (5 if t<S[2] else (5+2*ease((t-S[2])/2) if t<S[3] else 7+13*ease((t-S[3])/3)));cl=cl if t>=S[1] else 1+3*clamp(t/S[1]);lv=.12 if cl<=5 else (.12+.12*(cl-5)/2 if cl<=7 else .24+.62*(cl-7)/13)
    x,y,r0=480,560,260;c.drawCircle(x,y,r0+30,P(INK));c.drawCircle(x,y,r0,P('#FFF6DF'));c.drawArc(skia.Rect.MakeLTRB(x-r0+26,y-r0+26,x+r0-26,y+r0-26),-90,cl/20*330,True,P(YEL if cl<=5 else RED))
    text(c,str(int(round(cl))),x,y+66,ALFA,190,INK,255,'c',False);text(c,'MINUTES',x,y+130,ALFA,44,INK,255,'c',False)
    bx=1080;rr(c,bx,220,260,680,40,P('#FFF6DF',40));h=640*lv;rr(c,bx+20,220+20+640-h,220,h,24,P('#9FB23A' if cl<=5 else '#B8902A'));r=R(5)
    for i in range(int(60*lv*1.4)):
        q=(t*r.uniform(.2,.45)+r.random())%1;xx=bx+r.uniform(30,230)+26*math.sin(q*6+i);yy=880-h-q*430;c.drawCircle(xx,yy,14+26*q,P('#C9D66B',90*math.sin(q*math.pi),0,9))
    text(c,'STINK',bx+130,980,ALFA,60,CREAM,255,'c');
    if cl>5.6:text(c,'DOUBLED' if cl<8 else 'STILL CLIMBING',1400,430,ALFA,54,YEL,255*eout((t-S[2]-1.2)/.4),'l')
def color(c,t,D,S):
    bg(c,t);n=7
    cols=['#E0315F','#C9307C','#A2358E','#7A4198','#5A55A0','#4B7296','#4E8A86']
    for i in range(n):
        k=back((t-.12*i)/.4);x=170+i*264
        if k<=0:continue
        c.save();c.translate(x,600);c.scale(k,k);p=skia.Path();p.moveTo(-92,-190);p.lineTo(-74,190);p.lineTo(74,190);p.lineTo(92,-190);p.close();c.save();c.clipPath(p,True);yy=-90+8*math.sin(t*2+i);c.drawRect(skia.Rect.MakeLTRB(-100,yy,100,200),P(cols[i]));c.drawRect(skia.Rect.MakeLTRB(-100,yy,100,yy+12),P('#FFFFFF',90));c.restore();c.drawPath(p,P('#E8F3F8',230,9));c.restore()
    text(c,'SOUR',190,330,ALFA,72,'#FF6E95',255*eout((t-S[1])/.4),'c');text(c,'PLAIN WATER',1640,330,ALFA,60,'#8FC1E6',255*eout((t-S[2])/.4) if S[2]<90 else 0,'c');text(c,'vinegar, lemon, apple',330,890,DB,46,CREAM,255*eout((t-S[1]-.3)/.4),'c')
FN=dict(wet=wet,wetp=wetp,dry=dry,dryc=dryc,soda=soda,starch=starch,glue=glue,chill=chill,rough=rough,sulfur=sulfur,color=color)
if __name__=='__main__':
    import subprocess;su=skia.Surface(W,H);c=su.getCanvas();fs=[]
    for k,f in FN.items():
        for q in(4.5,9.5):c.clear(0);f(c,q,13,[0,2.5,5.5,8.5,99,99]);p=f'/tmp/d_{k}{q}.jpg';su.makeImageSnapshot().save(p,skia.kJPEG,85);fs.append(p)
    subprocess.run(['montage',*fs,'-tile','4x','-geometry','480x270+3+3','/tmp/diag.jpg'])

```

## dia.py
```python
"""Cortes da panela em animação: o porquê."""
from core import *
R=random.Random
BASE=760  # topo do metal
_BG=[]
def bg(c,t):
    if not _BG:
        sf=skia.Surface(W,H);q=sf.getCanvas();q.drawRect(skia.Rect.MakeWH(W,H),lin(0,0,0,H,[C('#2B1F18'),C('#17100C')]));q.drawCircle(W/2,BASE-60,900,skia.Paint(Shader=skia.GradientShader.MakeRadial((W/2,BASE-60),900,[C('#7A4A16',90),C('#7A4A16',0)])));_BG.append(sf.makeImageSnapshot().makeRasterImage())
    c.drawImage(_BG[0],0,0)
def flame(c,t,k=1.):
    for i in range(15):
        x=180+i*112;h=(62+18*math.sin(t*7+i*1.7)+9*math.sin(t*13+i))*k;p=skia.Path();p.moveTo(x-24,1080);p.cubicTo(x-30,1080-h*.6,x-6,1080-h*.7,x+3*math.sin(t*9+i),1080-h*1.5);p.cubicTo(x+8,1080-h*.7,x+30,1080-h*.6,x+24,1080);p.close()
        c.drawPath(p,lin(0,1080-h*1.5,0,1080,[C('#6FB7FF',40),C('#3E8BFF',230)]))
def pan(c,t,cracks=False,heat=1.):
    c.drawRect(skia.Rect.MakeXYWH(0,BASE,W,170),lin(0,BASE,0,BASE+170,[C('#6B6664'),C('#3A3634'),C('#231F1E')],[0,.25,1]))
    if heat: c.drawRect(skia.Rect.MakeXYWH(0,BASE+60,W,110),lin(0,BASE+60,0,BASE+170,[C('#FF6A1A',0),C('#FF6A1A',95*heat)]))
    r=R(3);pth=skia.Path();pth.moveTo(0,BASE);x=0
    while x<W:
        x+=r.randint(26,60);d=r.choice([0,0,4,r.randint(14,34)]) if cracks else r.choice([0,3]);pth.lineTo(x,BASE);
        if d: pth.lineTo(x+7,BASE+d);pth.lineTo(x+16,BASE);x+=16
    c.drawPath(pth,P('#A9A29E',255,4));return pth
def crackfill(c,col,a=255):
    r=R(3);x=0
    while x<W:
        x+=r.randint(26,60);d=r.choice([0,0,4,r.randint(14,34)])
        if d:
            p=skia.Path();p.moveTo(x,BASE);p.lineTo(x+7,BASE+d);p.lineTo(x+16,BASE);p.close();c.drawPath(p,P(col,a));x+=16
def layer(c,t,h,col='#F6B92B',a=235,amp=5):
    p=skia.Path();p.moveTo(0,BASE)
    for i in range(0,W+41,40): p.lineTo(i,BASE-h-amp*math.sin(i*.011+t*2)-amp*.6*math.sin(i*.023-t*3))
    p.lineTo(W,BASE);p.close();c.drawPath(p,lin(0,BASE-h,0,BASE,[C('#FFE07A',a),C(col,a)]))
def bubbles(c,t,h,k,seed=1,n=70):
    r=R(seed)
    for i in range(int(n*k)):
        x=r.uniform(30,W-30);sp=r.uniform(.5,1.1);ph=r.random();q=(t*sp+ph)%1;y=BASE-6-q*(h+6);s=r.uniform(5,17)*(.5+.6*q)
        c.drawCircle(x+6*math.sin(t*4+i),y,s,P('#FFF9E3',90));c.drawCircle(x+6*math.sin(t*4+i),y,s,P('#FFFFFF',210,3))
def foam(c,t,h,fh,a=255,seed=5):
    if fh<=2:return
    r=R(seed)
    for i in range(330):
        x=r.uniform(-20,W+20);y=BASE-h-r.random()**1.3*fh;s=r.uniform(12,34)*(.92+.08*math.sin(t*5+i));s=min(s,fh*.7+6)
        c.drawCircle(x,y,s,P('#FFF4D2',a*.92));c.drawCircle(x,y,s,P('#E9CF95',a*.8,2.4));c.drawCircle(x-s*.3,y-s*.35,s*.2,P('#FFFFFF',a*.9))
def steam(c,t,y0,k):
    r=R(9)
    for i in range(int(26*k)):
        x=r.uniform(60,W-60);q=(t*r.uniform(.22,.4)+r.random())%1;y=y0-q*430;c.drawCircle(x+34*math.sin(q*6+i),y,24+58*q,P('#FFFFFF',64*math.sin(q*math.pi),0,20))
def thermo(c,x,y,h,v,lab,a=255,hot=False):
    rr(c,x-34,y,68,h,34,P('#FFF6DF',a));lv=(h-24)*v;rr(c,x-20,y+h-12-lv,40,lv,20,P(RED if hot else '#E8862A',a));c.drawCircle(x,y+h+34,58,P('#FFF6DF',a));c.drawCircle(x,y+h+34,43,P(RED if hot else '#E8862A',a))
    text(c,lab,x-66,y+h-12-lv+20,ALFA,66,CREAM,a,'r')
def cap(c,s,t,y=170,z=82,col=CREAM): 
    k=eout(t/.35);text(c,s,W/2,y+26*(1-k),ALFA,z,col,255*k,'c')
def pat(c,cx,cy,w,h,sag=0,a=255):
    d=w*.22;top=skia.Path();top.moveTo(cx-w/2,cy);top.lineTo(cx-w/2+d,cy-d*.7);top.lineTo(cx+w/2+d,cy-d*.7);top.lineTo(cx+w/2,cy);top.close()
    side=skia.Path();side.moveTo(cx+w/2,cy);side.lineTo(cx+w/2+d,cy-d*.7);side.lineTo(cx+w/2+d,cy+h-d*.7);side.lineTo(cx+w/2,cy+h);side.close()
    for p,col in((top,'#FFF0A8'),(side,'#E5B53A')): c.drawPath(p,P(col,a));c.drawPath(p,P(col,a,10))
    rr(c,cx-w/2,cy,w,h,10,lin(0,cy,0,cy+h,[C('#FFE78A',a),C('#F7CB4D',a)]))
# ---- cenas: f(c,lt,dur,s) ; s = tempos das frases
def comp(c,t,D,S):
    bg(c,t);k=eout(t/.5);cx,cy,w,h=960,370,760,380;pat(c,cx,cy+40*(1-k),w,h,0,255*k)
    u=t-S[2] ;q=eout(u/.7)
    if q>0:
        ww=w/6;x0=cx+w/2-ww;c.save();c.translate(0,0);rr(c,x0,cy,ww*q,h,6,P('#69B7E8',235));c.restore();text(c,'WATER',x0+ww/2,cy+h+92,ALFA,60,'#9BD4F5',255*q,'c');text(c,'about 1/6',x0+ww/2,cy+h+146,DB,44,CREAM,255*q,'c')
    b=eout((t-.5)/.5);text(c,'FAT',cx-120,cy+h+92,ALFA,60,YEL,255*b,'c')
    v=t-S[3] if len(S)>3 else -1
    if v>0:
        r=R(4)
        for i in range(60):
            m=eout((v-i*.012)/.3)
            if m>0:c.drawCircle(r.uniform(cx-w/2+24,cx+w/2-150),r.uniform(cy+26,cy+h-26),8*m,P('#FFFFFF',240))
        text(c,'MILK SOLIDS',cx-w/2-60,cy+h/2,ALFA,54,'#FFFFFF',255*eout(v/.4),'r');text(c,'tiny bits',cx-w/2-60,cy+h/2+56,DB,42,CREAM,255*eout(v/.4),'r')
    cap(c,"What's really in the pat?",t,170)
def hold(c,t,D,S):
    bg(c,t);flame(c,t);pan(c,t);layer(c,t,150);bubbles(c,t,150,1);foam(c,t,150,44*ease(t/3));steam(c,t,BASE-190,.8)
    v=.3+.32*ease(t/max(1.6,S[1]+1.6));shake=2*math.sin(t*22) if v>.6 else 0;thermo(c,1640+shake,190,430,v,'212°F' if v>.61 else f'{int(70+142*(v-.3)/.32)}°F')
    if len(S)>2:
        k=eout((t-S[2])/.4)
        if k>0:rr(c,180,250,(fw('WATER HOLDS IT BACK',ALFA,64)+80)*k,110,20,P(YEL,255));text(c,'WATER HOLDS IT BACK',220,328,ALFA,64,INK,255*k,'l',False)
def hiss(c,t,D,S):
    bg(c,t);flame(c,t);pan(c,t);layer(c,t,150);bubbles(c,t,150,1.5,2);foam(c,t,150,120*ease(t/1.5));steam(c,t,BASE-250,1.3)
    for i,(s,x) in enumerate((('HISS',400),('FOAM',960),('WATER',1520))):
        k=back((t-S[min(i,len(S)-1)])/.35)
        if k>0:c.save();c.translate(x,240);c.scale(k,k);text(c,s,0,30,ALFA,118,YEL if i==2 else CREAM,255,'c');c.restore()
def fall(c,t,D,S):
    q=ease((t-.3)/2.6);bg(c,t);flame(c,t);pan(c,t);layer(c,t,150-30*q);bubbles(c,t,130,1.3*(1-q)+.05,2);foam(c,t,130,120*(1-q),255*(1-q*.6));steam(c,t,BASE-220,1.2*(1-q))
    r=ease((t-S[1]+.2)/2.5) if len(S)>1 else 0;v=.62+.24*r;thermo(c,1640,190,430,v,'212°F' if r<.03 else 'RISING',255,r>.25)
    k=eout((t-S[2])/.4) if len(S)>2 else 0
    if k>0:rr(c,180,250,(fw('QUIET = IT GOT HOTTER',ALFA,60)+80)*k,110,20,P(YEL));text(c,'QUIET = IT GOT HOTTER',220,328,ALFA,60,INK,255*k,'l',False)
def protein(c,x,y,q,t,grab,seed,L=210):
    """novelo que desenrola; grab 0..1 estica até o metal."""
    r=R(seed);n=26;pts=[]
    for i in range(n):
        u=i/(n-1);a=u*11+seed;rad=34*(1-.2*u);bx,by=x+rad*math.cos(a),y+rad*math.sin(a)
        ox=x-L/2+u*L;oy=y+20*math.sin(u*9+t*2.4+seed);
        if i%6==0:oy=oy+(BASE-4-oy)*grab
        pts.append((bx+(ox-bx)*q,by+(oy-by)*q))
    p=skia.Path();p.moveTo(*pts[0])
    for i in range(1,n-1):p.quadTo(*pts[i],(pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2)
    c.drawPath(p,P('#7C2D12',255,17));c.drawPath(p,P('#FF8A5B',255,11))
    if grab>.6:
        for i in range(0,n,6):c.drawCircle(pts[i][0],BASE-3,12,P(RED,255*grab))
def eggwhite(c,t,h,a=150):
    p=skia.Path();p.moveTo(0,BASE)
    for i in range(0,W+41,40):p.lineTo(i,BASE-h-7*math.sin(i*.006+t))
    p.lineTo(W,BASE);p.close();c.drawPath(p,P('#FFFFFF',a))
def grab(c,t,D,S):
    bg(c,t);flame(c,t,.6);pan(c,t,True,.5);eggwhite(c,t,330,70+60*ease((t-S[1])/3));q=ease((t-S[2])/1.6);g=ease((t-S[3])/.9) if len(S)>3 else 0
    for i in range(7):protein(c,170+i*262,BASE-150+(i%2)*-70,q,t,g,i+2)
    cap(c,'EGG WHITE IS FULL OF PROTEIN' if t<S[2] else ('IT UNWINDS' if g<.05 else 'IT GRABS THE METAL'),(t if t<S[2] else (t-S[2] if g<.05 else t-S[3])),190,86,CREAM if g<.05 else YEL)
def fatlayer(c,t,D,S):
    bg(c,t);flame(c,t);pan(c,t,True);q=ease((t)/1.2);k=ease((t-S[2])/1.1) if len(S)>2 else 0;eggwhite(c,t,390,120);crackfill(c,'#F9B51E',255*k);layer(c,t,84*k+.01,'#F6A91B',250*min(1,k*3),4)
    for i in range(7):protein(c,170+i*262,BASE-200+(i%2)*-66+6*math.sin(t*3+i),q,t,0,i+2)
    if k>.2:text(c,'HOT FAT',190,BASE-22,ALFA,50,INK,255*k,'l',False)
    cap(c,'SAME PROTEIN. SAME GRAB.' if k<.05 else ('A LAYER IN THE WAY' if len(S)<4 or t<S[3] else 'IT SETS ON BUTTER, NOT METAL'),t if k<.05 else (t-S[2] if len(S)<4 or t<S[3] else t-S[3]),190,86,CREAM if k<.05 else YEL)
def lid(c,t,D,S):
    bg(c,t);flame(c,t,.7);pan(c,t);layer(c,t,26,amp=2);k=eout((t-S[1])/.7) if len(S)>1 else 1
    e=skia.Path();e.moveTo(470,BASE-24);e.cubicTo(520,BASE-120,700,BASE-110,790,BASE-140);e.cubicTo(860,BASE-300,1060,BASE-300,1130,BASE-140);e.cubicTo(1230,BASE-110,1400,BASE-120,1450,BASE-24);e.close();cook=ease((t-S[2])/4) if len(S)>2 else 0;c.drawPath(e,P('#FFFFFF',120+130*cook));c.drawPath(e,P('#E8D9B8',255,5))
    c.drawOval(skia.Rect.MakeXYWH(820,BASE-262,280,160),lin(0,BASE-262,0,BASE-100,[C('#FFC53A'),C('#F08A16')]))
    dy=-430*(1-k);a=skia.Path();a.moveTo(250,BASE-30+dy);a.cubicTo(300,BASE-520+dy,1620,BASE-520+dy,1670,BASE-30+dy);c.drawPath(a,P('#CFE6F2',60));c.drawPath(a,P('#E8F3F8',235,16));c.drawCircle(960,BASE-428+dy,34,P(INK));c.drawCircle(960,BASE-428+dy,34,P('#E8F3F8',255,8))
    if k>.9:
        r=R(8)
        for i in range(34):
            q=(t*r.uniform(.25,.45)+r.random())%1;x=r.uniform(380,1540);c.drawCircle(x+26*math.sin(q*7+i),BASE-60-q*300*math.sin(math.pi*clamp((x-240)/1440)),14+24*q,P('#FFFFFF',80*math.sin(q*math.pi),0,10))
    if len(S)>2:
        u=eout((t-S[2])/.4)
        if u>0:text(c,'WHITE starts to set: 140°F',110,190,DX,54,CREAM,255*u);text(c,'YOLK needs more',110,262,DX,54,YEL,255*eout((t-S[2]-1.6)/.4))
def toast(c,t,D,S):
    bg(c,t);flame(c,t);pan(c,t);layer(c,t,190,'#EFA91C');q=ease((t-S[1]+.4)/3) if len(S)>1 else 0;r=R(6)
    for i in range(170):
        x=r.uniform(20,W-20);y=BASE-r.uniform(4,34)-60*(1-ease(t/1.6))*r.random();z=r.uniform(8,18);a=(255,246,214);b=(122,62,18);m=[int(a[j]+(b[j]-a[j])*clamp(q*1.2-r.random()*.2)) for j in range(3)];c.drawCircle(x,y,z,skia.Paint(AntiAlias=True,Color=skia.Color(*m)))
    cap(c,'BITS OF MILK' if t<S[1] else 'TOASTING',t if t<S[1] else t-S[1],190,96,CREAM if t<S[1] else YEL)
def oil(c,t,D,S):
    bg(c,t);flame(c,t);pan(c,t);r=R(12);q=ease((t-1.2)/3.2);w2=W/2;c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,w2-6,H));layer(c,t,70,'#EFA91C',amp=3);c.restore();c.save();c.clipRect(skia.Rect.MakeXYWH(w2+6,0,w2,H));layer(c,t,210,'#E9C95A',amp=5);c.restore()
    for sd in (0,1):
        for i in range(46):
            x=sd*w2+r.uniform(40,w2-40);y=BASE-(r.uniform(10,58) if sd==0 else r.uniform(12,195))+5*math.sin(t*3+i);a=(255,246,214);b=(38,20,10);m=[int(a[j]+(b[j]-a[j])*clamp(q*1.15-r.random()*.12)) for j in range(3)];c.drawCircle(x,y,r.uniform(9,15),skia.Paint(AntiAlias=True,Color=skia.Color(*m)))
    c.drawRect(skia.Rect.MakeXYWH(w2-5,270,10,BASE-270),P(CREAM,200));k=eout(t/.4);text(c,'BUTTER ALONE',w2/2,330,ALFA,64,CREAM,255*k,'c');text(c,'BUTTER + OIL',w2*1.5,330,ALFA,64,CREAM,255*k,'c');steam(c,t,BASE-220,1.1*q)
    v=len(S)>1 and t>=S[1];cap(c,'OIL ONLY SPREADS IT OUT' if v else ('SAME HEAT. SAME BURN.' if q>.35 else 'BITS OF MILK, SAME PAN'),(t-S[1]) if v else (t if q<=.35 else 1),190,84,YEL if q>.35 else CREAM)
FN=dict(s2b=lambda c,t,D,S:comp(c,t,D,list(S)+[S[2]+2.7]),s2c=hold,s2d=hiss,s3d=lambda c,t,D,S:fall(c,t,D,[S[0],S[1],S[3]]),s1f=grab,s3g=fatlayer,s4c=toast,s5e=oil)
if __name__=='__main__':
    B=json.load(open('linhas.json'));os.makedirs('st',exist_ok=True);su=skia.Surface(W,H);c=su.getCanvas();fs=[]
    for k,f in FN.items():
        tm=json.load(open(f'base/{k}.json'));S=[x[0] for x in tm];D=tm[-1][1]+.4
        for q in (.45,.95):f(c,D*q,D,S);su.makeImageSnapshot().save(f'st/{k}_{q}.jpg',skia.kJPEG,85);fs.append(f'st/{k}_{q}.jpg')
    subprocess.run(['montage',*fs,'-tile','4x','-geometry','480x270+3+3','st/dia.jpg'])

```

## conf.py
```python
CONF={
'beef':dict(item='SUPPER',total='7',fora={'i1','k1','k2','l1','o5','p1','q1','r1','s1'},tail={'a1':.5,'a6':.7,'e4':.7,'s2':.8,'s3':.9},
 curto={'1':'THE FIVE CENT BURGER','2':'SLOPPY SKILLET','3':'TACO NIGHT','4':'CHEESEBURGER MACARONI','5':'SALISBURY STEAK','6':'CREAMED BEEF ON TOAST','7':'HAMBURGER SOUP'},
 cap={'1':'b10','2':'b12','3':'b13','4':'b15','5':'b19','6':'b17','7':'b21'},
 tabt='HOW TO BROWN BEEF',tabimg='b02',tab=[('1','Hot, dry pan',1),('2','One flat slab. 4 minutes. Hands off.',2),('3','Cut in 4, flip, 2 minutes, then break it up',3),('4','One pound at a time',4),('5','Crumbles: 1/4 tsp baking soda in 1 tbsp water',5),('6','160 degrees F, on a thermometer',6),('7','Scrape up the brown bits',7)],
 prox=('c02','Stop boiling cabbage')),
'potato':dict(item='PLATE',total='9',fora={'j1','p1','r1','s1','u1'},tail={'a5':.7,'d8':.9,'f1':.6,'u2':.8,'u3':.9},
 curto={'1':'BREAKFAST IN ONE PAN','2':'HOME FRIES','3':'ROAST POTATOES','4':'POTATO CAKES','5':'POTATOES AND ONIONS','6':'SCALLOPED POTATOES','7':'POTATO SOUP','8':'WAFFLE IRON HASH BROWN','9':'BAKED POTATO'},
 cap={'1':'t29','2':'t13','3':'t15','4':'t17','5':'t21','6':'t22','7':'t23','8':'t24','9':'t19'},
 tabt='HASH BROWNS THAT CRACK',tabimg='t02',tab=[('1','Rinse, then squeeze it twice',1),('2','Half an inch thick, medium heat',2),('3',"7 minutes. Don't touch it.",3),('4','Better: boil whole the night before, grate cold',4),('5','Salt last',5),('6','Never a lid, if you want it crisp',6),('7','No foil on a baked potato',7)],
 prox=('b03','Why your ground beef turns gray')),
'cabbage':dict(item='SUPPER',total='8',fora={'g1','j1','l5','m1','n1','o1','q1'},tail={'a6':.7,'b5':.6,'q2':.8,'q3':.9},
 curto={'1':'CABBAGE STEAK','2':'CABBAGE AND NOODLES','3':'BACON CABBAGE','4':'SCALLOPED CABBAGE','5':'SLAW THAT NEVER WEEPS','6':'LAZY CABBAGE ROLLS','7':'CABBAGE POTATO CAKES','8':'CABBAGE SOUP'},
 cap={'1':'c02','2':'c10','3':'c09','4':'c11','5':'c13','6':'c17','7':'c12','8':'c19'},
 tabt='CABBAGE: FAST, OR BROWN',tabimg='c02',tab=[('BOILING','4 minutes, and get out',2),('WEDGES','Core in, cut side down, 5 minutes, then butter and a lid',4),('SLAW','Salt it, wait 1 hour, rinse and squeeze',6),('RED','Add something sour',8),('SOUP','Cabbage goes in last',9)],
 prox=('i00','Put cold butter in a hot pan, and listen')),
}

```

## filme.py
```python
"""motor v3: foto com profundidade (2.5D), filmagem real, vapor real, cor única, gráficos em skia. uso: filme.py <video> st id@q ... | seg w nw"""
import sys,cv2;cv2.setNumThreads(1)
from core import *
from parse import parse
import soundfile as sf
V=sys.argv[1];VC=__import__('conf').CONF[V]
q30=lambda x:round(x*30)/30
TAIL={'V':.55,'S':.55,'D':.6,'Q':3.1,'A':.8,'T':3.6}
def timeline():
    segs=[];t=0.;sec=None
    for o in parse(V):
        p=f"v/{V}/{o['id']}.json"
        if os.path.exists(p):tm=json.load(open(p))['tm']
        else:
            tm=[];x=0
            for z in o['sents']:w=len(z.split())/3.;tm.append([x,x+w,z]);x+=w+.5
        k=o['k'];lead=.7 if k=='S' else (.08 if not segs else 0.)
        if k=='S':sec=(o['arg'],o['sents'][0].split('.',1)[1].strip(' .'))
        elif o['id'] in VC['fora']:sec=None
        S=[[lead+a,lead+b,s] for a,b,s in tm];d=q30(lead+tm[-1][1]+VC['tail'].get(o['id'],TAIL[k])+(.13 if V=='cabbage' and k in 'VSD' else 0))
        ch=[];
        for i,c in enumerate(o['ch']):
            a,b=c['n'];st=0. if i==0 else S[a][0]-.06;en=S[b][0]-.06 if b<len(S) else d
            ch.append(dict(a=st,b=en,shots=[x for x in c['shots'] if x],over=c['over'],fala=S[a][0]))
        segs.append(dict(id=o['id'],k=k,arg=o['arg'],start=t,dur=d,sents=S,ch=ch,sec=sec,lead=lead));t=round(t+d,4)
    segs.append(dict(id='end',k='E',arg=None,start=t,dur=14.,sents=[],ch=[],sec=None,lead=0));return segs,t+14
SEGS,TOTAL=timeline()
VAR=[0,2,3,4,5]
def planos(s):
    """lista [(ini,fim,chave)] ; corta plano longo em dois enquadramentos."""
    P_=[];mx=3.9
    for c in s['ch']:
        sh=c['shots']
        if not sh:continue
        n=len(sh);L=c['b']-c['a']
        for i,k in enumerate(sh):
            a=c['a']+L*i/n;b=c['a']+L*(i+1)/n
            if k=='=' and P_:P_[-1][1]=b;continue
            m=max(1,int(math.ceil((b-a)/mx-.12))) if s['k'] not in 'QA' else 1
            base=k.split('#')[0].split('@')[0];v=int((k.split('#')+['0'])[1]) if '#' in k else 0
            for j in range(m):
                aa=a+(b-a)*j/m;bb=a+(b-a)*(j+1)/m
                if k[0]=='p' and '@' in k:P_.append([aa,bb,k if j==0 else f"{base}@{float(k.split('@')[1])+ (bb-aa)*j+1.2:.2f}"])
                else:P_.append([aa,bb,f"{base}#{(v+ j*2 + (1 if v and j else 0))%6}"])
    return P_
POOL={'z14':'ab','z17':'ab','t25':'a','c24':'a','c23':'a','b07':'a','z20':'a','c06':'a','b02':'abcd','b05':'abc','b25':'ab','b04':'a','b14':'b','b10':'ab','b13':'ab','b26':'a','b12':'a','b17':'a','b19':'a','b21':'a','b22':'a','b16':'a','b20':'a','t01':'ab','t02':'abc','t26':'abc','t06':'a','t11':'a','t10':'a','t09':'a','t20':'a','t19':'b','t15':'a','t21':'a','t22':'a','t23':'a','t24':'a','t29':'a','z04':'a','c01':'abc','c02':'abc','c09':'ab','c21':'a','c16':'a','c04':'a','c03':'a','c11':'a','c20':'a','c17':'a','c12':'a','z05':'a','c10':'a','c19':'a','c13':'a','c25':'b','z11':'a','c30':'a'}
def reveza():
    """cada uso de uma foto troca para a próxima variação do mesmo assunto."""
    n={}
    for s in SEGS:
        if s['k'] in 'DSTE':continue
        P_=planos(s)
        for p in P_:
            if p[2][0]=='p' and '@' in p[2]:continue
            b,v=p[2].split('#')
            if b not in POOL:continue
            L=[b]+[b+x for x in POOL[b] if os.path.exists(f'big/{b+x}.jpg')];c=n.get(b,0);n[b]=c+1;j=L[c%len(L)];r=c//len(L);p[2]=f"{j}#{(0 if r==0 else [1,2,4,3,5][(r-1)%5])}"
        s['_p']=P_
# ---------- cor
def lut(warm=1.):
    x=np.arange(256)/255.;c=np.clip(x+.055*np.sin((x-.5)*2*np.pi)*1.0,0,1)
    r=np.clip(c**.965*1.012,0,1);g=c;b=np.clip(c**(1+.045*warm)*.985,0,1);return np.dstack([b,g,r]).astype(np.float32)
LF=(np.clip(lut(),0,1)*255).round().astype(np.uint8);LUTF=LF.reshape(256,1,3)
SAT=np.array([[1.10,-.07,-.03],[-.02,1.07,-.05],[-.02,-.08,1.10]],np.float32)
def grade(f):return cv2.LUT(cv2.transform(f,SAT),LUTF)
# ---------- foto 2.5D
_X,_Y=np.meshgrid(np.linspace(-1,1,480,dtype=np.float32),np.linspace(-1,1,270,dtype=np.float32))
_F={}
def foto(n):
    if n not in _F:
        if len(_F)>8:_F.pop(next(iter(_F)))
        im=cv2.imread(f'big/{n}.jpg');d=cv2.imread(f'dep/{n}.png',0).astype(np.float32)/255.;_F[n]=(im,d)
    return _F[n]
CROP={0:(1.0,0,0),1:(1.22,.1,.05),2:(1.42,-.18,.06),3:(1.5,.2,-.05),4:(1.3,.0,.14),5:(1.65,.0,.0)}
def cena(n,v,u,d,seed):
    im,D=foto(n);r=random.Random(seed);q=clamp(u/max(d,.1));q=q*.82+.18*ease(q)
    if n in('n107','n108'):v=0
    z,ox,oy=CROP[v];roz=n in ROZ or n in('n107','n108')
    if roz:z=1+(z-1)*.55;oy-=.05*(v>0)
    m=r.choice(['in','in','lat','out','arc']);amp=(.020 if roz else .036)*(1.15 if d>3 else 1)
    zz=z*(1.02+{'in':.075*q,'out':.075*(1-q),'lat':.035,'arc':.03+.03*q}[m]);dz={'in':.055*q,'out':.055*(1-q),'lat':.0,'arc':.03*q}[m]*(.6 if roz else 1)
    sx=r.choice([-1,1]);tx=sx*amp*(q-.5)*({'lat':2.1,'arc':1.5}.get(m,.7));ty=amp*.5*(q-.5)*r.choice([-1,1])*({'arc':1.4}.get(m,.5))
    dd=D-.5;k=1/zz
    mx=(_X*(k*(1-dz*D))+ox*(1-k)*1.6 - tx*dd*2 );my=(_Y*(k*(1-dz*D))+oy*(1-k)*1.6 - ty*dd*2)
    mx=np.clip((mx+1)*.5*2303,0,2303);my=np.clip((my+1)*.5*1295,0,1295)
    return cv2.remap(im,cv2.resize(mx,(W,H)),cv2.resize(my,(W,H)),cv2.INTER_LINEAR)
# ---------- vapor real
_ST=None
def vapor(f,t,g):
    global _ST
    if _ST is None:_ST=np.load('vapor.npy',mmap_mode='r')
    i=int(t*25)%len(_ST);s=cv2.resize(_ST[i],(W,H),interpolation=cv2.INTER_LINEAR);s=cv2.convertScaleAbs(s,alpha=g);return cv2.add(f,cv2.merge([s,s,s]))
# ---------- clipe
_C={}
def clipe(k,u):
    b,t0=k.split('@');t0=float(t0)
    if k not in _C:
        for z in list(_C):_C.pop(z)[0].release()
        fn=f'../clip/{b}.mp4'
        if not os.path.exists(fn):fn=f'../hp002/clips/{b}.mp4'
        cp=cv2.VideoCapture(fn);fps=cp.get(5);N=int(cp.get(7));t0=min(t0,max(0,N/fps-3.2));cp.set(cv2.CAP_PROP_POS_MSEC,t0*1000);_C[k]=[cp,fps,-1,None]
    c=_C[k];al=int(u*c[1])
    while c[2]<al:
        ok,f=c[0].read()
        if not ok:break
        c[2]+=1;c[3]=f
    f=c[3];h,w=f.shape[:2]
    if (w,h)!=(W,H):
        s=max(W/w,H/h);f=cv2.resize(f,(math.ceil(w*s),math.ceil(h*s)),interpolation=cv2.INTER_CUBIC);y,x=(f.shape[0]-H)//2,(f.shape[1]-W)//2;f=f[y:y+H,x:x+W]
    z=1.02+.045*clamp(u/4);A=cv2.getRotationMatrix2D((W/2,H/2),0,z);return grade(cv2.warpAffine(f,A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE))
ROZ={'r01','r11','r02','r12','r03','r13','r04','r14','r05','r15','r06','r07','r17','r08','r18','r09','r10','k01','k02','k03','i01','i03','i04','i05','i14','i23','i27','i28','i35','i36','i58','i59','i60','i63','n16','n17','n18','n19','n20','n21','n22','n23','n24','n25','n26','n27'}
FRIO=ROZ|{'c29a','c29b','c14a','c04a','c22a','t26a','t26b','t26c','t27a','t05a','t06a','z02a','z03a','z04a','b04a','b14b','b23a','b26a','b28a','b29a','b30a','c21a','n34','n106','n100','n102','n103','n107','n108','i12','i10','i29','n84','i53','i08','n90','b06','b08','b14','b23','b26','b28','b29','b30','z10','t04','t05','t06','t11','t12','t25','t26','t27','z02','z03','z04','c03','c04','c05','c06','c13','c14','c15','c16','c20','c23','c24','c28','c29','c30','z01','z12','z15','z16','z17','z20','i09','n54','n51','n67','n87','i25','i40'}
def base(s,lt):
    P_=s.setdefault('_p',planos(s));j=max([i for i in range(len(P_)) if lt>=P_[i][0]-1e-6] or [0]);a,b,k=P_[j];u=lt-a
    if k[0]=='p' and '@' in k:f=clipe(k,u)
    else:
        n,v=k.split('#');f=cena(n,int(v),u,b-a,zlib.crc32(f"{V}{s['id']}{j}".encode()))
        if n not in FRIO:f=vapor(f,s['start']+lt,.34)
    return f
reveza()
def tela(f):return skia.Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2BGRA),colorType=skia.kBGRA_8888_ColorType,copy=False)
# ---------- gráficos
GB=skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,H*.62),(0,H)],[C('#000000',0),C('#000000',170)]))
def quebra(s,z,mw):
    if fw(s,ALFA,z)<=mw:return [s]
    w=s.split();best=None
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]);m=max(fw(a,ALFA,z),fw(b,ALFA,z));m-=(420 if a[-1] in ',:.?' else 0)
        if best is None or m<best[0]:best=(m,[a,b])
    return best[1]
def frase(c,s,u,rest):
    """frase de impacto: palavras entram uma a uma, última linha em amarelo."""
    if u<0:return
    a=clamp(rest/.18);z=108;L=quebra(s,z,1500)
    while max(fw(l,ALFA,z) for l in L)>1700:z-=4;L=quebra(s,z,1500)
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,H*.5),(0,H)],[C('#000000',0),C('#000000',205*a*eout(u/.25))])))
    y=H-96-(len(L)-1)*z*1.14;w0=0
    for i,l in enumerate(L):
        x=96
        for w in l.split():
            k=eout((u-.045*w0)/.24);w0+=1;ww=fw(w+' ',ALFA,z)
            if k>0:
                f=skia.Font(ALFA,z);f.setSubpixel(True);yy=y+i*z*1.14+34*(1-k)
                c.drawString(w,x+3,yy+6,f,P('#000000',190*k*a,0,10));c.drawString(w,x,yy,f,P(YEL if i==len(L)-1 else '#FFFFFF',255*k*a))
            x+=ww
    k=eout((u-.1)/.4);rr(c,96,H-58,220*k,10,5,P(RED,255*a))
def chip(c,s,lt):
    if not s['sec']:return
    n,t=s['sec'];t=VC['curto'].get(n,t).upper();w=fw(t,DX,38);x,y=60,48;rr(c,x,y,w+128,84,42,P(CHAR,205));c.drawCircle(x+42,y+42,42,P(YEL));text(c,n,x+42,y+60,ALFA,50,INK,255,'c',False);text(c,t,x+100,y+56,DX,38,CREAM,255,'l',False)
def titulo(c,s,lt):
    D=s['dur'];n,t=s['sec'];im=VC['cap'][n];f=cena(im,0,lt,D,5);f=cv2.convertScaleAbs(f,alpha=.62);f=vapor(f,s['start']+lt,.3);c.drawImage(tela(f),0,0)
    c.drawRect(skia.Rect.MakeWH(W,H),lin(0,0,W,0,[C('#120C08',235),C('#120C08',130),C('#120C08',0)],[0,.5,1]))
    k=back(lt/.42);c.save();c.translate(300,H/2);c.scale(max(.01,k),max(.01,k));c.drawCircle(0,0,210,P(YEL));text(c,n,0,112,ALFA,320,INK,255,'c',False);c.restore()
    u=lt-.25;text(c,f"{VC['item']} {n} OF {VC['total']}",590,H/2-120+20*(1-eout(u/.3)),DX,46,YEL,255*eout(u/.3),'l')
    z=112;L=wrap(t,ALFA,z,1180)
    while len(L)>2:z-=6;L=wrap(t,ALFA,z,1180)
    for i,l in enumerate(L):
        k=eout((u-.12-.1*i)/.35);c.save();c.clipRect(skia.Rect.MakeXYWH(560,H/2-90+i*z*1.12,1300,z*1.35));text(c,l,590,H/2+ (z*.78 if len(L)>1 else z*.95)-60+i*z*1.12+60*(1-k),ALFA,z,'#FFFFFF',255*k,'l');c.restore()
    for i in range(1,int(VC['total'])+1):c.drawCircle(600+(i-1)*46,H/2+(230 if len(L)>1 else 150),16 if i==int(n) else 9,P(YEL if i<=int(n) else '#8A7A6C',255*eout(u/.4)))
def quiz(c,s,lt):
    e=s['sents'][-1][1];u=lt-e-.1
    if u<0:frase(c,"WHAT'S WRONG HERE?",lt-.25,9);return
    T=s['dur']-e-.1;x,y,r=W/2,H/2,170;c.drawRect(skia.Rect.MakeWH(W,H),P('#000000',90*eout(u/.3)));c.drawCircle(x,y,r+26,P(CHAR,225));p=P(YEL,255,22);c.drawArc(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),-90,360*(1-clamp(u/T)),False,p);text(c,str(max(1,3-int(u/T*3))),x,y+72,ALFA,210,CREAM,255,'c',False)
def tabela(c,s,lt):
    R_=VC['tab'];f=cena(VC['tabimg'],0,lt,s['dur'],9);f=cv2.GaussianBlur(cv2.resize(f,(480,270)),(0,0),7);f=cv2.convertScaleAbs(cv2.resize(f,(W,H)),alpha=.5);c.drawImage(tela(f),0,0)
    text(c,VC['tabt'],90,132,ALFA,88,YEL,255,'l');text(c,'Pause and save this one',W-90,126,DB,42,CREAM,255,'r');n=len(R_);h=min(150,(H-190-40)/n-14)
    for i,(a,b,si) in enumerate(R_):
        t0=s['sents'][si][0]-.12;k=eout((lt-t0)/.4)
        if k<=0:continue
        y=182+i*(h+14)+26*(1-k);rr(c,90,y,W-180,h,20,P('#FFF9EA',245*k));z=min(52,h*.42);w=fw(a,ALFA,z);rr(c,90,y,w+72,h,20,P(YEL,255*k));text(c,a,126,y+h/2+z*.36,ALFA,z,INK,255*k,'l',False)
        zz=46;mw=W-180-w-72-60;L=wrap(b,DB,zz,mw)
        while len(L)>2 or len(L)*zz*1.12>h-10:zz-=2;L=wrap(b,DB,zz,mw)
        for j,l in enumerate(L):text(c,l,90+w+72+34,y+h/2+zz*.36+(j-(len(L)-1)/2)*zz*1.12,DB,zz,INK,255*k,'l',False)
def fim(c,s,lt):
    f=cena('i25',0,lt,s['dur'],3);c.drawImage(tela(f),0,0);c.drawRect(skia.Rect.MakeWH(W,H),P(YEL,235));a=eout(lt/.5);text(c,'Hot Pan,',110,230,ALFA,118,INK,255*a,'l',False);text(c,'Cold Butter',110,362,ALFA,118,RED,255*a,'l',False);b=eout((lt-.4)/.5)
    rr(c,1012,232,816,464,26,P(INK,255*b));c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1022,242,796,444),18,18),True);g=cena(VC['prox'][0],0,lt,14,4);p=skia.Paint();p.setAlphaf(b);c.drawImageRect(tela(g),skia.Rect.MakeXYWH(1022,242,796,448),SMP,p);c.restore();text(c,'WATCH NEXT',1420,202,ALFA,50,INK,255*b,'c',False)
    for i,l in enumerate(wrap(VC['prox'][1],DX,58,820)):text(c,l,110,490+i*68,DX,58,INK,255*b,'l',False)
    d=eout((lt-1.4)/.5);rr(c,110,740,820,190,24,P(INK,255*d));text(c,'4 FREE PANTRY MIXES',152,818,ALFA,54,YEL,255*d,'l',False);text(c,'The link is under this video',152,886,DB,46,CREAM,255*d,'l',False);text(c,'Subscribe so you see the next one',1420,800,DB,46,INK,255*d,'c',False)
def inscreva(c,u):
    if u<0:return
    k=back(u/.4);dn=u>1.6;z=1-.07*math.sin(clamp((u-1.45)/.25)*math.pi);c.save();c.translate(W/2,870);c.scale(max(.01,k)*z,max(.01,k)*z);shadow(c,-330,-78,660,156,78,150);rr(c,-330,-78,660,156,78,P('#3B332E' if dn else '#E02020'));text(c,'Subscribed' if dn else 'Subscribe',0,26,DX,76,'#FFFFFF',255,'c',False);c.restore()
import diag
def quadro(s,lt,c):
    k=s['k']
    if k=='D':diag.FN[s['arg']](c,lt,s['dur'],[z[0] for z in s['sents']]+[99]*4);vig(c);return
    if k=='S':return titulo(c,s,lt)
    if k=='T':return tabela(c,s,lt)
    if k=='E':return fim(c,s,lt)
    c.drawImage(tela(base(s,lt)),0,0);vig(c)
    for i,o in enumerate(s['ch']):
        if o['over'] and o['fala']<=lt<o['b']+.0:
            if o['over']=='subscribe':inscreva(c,lt-o['fala'])
            else:frase(c,o['over'],lt-o['fala']-.12,o['b']-lt)
    if k=='Q':return quiz(c,s,lt)
    chip(c,s,lt)
def main():
    su=skia.Surface(W,H);c=su.getCanvas()
    if sys.argv[2]=='st':
        os.makedirs('st',exist_ok=True);fs=[]
        for a in sys.argv[3:]:
            i,_,q=a.partition('@');s=next(x for x in SEGS if x['id']==i);c.clear(0);quadro(s,float(q or .5)*s['dur'],c);f=f'st/{V}_{i}_{q}.jpg';su.makeImageSnapshot().save(f,skia.kJPEG,88);fs.append(f)
        subprocess.run(['montage',*fs,'-tile','4x','-geometry','600x338+3+3',f'st/{V}.jpg']);return
    w,nw=int(sys.argv[3]),int(sys.argv[4]);os.makedirs(f'seg/{V}',exist_ok=True)
    for n,s in enumerate(SEGS):
        o=f"seg/{V}/{s['id']}.mp4"
        if n%nw!=w or os.path.exists(o):continue
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','faster','-crf','20','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.t.mp4'],stdin=subprocess.PIPE)
        for f in range(round(s['dur']*30)):quadro(s,f/30,c);ff.stdin.write(su.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        ff.stdin.close();ff.wait();os.replace(o+'.t.mp4',o);print(s['id'],flush=True)
if __name__=='__main__':main()

```

## mix.py
```python
"""voz + trilha (Aakash Gandhi, Biblioteca do YouTube) com ducking + chiado real bem baixo nas cenas de panela quente."""
import sys,json,subprocess,os,numpy as np
import soundfile as sf
V=sys.argv[1];sys.argv=['x',V,'st']
import filme as F
SR=48000;N=int(F.TOTAL*SR);A='../hp002/aud/'
def rms(x):fr=x[:len(x)//480*480].reshape(-1,480);return np.sqrt((fr**2).mean(1))
def norm(x,tg=.085):r=rms(x);s=r[r>r.max()*.1];return x*(tg/(np.sqrt((s**2).mean())+1e-9))
def ff(p,af,ch):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,*(['-af',af] if af else []),'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
voz=np.zeros(N+SR,np.float32)
for s in F.SEGS:
    if s['k']=='E':continue
    x=norm(ff(f"v/{V}/{s['id']}.c.wav",None,1)[:,0]);k=int((s['start']+s['lead'])*SR);voz[k:k+len(x)]+=x[:max(0,len(voz)-k)]
voz=voz[:N];HOP=480;nb=N//HOP;blk=np.abs(voz[:nb*HOP]).reshape(nb,HOP).mean(1);vr=float(np.sqrt((voz[::7][np.abs(voz[::7])>.01]**2).mean()))
def load(p):
    x=ff(p,'dynaudnorm=f=150:g=7:p=0.7:m=30,acompressor=threshold=-34dB:ratio=5:attack=8:release=400:makeup=6,dynaudnorm=f=150:g=7:p=0.7:m=30',2);e=np.abs(x).max(1);w=SR//2;q=np.sqrt((e[:len(e)//w*w].reshape(-1,w)**2).mean(1));i=np.where(q>q.max()*.3)[0];x=x[i[0]*w:(i[-1]+1)*w];return x*(vr/float(np.sqrt((x[::5]**2).mean())))
O={'potato':(1,2,0),'beef':(2,0,1),'cabbage':(0,1,2)}[V];nm=('Lifting Dreams','White River','Dreamland');tr=[load(f'{A}{nm[i]} - Aakash Gandhi.mp3') for i in O]
XF=4*SR;mus=np.zeros((N+XF,2),np.float32);pos=k=0;f=np.sqrt(np.linspace(0,1,XF,dtype=np.float32))[:,None]
while pos<N:
    x=tr[k%3];n=min(len(x),len(mus)-pos);s=x[:n].copy();s[:XF]*=f[:min(XF,n)]
    if n==len(x):s[-XF:]*=f[::-1]
    mus[pos:pos+n]+=s;pos+=len(x)-XF;k+=1
mus=mus[:N];env=np.convolve(blk,np.ones(5)/5,mode='same');env/=np.percentile(env,99)+1e-9;hi,lo=10**(-4.5/20),10**(-15/20);g=hi-(hi-lo)*np.clip(env*10,0,1);g=np.convolve(g,np.ones(6)/6,mode='same')
tt=(np.arange(nb)+.5)*HOP/SR
# chiado: planos em que a panela está fritando de verdade
FRITA={'b04','b05','b09','c07','c02','c08','t07','t17','t21','z06','p5542018','p5542060','p855259','p8626680','p3195393','p31801687','p5081458','p6555022','p28450260','p37191796','b22','c12'}
ch=np.zeros(nb,np.float32)
for s in F.SEGS:
    if s['k'] in 'DSTE':continue
    for a,b,kk in s["_p"]:
        if kk.split('#')[0].split('@')[0] in FRITA:
            a0,b0=s['start']+a,s['start']+b;ch=np.maximum(ch,np.clip((tt-a0)/.25+.3,0,1)*np.clip((b0-tt)/.4+.3,0,1)*(tt>a0-.1)*(tt<b0+.15))
ch=np.convolve(ch,np.ones(12)/12,mode='same')*10**(-21/20)
c=ff(A+'chiado.wav',None,2);c*=vr/float(np.sqrt((c**2).mean()));L=len(c);xf=SR//2;h=np.sqrt(np.linspace(0,1,xf,dtype=np.float32))[:,None];lp=c[:L-xf].copy();lp[:xf]=c[:xf]*h+c[L-xf:]*h[::-1];ciz=np.tile(lp,(N//len(lp)+1,1))[:N]
g*=np.clip(tt/.4,0,1)*np.clip((N/SR-tt)/4,0,1);tb=tt*SR
os.makedirs('out',exist_ok=True)
with sf.SoundFile(f'out/{V}.raw.wav','w',SR,2,'PCM_24') as out:
    for a in range(0,N,SR*20):
        b=min(N,a+SR*20);ix=np.arange(a,b);m=mus[a:b]*np.interp(ix,tb,g).astype(np.float32)[:,None]+ciz[a:b]*np.interp(ix,tb,ch).astype(np.float32)[:,None];out.write(np.clip(m+voz[a:b][:,None],-1,1))
subprocess.run(['ffmpeg','-y','-v','error','-i',f'out/{V}.raw.wav','-af','loudnorm=I=-14:TP=-2:LRA=11','-ar','48000',f'out/{V}.wav'],check=True);print('mix ok',V)

```

## final.py
```python
"""junta segmentos, som, HQ, painel 720p, legenda e meta. uso: final.py <video>"""
import sys,json,subprocess,os,re
V=sys.argv[1];MODO=sys.argv[2:];sys.argv=['x',V,'st']
import filme as F
S=F.SEGS;ST={s['id']:s['start'] for s in S};run=lambda *a:subprocess.run(list(a),check=True)
M=json.load(open('metas.json'))[V]
def ts(x):return f'{int(x//3600):02d}:{int(x%3600//60):02d}:{x%60:06.3f}'.replace('.',',')
cues=[]
for s in S:
    for a,b,tx in s['sents']:
        w=tx.split();n=max(1,-(-len(w)//11));per=-(-len(w)//n);d=max(.6,b-a)
        for i in range(n):
            p=' '.join(w[i*per:(i+1)*per])
            if p:cues.append((s['start']+a+d*i/n,s['start']+a+d*(i+1)/n-.04,p))
os.makedirs('out',exist_ok=True);open(f'out/{V}.srt','w').write(''.join(f'{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n' for i,(a,b,c) in enumerate(cues,1)))
t=lambda i:f'{int(ST[i])//60}:{int(ST[i])%60:02d}'
CH='\n'.join(['0:00 '+M['ch'][0]]+[t(i)+' '+n for i,n in M['ch'][1]])
desc=M['desc'].replace('@@CAP@@',CH);assert '<' not in desc and '>' not in desc and '—' not in desc and len(desc)<4900,len(desc);assert all(len(x)<=100 for x in M['tit']),[len(x) for x in M['tit']];assert len(M['tags'])<=490,len(M['tags'])
json.dump(dict(tit=M['tit'],desc=desc,tags=M['tags'],fix=M['fix'],dur=round(F.TOTAL,2)),open(f'out/{V}.json','w'),ensure_ascii=False,indent=1);print(V,F.TOTAL/60,'min');print(CH)
if 'video' in MODO:
    open(f'seg/{V}/l.txt','w').write(''.join(f"file '{s['id']}.mp4'\n" for s in S))
    run('ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'seg/{V}/l.txt','-i',f'out/{V}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'out/{V}-hq.mp4')
    vb=int((86*8e6/F.TOTAL-128000-3e4)/1000)
    run('ffmpeg','-y','-v','error','-i',f'out/{V}-hq.mp4','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-preset','faster','-b:v',f'{vb}k','-maxrate',f'{vb*2}k','-bufsize',f'{vb*4}k','-c:a','aac','-b:a','128k','-movflags','+faststart',f'out/{V}-painel.mp4')
    for x in('hq','painel'):print(x,os.path.getsize(f'out/{V}-{x}.mp4')/1e6)

```

## folha.py
```python
import sys;V=sys.argv[1];sys.argv=['x',V,'st']
import filme as F,cv2,numpy as np
R=[];
for s in F.SEGS:
    if s['k'] in 'DSTE':continue
    for a,b,k in s["_p"]:
        kk=k.split('#')[0]
        f=F.clipe(k,(b-a)/2) if k[0]=='p' and '@' in k else cv2.imread(f'big/{kk}.jpg')
        t=cv2.resize(f,(240,135));cv2.putText(t,s['id']+' '+k,(3,12),0,.4,(0,0,0),3);cv2.putText(t,s['id']+' '+k,(3,12),0,.4,(0,255,255),1);R.append(t)
print(len(R),'planos');n=9;rows=[np.hstack(R[i:i+n]+[np.zeros((135,240,3),np.uint8)]*(n-len(R[i:i+n]))) for i in range(0,len(R),n)]
h=(len(rows)+2)//3
for j in range(3):cv2.imwrite(f'/tmp/f_{V}{j}.jpg',np.vstack(rows[j*h:(j+1)*h]),[1,80])

```

## capa.py
```python
from core import *
from PIL import Image,ImageEnhance
w,h=1280,720
def prep(p,sat,con,bri):
    im=Image.open(p).convert('RGB').resize((2560,1429),Image.LANCZOS)
    for E,v in((ImageEnhance.Brightness,bri),(ImageEnhance.Color,sat),(ImageEnhance.Contrast,con),(ImageEnhance.Sharpness,1.7)):im=E(im).enhance(v)
    im.save('/tmp/cc.png');return skia.Image.open('/tmp/cc.png')
def T(c,s,x,y,z,col,mw=None):
    while mw and skia.Font(ALFA,z).measureText(s)>mw:z-=2
    f=skia.Font(ALFA,z)
    c.drawString(s,x+6,y+10,f,skia.Paint(AntiAlias=True,Color=C('#000000',200),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=C('#0c0602'),Style=skia.Paint.kStroke_Style,StrokeWidth=26,StrokeJoin=skia.Paint.kRound_Join));c.drawString(s,x,y,f,P(col))
def mk(n,src,L,zoom=1,ax=.5,ay=.5,sat=1.15,con=1.08,bri=1.06,sh=0):
    s=skia.Surface(w,h);c=s.getCanvas();im=prep('img/'+src+'.jpg',sat,con,bri);k=max(w/im.width(),h/im.height())*zoom;a,b=im.width()*k,im.height()*k
    c.drawImageRect(im,skia.Rect.MakeXYWH((w-a)*ax,(h-b)*ay,a,b),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    if sh:c.drawRect(skia.Rect.MakeWH(w,h),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,h*.62)] if sh==1 else [(0,h),(0,h*.45)],[C('#000000',190),C('#000000',0)])))
    for l in L:T(c,*l)
    s.makeImageSnapshot().save('capas/'+n+'.jpg',skia.kJPEG,93)
Wt='#FFFFFF'
mk('beef-a','k01',[('YOU',36,170,170,Wt,640),('BOILED IT!',36,320,150,YEL,690)],1.0,bri=1.15)
mk('beef-b','b05',[('STOP',40,180,176,Wt,640),('STIRRING!',40,690,190,YEL,1100)],1.0,sh=2)
mk('beef-c','b03',[('SAME MEAT?',60,680,190,YEL,1160)],1.05,sh=2)
mk('potato-a','k02',[("DON'T",36,165,170,Wt,700),('TOUCH IT!',36,315,160,YEL,760)],1.0,bri=1.15)
mk('potato-b','k04',[('SQUEEZE IT!',40,690,190,YEL,1200)],1.0,sh=2,bri=1.12)
mk('potato-c','k05',[('SAME POTATO?',40,690,180,YEL,1200)],1.0,sh=2)
mk('cabbage-a','k03',[("DON'T",36,165,170,Wt,640),('BOIL IT!',36,320,165,YEL,700)],1.0,bri=1.15)
mk('cabbage-b','c08',[('NO WATER!',40,690,200,YEL,1200)],1.0,sh=2)
mk('cabbage-c','k06',[('SAME CABBAGE?',40,690,180,YEL,1200)],1.13,.5,.75,sh=2,bri=1.12)

```

## metas.json
```
{
 "potato": {
  "tit": [
   "Your Hash Browns Are STEAMING, Not Frying. The Old Diner Trick for a Crust That CRACKS",
   "NEVER Put Grated Potato Straight in the Pan. Do This First (1 Bag, 9 Crispy Plates)",
   "Same Potato, Same Pan: Why Diner Hash Browns Crunch and Yours Go Soggy"
  ],
  "ch": [
   "Your hash browns are steaming",
   [
    [
     "b1",
     "Why they go soggy"
    ],
    [
     "c1",
     "3 steps at the sink"
    ],
    [
     "d1",
     "The pan, the fat, and 7 minutes of nothing"
    ],
    [
     "e1",
     "What diners do the night before"
    ],
    [
     "g1",
     "Plate 1: Breakfast in one pan"
    ],
    [
     "h1",
     "Plate 2: Home fries"
    ],
    [
     "i1",
     "Plate 3: Roast potatoes that shatter"
    ],
    [
     "j1",
     "The man who made Paris steal potatoes"
    ],
    [
     "k1",
     "Plate 4: Potato cakes from leftover mash"
    ],
    [
     "l1",
     "Plate 5: Potatoes and onions"
    ],
    [
     "m1",
     "Plate 6: Skillet scalloped potatoes"
    ],
    [
     "n1",
     "Plate 7: Potato soup"
    ],
    [
     "o1",
     "Plate 8: Waffle iron hash browns"
    ],
    [
     "p1",
     "2 bad potatoes, and which potato to buy"
    ],
    [
     "q1",
     "Plate 9: The baked potato, no foil"
    ],
    [
     "r1",
     "What went wrong? Quick test"
    ],
    [
     "s1",
     "The whole method on one screen (save this)"
    ]
   ]
  ],
  "desc": "Pale, limp, stuck to the pan. That hash brown never fried. It steamed. Here is the thirty second fix at the sink, the overnight trick diners use, and nine plates of crisp potatoes from one five pound bag.\n\nFREE: 4 PANTRY MIX RECIPES (pancakes, taco seasoning, cream soup, brownies)\nhttps://tavindigital.online/skipbox/?utm_source=youtube&utm_campaign=hp002\nThey are on the page, no email needed. The full book, Skip the Box, has 101 homemade mixes with labels to print. It is ours, and it is $17.\n\nCHAPTERS\n@@CAP@@\n\nTHE METHOD\nRusset potato, big holes. Rinse until clear, squeeze twice in a towel. Salt last. 2 tablespoons of fat in a 10 inch pan, medium heat. Half an inch thick. 7 minutes, hands off. Turn with a plate, 5 more. No lid.\nBetter: boil whole in the skins about 15 minutes, chill overnight, grate cold.\n\nFOOD SAFETY: cook eggs until the white and yolk are firm (FDA). Cut away green spots and sprouts, and throw out potatoes that are very green or taste bitter. Take foil off baked potatoes and refrigerate within 2 hours.\n\nSOURCES: America's Test Kitchen (home fries, baked potatoes, baking soda), Serious Eats and Simply Recipes (roast potatoes, hash browns), Michigan State University Extension and University of Alaska Fairbanks (potato safety and storage), Farmers' Almanac and Atlas Obscura (Parmentier).\n\nAbout this channel: Roz is a fictional host created with AI, and so are her voice and many of the still pictures. Many clips are licensed stock footage. We work from published recipes and food safety pages, and we have not cooked every dish on camera. Stoves and pans differ, so trust what you see and hear more than the clock.\n\nMusic: Aakash Gandhi, YouTube Audio Library.\n\n#hashbrowns #potatoes #cookingtips",
  "tags": "hash browns, how to make hash browns, crispy hash browns, diner hash browns, why are my hash browns soggy, home fries, crispy roast potatoes, potato recipes, potato cakes, leftover mashed potatoes, scalloped potatoes, potato soup, baked potato no foil, waffle iron hash browns, rosti, potatoes and onions, cast iron cooking, cooking for one, old fashioned cooking tricks, cooking tips",
  "fix": "Ketchup, gravy, hot sauce, or nothing at all? Settle it below. 🥔\n\nThe 4 free pantry mixes I mentioned are here, no email needed: https://tavindigital.online/skipbox/?utm_source=youtube&utm_campaign=hp002"
 },
 "beef": {
  "tit": [
   "If Your Ground Beef Turns GRAY, You Didn't Brown It. You BOILED It (7 One Skillet Suppers)",
   "STOP Stirring Your Ground Beef! Do This for the First 4 Minutes Instead (7 Cheap Suppers)",
   "Same Meat, Same Pan: The Old Burger Stand Trick That Fixes Gray Ground Beef"
  ],
  "ch": [
   "You didn't brown it, you boiled it",
   [
    [
     "b1",
     "What the pan is telling you"
    ],
    [
     "c1",
     "3 moves that fix it"
    ],
    [
     "d1",
     "The baking soda trick"
    ],
    [
     "e1",
     "Brown is not done"
    ],
    [
     "f1",
     "Supper 1: The five cent burger"
    ],
    [
     "g1",
     "Supper 2: Sloppy skillet, no can"
    ],
    [
     "h1",
     "Supper 3: Taco night, no envelope"
    ],
    [
     "j1",
     "Supper 4: Cheeseburger macaroni, and the famous box"
    ],
    [
     "m1",
     "Supper 5: Salisbury steak"
    ],
    [
     "n1",
     "Supper 6: Creamed beef on toast"
    ],
    [
     "o1",
     "Supper 7: End of the week soup"
    ],
    [
     "o5",
     "Beef hash, and how to stretch a pound"
    ],
    [
     "p1",
     "Rinse it? Which fat? Freeze it how?"
    ],
    [
     "q1",
     "What went wrong? Quick test"
    ],
    [
     "r1",
     "The whole method on one screen (save this)"
    ]
   ]
  ],
  "desc": "Gray, wet and chewy is not browned beef. It is boiled beef. Here is why it happens, the one flat slab trick that fixes it, and seven suppers from one skillet, for one person or for four.\n\nFREE: 4 PANTRY MIX RECIPES (pancakes, taco seasoning, cream soup, brownies)\nhttps://tavindigital.online/skipbox/?utm_source=youtube&utm_campaign=hp003\nThey are on the page, no email needed. The full book, Skip the Box, has 101 homemade mixes with labels to print. It is ours, and it is $17.\n\nCHAPTERS\n@@CAP@@\n\nTHE METHOD\nHot, dry pan (nonstick: medium heat, never empty). One pound, pressed in as one flat slab. 4 minutes, hands off. Cut in four, flip, 2 minutes, then break it up. For crumbles: 1/4 teaspoon baking soda in 1 tablespoon water, mixed in, 15 minutes in the refrigerator.\n\nFOOD SAFETY: ground beef to 160 F on a thermometer. Color is not a safe guide (USDA). Refrigerate within 2 hours, use within 3 to 4 days.\n\nSOURCES: USDA Food Safety and Inspection Service (ground beef, color and doneness), America's Test Kitchen (baking soda and ground meat), General Mills company history (Hamburger Helper), Art of Manliness, Atlas Obscura and Oklahoma news archives (fried onion burger), Smithsonian Magazine (Salisbury steak).\nHamburger Helper is a trademark of its owner. This video is not sponsored.\n\nAbout this channel: Roz is a fictional host created with AI, and so are her voice and many of the still pictures. Many clips are licensed stock footage. We work from published recipes and food safety pages, and we have not cooked every dish on camera. Stoves and pans differ, so trust what you see and hear more than the clock.\n\nMusic: Aakash Gandhi, YouTube Audio Library.\n\n#groundbeef #skilletmeals #cookingtips",
  "tags": "ground beef, how to brown ground beef, why does ground beef turn gray, ground beef recipes, ground beef baking soda, oklahoma onion burger, sloppy joe from scratch, homemade taco seasoning, homemade hamburger helper, cheeseburger macaroni, salisbury steak, creamed beef on toast, hamburger soup, beef hash, one skillet dinners, cheap dinners, cooking for one, cast iron cooking, old fashioned recipes, cooking tips",
  "fix": "Which of the seven are you making first? And did your house have the box? 🍔\n\nThe 4 free pantry mixes I mentioned (taco seasoning too) are here, no email needed: https://tavindigital.online/skipbox/?utm_source=youtube&utm_campaign=hp003"
 },
 "cabbage": {
  "tit": [
   "STOP Boiling Cabbage! Put It in a HOT Skillet Instead (1 Head, 8 Cheap Suppers)",
   "NEVER Cook Cabbage in Water Past Minute 5. Do This Instead, and It Turns Sweet",
   "Same Cabbage, Two Pans: Why One Stinks Up the House and One Tastes Like Supper"
  ],
  "ch": [
   "Minute five to minute seven",
   [
    [
     "b1",
     "Why boiled cabbage stinks"
    ],
    [
     "b6",
     "The 3 minute fast lane"
    ],
    [
     "c1",
     "Supper 1: Cabbage steak"
    ],
    [
     "d1",
     "Supper 2: Cabbage and noodles"
    ],
    [
     "e1",
     "Supper 3: Bacon cabbage"
    ],
    [
     "f1",
     "Supper 4: Scalloped cabbage"
    ],
    [
     "g1",
     "Captain Cook's sauerkraut trick"
    ],
    [
     "h1",
     "Supper 5: Slaw that never weeps"
    ],
    [
     "i1",
     "Supper 6: Lazy cabbage rolls"
    ],
    [
     "j1",
     "Turn it blue, turn it pink"
    ],
    [
     "k1",
     "Supper 7: Cabbage and potato cakes"
    ],
    [
     "l1",
     "Supper 8: The soup that uses the rest"
    ],
    [
     "l5",
     "Bonus: Cabbage pancake"
    ],
    [
     "m1",
     "How to buy it, keep it and rescue it"
    ],
    [
     "n1",
     "What went wrong? Quick test"
    ],
    [
     "o1",
     "The whole method on one screen (save this)"
    ]
   ]
  ],
  "desc": "Between minute five and minute seven, a pot of boiling cabbage doubles its rotten egg smell. That is the cabbage most of us grew up with. Here is the other one: hot skillet, sweet, brown, and eight suppers from one head.\n\nFREE: 4 PANTRY MIX RECIPES (pancakes, taco seasoning, cream soup, brownies)\nhttps://tavindigital.online/skipbox/?utm_source=youtube&utm_campaign=hp004\nThey are on the page, no email needed. The full book, Skip the Box, has 101 homemade mixes with labels to print. It is ours, and it is $17.\n\nCHAPTERS\n@@CAP@@\n\nTHE METHOD\nFast, or brown, and nothing in between. Boiling: 4 minutes and out. Wedges: core in, cut side down, 5 minutes, then butter, 2 spoons of water and a lid. Slaw: 1 1/2 teaspoons salt on half a head, 1 hour, rinse, squeeze, dress. Red cabbage: add something sour. Soup: cabbage goes in last.\n\nFOOD SAFETY: ground beef to 160 F, eggs cooked firm, leftovers in the refrigerator within 2 hours. Quick pickled cabbage is a refrigerator recipe, not a canned one.\n\nSOURCES: Shirley Corriher, CookWise, and Harold McGee, On Food and Cooking (hydrogen sulfide in boiled cabbage), James Cook's journal of 1769, State Library of New South Wales, America's Test Kitchen (salted slaw), Washington State University Extension (sauerkraut), USDA food safety pages.\n\nAbout this channel: Roz is a fictional host created with AI, and so are her voice and many of the still pictures. Many clips are licensed stock footage. We work from published recipes and food safety pages, and we have not cooked every dish on camera. Stoves and pans differ, so trust what you see and hear more than the clock.\n\nMusic: Aakash Gandhi, YouTube Audio Library.\n\n#cabbage #cheapmeals #cookingtips",
  "tags": "cabbage recipes, how to cook cabbage, fried cabbage, cabbage steak, why does cabbage smell, cabbage and noodles, haluski, southern fried cabbage, scalloped cabbage, coleslaw not watery, unstuffed cabbage rolls, bubble and squeak, cabbage soup, sauerkraut, red cabbage, cheap dinners, cooking for one, cast iron cooking, old fashioned recipes, cooking tips",
  "fix": "Be honest: did your house smell like cabbage? And who was cooking it? 🥬\n\nThe 4 free pantry mixes I mentioned (cream soup too) are here, no email needed: https://tavindigital.online/skipbox/?utm_source=youtube&utm_campaign=hp004"
 }
}
```
