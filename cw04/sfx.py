# Trilha e efeitos do Crosswind #04 (U-2 e o carro). Modelo: cw03/sfx.py. Uso: python3 cw04/sfx.py -> cw04/sfx.wav
import numpy as np, wave, json, os
from scipy.signal import lfilter
AQUI=os.path.dirname(os.path.abspath(__file__))
T=json.load(open(os.path.join(AQUI,'..','atlas-motion','public','u2','tempos.json')))
sr=48000; dur=T['total']; n=int(sr*dur); t=np.arange(n)/sr
rng=np.random.default_rng(4)
lp=lambda x,a: lfilter([a],[1,a-1],x)
out=np.zeros(n)
B={b['cena']:b for b in T['blocos']}
def ts(c,i,p=None):
    f=B[c]['falas'][i]; x=f['t']
    if p:
        k=f['txt'].lower().find(p.lower())
        if k>=0: x+=f['d']*k/(len(f['txt'])+1)
    return x
def ini(c): return B[c]['ini']
def fim(c): return B[c]['fim']
def soma(i0,x):
    if i0<0 or i0>=n: return
    k=min(len(x),n-i0); out[i0:i0+k]+=x[:k]
# trilha: pad grave cinematográfico, troca a cada bloco
prog=[(55.0,82.41,110.0),(49.0,73.42,98.0),(58.27,87.31,116.54),(51.91,77.78,103.83)]
for k,b in enumerate(T['blocos']):
    a,z=b['ini'],b['fim']; i0,i1=int(a*sr),min(n,int(z*sr)+int(sr*0.6))
    tt=np.arange(i1-i0)/sr; env=np.minimum(1,tt/1.5)*np.minimum(1,(i1-i0-np.arange(i1-i0))/sr/1.0)
    seg=np.zeros(i1-i0)
    for j,f0 in enumerate(prog[k%4]):
        seg+=(0.05-0.012*j)*np.sin(2*np.pi*f0*tt+0.6*np.sin(2*np.pi*0.2*tt+j))
        seg+=0.01*np.sin(2*np.pi*f0*2.003*tt)
    out[i0:i1]+=seg*env
# pulso tenso nos blocos de pouso
beat=60/96
for c in ['pista','dois','carro','chamada','final']:
    x=ini(c)
    while x<fim(c):
        m=int(0.35*sr); tt=np.arange(m)/sr; soma(int(x*sr),0.15*np.sin(2*np.pi*48*tt*(1-0.3*tt))*np.exp(-tt*11)); x+=beat
# turbina do jato (assobio + ronco) e vento
w=lp(rng.standard_normal(n),0.03); w/=np.abs(w).max()
def jato(a,z,g=.12):
    m=(t>=a)&(t<z+0.6); tt=t[m]-a
    env=np.minimum(1,tt/1.2)*np.minimum(1,(z+0.6-t[m])/1.0)
    out[m]+=g*env*(0.5*np.sin(2*np.pi*3150*tt+2*np.sin(2*np.pi*0.3*tt))*0.15+w[m]*1.4)
def vento(a,z,g):
    m=(t>=a)&(t<z+0.5); out[m]+=w[m]*g*np.minimum(1,(t[m]-a)/1.0)*np.minimum(1,(z+0.5-t[m])/1.0)
for c in ['pista','flutua','dois','chamada','tombo','final']: jato(ini(c),fim(c),.10)
for c in ['altitude','canto','porque']: vento(ini(c),fim(c),.12)
# motor do carro (V8 grave pulsando)
def motor(a,z,g=.14,f=48):
    i0=int(a*sr); m=int((z-a)*sr); tt=np.arange(m)/sr
    x=np.sign(np.sin(2*np.pi*f*tt))*0.4+np.sin(2*np.pi*f*2*tt)*0.5+np.sin(2*np.pi*f*0.5*tt)*0.4
    x=lp(x,0.08)*3
    soma(i0,x*g*np.minimum(1,tt/0.6)*np.minimum(1,(m/sr-tt)/0.6))
motor(ts('pista',1),fim('pista'),.16,46); motor(ts('carro',2,'floors it'),ts('carro',3),.22,52); motor(ini('chamada'),fim('chamada'),.14,50); motor(ini('final'),ts('final',2),.12,46)
def whoosh(t0,d=.8,g=.35):
    m=int(d*sr); x=lp(rng.standard_normal(m),0.12); e=np.sin(np.pi*np.linspace(0,1,m))**3; soma(int(t0*sr),x*e/np.abs(x).max()*g)
def hit(t0,g=.6,f=55,ru=.3):
    m=int(.9*sr); tt=np.arange(m)/sr; soma(int(t0*sr),(np.sin(2*np.pi*f*tt*(1-0.35*tt))*np.exp(-tt*5)+ru*lp(rng.standard_normal(m),0.4)*np.exp(-tt*22))*g)
def bip(t0,g=.12):  # clique de rádio (aperta o PTT)
    m=int(.06*sr); tt=np.arange(m)/sr; soma(int(t0*sr),np.sign(np.sin(2*np.pi*1200*tt))*np.exp(-tt*60)*g)
    x=lp(rng.standard_normal(int(.12*sr)),0.5); soma(int((t0+0.05)*sr),x*0.05*np.exp(-np.arange(len(x))/sr*30))
def raspa(t0,d=.9,g=.3):
    m=int(d*sr); tt=np.arange(m)/sr; x=rng.standard_normal(m); x=x-lp(x,0.2); soma(int(t0*sr),x*np.exp(-tt*3)*g*np.minimum(1,tt*20))
def tick(t0,g=.1,f=2600):
    m=int(.03*sr); tt=np.arange(m)/sr; soma(int(t0*sr),np.sin(2*np.pi*f*tt)*np.exp(-tt*220)*g)
for b in T['blocos'][1:]: whoosh(b['ini']-0.45)
for b in T['blocos']:
    for i,f in enumerate(b['falas'][1:]): hit(f['t'],.22,[95,85,105,80][i%4],.12)
hit(ini('titulo')+0.1,.6,70,.25)
for c,i,p in [('pista',3,'Two feet'),('pista',3,'One foot'),('pista',3,'Left rudder'),('pista',3,'Inches'),('chamada',0,'Two feet'),('chamada',0,'One and a half'),('chamada',0,'One.'),('chamada',0,'Left rudder'),('chamada',0,'Inches')]: bip(ts(c,i,p)-0.08)
for c,i,p,g_ in [('pista',4,None,.8),('pista',4,'gamble',.7),('altitude',2,'boil',.6),('altitude',4,None,.6),('asa',3,None,.5),('canto',0,'coffin',.8),('canto',4,'five',.6),('canto',6,'exactly the wing',.7),
  ('bicicleta',2,None,.6),('bicicleta',4,'fall off',.7),('flutua',3,'It floats',.7),('cego',4,'in the way',.6),('dois',2,None,.5),('dois',3,'drops hard',.9),('dois',5,'one number',.7),
  ('carro',1,'another qualified',.6),('tombo',3,None,.6),('porque',3,'into reach',.7),('resultado',1,None,.6),('resultado',3,None,.6),('final',2,None,.7)]:
    hit(ts(c,i,p),g_,52,.5)
raspa(ts('tombo',2,'and touches'),1.2,.35)
raspa(ts('dois',3,'drops hard'),.4,.3)
for k in range(40): tick(ts('altitude',0)+k*0.04,.05)
for k in range(30): tick(ts('resultado',3)+k*0.033,.05)
out=np.tanh(out*1.1)*0.7
wv=wave.open(os.path.join(AQUI,'sfx.wav'),'wb');wv.setnchannels(1);wv.setsampwidth(2);wv.setframerate(sr);wv.writeframes((out*32767).astype(np.int16).tobytes());wv.close()
print('ok',round(dur,1))
