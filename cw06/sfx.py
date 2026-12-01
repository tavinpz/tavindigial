# Trilha e efeitos do Crosswind #06 (Learjet 60). Modelo: cw04/sfx.py. Uso: python3 cw06/sfx.py -> cw06/sfx.wav
import numpy as np, wave, json, os
from scipy.signal import lfilter
AQUI=os.path.dirname(os.path.abspath(__file__))
T=json.load(open(os.path.join(AQUI,'..','atlas-motion','public','lj60','tempos.json')))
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
prog=[(55.0,65.41,82.41),(49.0,58.27,73.42),(51.91,61.74,77.78),(46.25,55.0,69.3)]  # menor, mais sóbrio
for k,b in enumerate(T['blocos']):
    a,z=b['ini'],b['fim']; i0,i1=int(a*sr),min(n,int(z*sr)+int(sr*0.6))
    tt=np.arange(i1-i0)/sr; env=np.minimum(1,tt/1.5)*np.minimum(1,(i1-i0-np.arange(i1-i0))/sr/1.0)
    seg=np.zeros(i1-i0)
    for j,f0 in enumerate(prog[k%4]):
        seg+=(0.05-0.012*j)*np.sin(2*np.pi*f0*tt+0.6*np.sin(2*np.pi*0.2*tt+j))
        seg+=0.01*np.sin(2*np.pi*f0*2.003*tt)
    out[i0:i1]+=seg*env
# pulso tenso (sóbrio) nos blocos de investigação
beat=60/84
for c in ['gancho','virada1','numeros','virada2']:
    x=ini(c)
    while x<fim(c):
        m=int(0.35*sr); tt=np.arange(m)/sr; soma(int(x*sr),0.12*np.sin(2*np.pi*46*tt*(1-0.3*tt))*np.exp(-tt*11)); x+=beat
w=lp(rng.standard_normal(n),0.03); w/=np.abs(w).max()
def jato(a,z,g=.12):
    m=(t>=a)&(t<z+0.6); tt=t[m]-a
    env=np.minimum(1,tt/1.2)*np.minimum(1,(z+0.6-t[m])/1.0)
    out[m]+=g*env*(0.5*np.sin(2*np.pi*3150*tt+2*np.sin(2*np.pi*0.3*tt))*0.12+w[m]*1.4)
def vento(a,z,g):
    m=(t>=a)&(t<z+0.5); out[m]+=w[m]*g*np.minimum(1,(t[m]-a)/1.0)*np.minimum(1,(z+0.5-t[m])/1.0)
def ronco(a,z,g):  # turbulência: ronco grave modulado
    m=(t>=a)&(t<z+0.5); tt=t[m]-a; mod=0.5+0.5*np.abs(np.sin(2*np.pi*0.9*tt)*np.sin(2*np.pi*0.37*tt+1))
    out[m]+=g*lp(rng.standard_normal(m.sum()),0.01)*30*mod*np.minimum(1,tt/1.0)*np.minimum(1,(z+0.5-t[m])/1.0)
jato(ini('gancho'),ts('gancho',2),.08); jato(ini('rota'),fim('rota'),.08); jato(ini('numeros'),fim('numeros'),.06)
vento(ts('gancho',1),ts('gancho',2),.18); vento(ini('numeros'),fim('numeros'),.16); vento(ini('tuck'),fim('tuck'),.07)
ronco(ts('rota',2),fim('rota'),.10); ronco(ini('turbulencia'),ts('turbulencia',4),.12)
def whoosh(t0,d=.8,g=.3):
    m=int(d*sr); x=lp(rng.standard_normal(m),0.12); e=np.sin(np.pi*np.linspace(0,1,m))**3; soma(int(t0*sr),x*e/np.abs(x).max()*g)
def hit(t0,g=.6,f=55,ru=.3):
    m=int(.9*sr); tt=np.arange(m)/sr; soma(int(t0*sr),(np.sin(2*np.pi*f*tt*(1-0.35*tt))*np.exp(-tt*5)+ru*lp(rng.standard_normal(m),0.4)*np.exp(-tt*22))*g)
def tick(t0,g=.1,f=2600):
    m=int(.03*sr); tt=np.arange(m)/sr; soma(int(t0*sr),np.sin(2*np.pi*f*tt)*np.exp(-tt*220)*g)
def alarme(t0,d=1.6,g=.05):  # bip de alerta suave (overspeed)
    k=0
    while k*0.25<d:
        m=int(.12*sr); tt=np.arange(m)/sr; soma(int((t0+k*0.25)*sr),np.sin(2*np.pi*1400*tt)*np.minimum(1,tt*200)*np.exp(-tt*8)*g); k+=1
for b in T['blocos'][1:]: whoosh(b['ini']-0.45)
for b in T['blocos']:
    for i,f in enumerate(b['falas'][1:]): hit(f['t'],.2,[95,85,105,80][i%4],.1)
for c,i,p,g_ in [('gancho',1,'fell',.6),('gancho',2,'four miles',.8),('gancho',4,None,.8),('aposta',1,None,.5),('rota',4,'Mayday',.8),('profundor',6,'could not',.6),
  ('virada1',0,None,.7),('virada1',3,'Or did',.6),('corner',3,'coffin',.8),('corner',8,'point seven eight',.6),('tuck',4,'Mach tuck',.7),('numeros',3,'twenty two',.8),
  ('banco',3,'Two G',.6),('carga',2,'four times',.7),('flutter',5,'tore',.7),('virada2',0,'distance',.8),('virada2',7,'two and a half',.7),('virada2',9,'cause',.7),('caixa',0,None,.5),('fecho',4,None,.6)]:
    hit(ts(c,i,p),g_,52,.4)
for k in range(30): tick(ts('gancho',1,'fell')+k*0.08,.04)
alarme(ts('numeros',2,'overspeed'))
for k in range(20): tick(ts('numeros',1)+k*0.05,.03)
out=np.tanh(out*1.1)*0.7
wv=wave.open(os.path.join(AQUI,'sfx.wav'),'wb');wv.setnchannels(1);wv.setsampwidth(2);wv.setframerate(sr);wv.writeframes((out*32767).astype(np.int16).tobytes());wv.close()
print('ok',round(dur,1))
