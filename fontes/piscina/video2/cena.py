#!/usr/bin/env python3
# Gera cena.html?p=<peça>: monta cada peça (gancho ou corpo) a partir de quadros já filmados + tarja, legenda e cartões.
import json, os
from pecas import G
aqui = os.path.dirname(os.path.abspath(__file__))
CSS = r'''
@font-face{font-family:"Bric";font-weight:600 800;src:url(../v3/f/bric.woff2) format("woff2")}
@font-face{font-family:"Fig";font-weight:400 800;src:url(../v3/f/fig.woff2) format("woff2")}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#000;overflow:hidden}
body{width:1080px;height:1920px;-webkit-font-smoothing:antialiased;font-family:"Fig",sans-serif}
#palco{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#04284A}
#vid{position:absolute;left:0;top:0;width:1080px;height:1920px;display:block;will-change:transform}
#borda{position:absolute;inset:0;background:radial-gradient(1250px 1500px at 50% 46%,rgba(0,0,0,0) 52%,rgba(2,14,10,.34) 100%)}
#tinta{position:absolute;inset:0;background:radial-gradient(900px 1300px at 50% 55%,#5E9F3C,#356F2B);opacity:0}
.ia{position:absolute;left:0;right:0;top:1258px;text-align:center;font:600 26px/1 "Fig",sans-serif;color:rgba(255,255,255,.86);text-shadow:0 2px 8px rgba(3,24,44,.9),0 0 2px rgba(3,24,44,.9);z-index:19;opacity:0}
.tarja{position:absolute;left:0;right:0;top:286px;display:flex;justify-content:center;z-index:20}
.tarja b{display:block;padding:11px 28px 15px;border-radius:20px;background:#FFC83A;color:#062C47;font:800 48px/1 "Bric",sans-serif;letter-spacing:-.02em;white-space:nowrap;box-shadow:0 0 0 6px #fff,0 18px 34px -8px rgba(3,24,44,.55)}
.cn{position:absolute;inset:0;display:none;background:radial-gradient(1200px 900px at 50% 10%,#0B6FB3 0%,#053A66 46%,#04284A 100%);color:#fff}
.c1a{position:absolute;left:0;right:0;top:322px;text-align:center;font:700 58px/1 "Fig";color:rgba(255,255,255,.9)}
.c1b{position:absolute;left:0;right:0;top:398px;text-align:center;font:800 164px/1 "Bric";letter-spacing:-.03em;color:#FFC83A}
.cam{position:absolute;left:140px;width:800px;height:156px;border-radius:38px;background:#fff;box-shadow:0 26px 50px -18px rgba(0,16,34,.7);display:flex;align-items:center;gap:30px;padding:0 34px}
.cam i,.c3t i,.marca i{font-style:normal;flex:none;display:grid;place-items:center;width:98px;height:98px;border-radius:50%;background:#FFC83A;color:#062C47;font:800 60px/1 "Bric"}
.cam b{font:800 62px/1 "Bric";letter-spacing:-.02em;color:#062C47}
.c3t{position:absolute;left:0;right:0;top:330px;display:flex;justify-content:center;align-items:center;gap:28px}
.c3t b{font:800 96px/1 "Bric";letter-spacing:-.02em}
.c3p{position:absolute;left:110px;width:860px;top:560px;padding:54px 30px 50px;border-radius:44px;background:#fff;text-align:center;box-shadow:0 30px 60px -20px rgba(0,16,34,.75)}
.c3p b{display:block;font:800 112px/1 "Bric";letter-spacing:-.03em;color:#062C47;white-space:nowrap}
.c3p span{display:block;margin-top:22px;font:700 56px/1 "Fig";color:#4B6B80}
.c3f{position:absolute;left:0;right:0;top:920px;text-align:center;font:600 28px/1 "Fig";color:rgba(255,255,255,.6)}
.marca{position:absolute;left:0;right:0;top:820px;display:flex;justify-content:center;z-index:30;opacity:0}
.marca div{display:flex;align-items:center;gap:26px;padding:20px 44px 20px 22px;border-radius:80px;background:#062C47;box-shadow:0 0 0 6px #fff,0 30px 60px -16px rgba(0,10,24,.8)}
.marca b{font:800 70px/1 "Bric";letter-spacing:-.02em;color:#fff;white-space:nowrap}
.leg{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:50;font-family:"Bric",sans-serif;font-weight:800;font-size:92px;line-height:1.04;letter-spacing:-.02em;text-align:center}
.leg div{position:absolute;left:40px;right:40px;display:none}
.leg div.on{display:block}
.leg div.uma{font-size:96px;white-space:nowrap}
.leg span{display:inline-block;padding:0 .11em;color:#fff;text-shadow:0 4px 0 rgba(3,24,44,.55),0 10px 34px rgba(3,24,44,.75);-webkit-text-stroke:10px rgba(3,24,44,.92);paint-order:stroke fill}
.leg span.at{color:#FFC83A}
'''
JS = r'''
var q=new URLSearchParams(location.search), g=TODAS[q.get('p')];
var FONTES={b1:['g/b1/',3,24,144],va:['g/va/',4,30,712],vb:['g/vb/',4,30,348],app:['g/app/',4,30,180]};
var ez={lin:function(k){return k},out:function(k){return 1-Math.pow(1-k,3)},'in':function(k){return k*k*k},back:function(k){var c=1.70158;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)}};
function cl(k){return Math.max(0,Math.min(1,k))}
function $(s){return document.querySelector(s)}
var img=$('#vid'), tinta=$('#tinta'), borda=$('#borda'), tarja=$('.tarja b'), ia=$('.ia'), leg=$('.leg'), marca=$('.marca'), pags=[], atual='';
if(g.tarja){tarja.textContent=g.tarja; var fs=48; while(tarja.scrollWidth>900&&fs>30){fs-=1; tarja.style.fontSize=fs+'px'}} else $('.tarja').remove();
g.leg.forEach(function(p){var d=document.createElement('div'), pal=[]; d.style.top=p[3]+'px'; if(p[4]) d.className=p[4];
  p[2].split('|').forEach(function(l,i){ if(i) d.appendChild(document.createElement('br')); l.split(' ').forEach(function(w){var s=document.createElement('span'); s.textContent=w; d.appendChild(s); pal.push(s)})});
  leg.appendChild(d); pags.push({d:d,t0:p[0],t1:p[1],pal:pal})});
function pop(e,tau,d,dur){var k=cl((tau-d)/(dur||.3)); e.style.opacity=cl((tau-d)/.12); e.style.transform='scale('+(.72+.28*ez.back(k)).toFixed(4)+')'}
function cartas(id,tau,s){
  if(id==='c1'){ $('.c1a').style.opacity=cl(tau/.15); pop($('.c1b'),tau,.04,.34); [].forEach.call(document.querySelectorAll('.cam'),function(e,i){pop(e,tau,.42+i*.3,.32)}) }
  if(id==='c3'){ pop($('.c3t'),tau,.02,.32); pop($('.c3p'),tau,s.k1,.34); $('.c3f').style.opacity=cl((tau-s.k1-.5)/.3) }
}
window.vaiPara=function(t){
  var s=g.seg[g.seg.length-1], i; for(i=0;i<g.seg.length;i++){ if(t<g.seg[i].t1-1e-6){ s=g.seg[i]; break } }
  var k=cl((t-s.t0)/(s.t1-s.t0)), html=!FONTES[s.src], nome='';
  ['c1','c3'].forEach(function(id){ $('#'+id).style.display=(s.src===id)?'block':'none' });
  img.style.visibility=html?'hidden':'visible'; borda.style.display=(s.src==='b1')?'block':'none';
  var m=g.merg?cl((t-g.merg[0])/(g.merg[1]-g.merg[0])):0;
  if(html) cartas(s.src,t-s.t0,s);
  else { var f=FONTES[s.src], tau=(s.fr!==undefined)?s.fr:s.a+(s.b-s.a)*k, idx=Math.max(1,Math.min(f[3],Math.round(tau*f[2])+1));
    var zz=s.z||[1,1,'lin'], o=s.o||[50,50], z=zz[0]+(zz[1]-zz[0])*ez[zz[2]](k);
    if(s.soco) z*=1+.045*(1-ez.out(cl((t-s.t0)/.16)));
    z*=1+2.3*m*m*m;
    img.style.transformOrigin=o[0]+'% '+o[1]+'%'; img.style.transform='scale('+z.toFixed(4)+')';
    img.style.filter=(s.src==='b1'?'contrast(1.05) saturate(1.14)':'none')+(m>0?' blur('+(20*m*m).toFixed(1)+'px)':'');
    nome=f[0]+('0000'+idx).slice(-f[1])+'.jpg' }
  tinta.style.opacity=g.tinta?(.62*m*m).toFixed(3):0;
  if(g.tarja){ tarja.style.opacity=t<g.tarja_fim-1e-6?1:0; tarja.style.transform='rotate(-1.5deg) scale('+(1+.09*(1-ez.out(cl(t/.28)))).toFixed(4)+')' }
  ia.style.opacity=g.ia.some(function(r){return t>=r[0]&&t<r[1]})?1:0;
  var mk=null; (g.marcas||[]).forEach(function(x){ if(t>=x[0]&&t<x[0]+1.05) mk=x });
  if(mk){ marca.querySelector('i').textContent=mk[1]; marca.querySelector('b').textContent=mk[2]; var u=t-mk[0];
    marca.style.opacity=Math.min(cl(u/.08),1-cl((u-.85)/.2)); marca.style.transform='scale('+(.7+.3*ez.back(cl(u/.3))).toFixed(4)+')' } else marca.style.opacity=0;
  pags.forEach(function(p){var on=t>=p.t0-1e-6&&t<p.t1; p.d.classList.toggle('on',on); if(!on) return;
    var kk=Math.min(1,(t-p.t0)/.12); p.d.style.transform='scale('+(.88+.12*ez.out(cl(kk)))+')';
    var n=p.pal.length, passo=(p.t1-p.t0-.1)/n, j=Math.min(n-1,Math.max(0,Math.floor((t-p.t0)/passo))); p.pal.forEach(function(sp,x){sp.classList.toggle('at',x===j)})});
  if(nome&&nome!==atual){ atual=nome; img.src=nome; return img.decode().then(function(){return nome}) }
  return Promise.resolve(nome);
};
window.pronto=vaiPara(+(q.get('t')||0));
'''
HTML = ('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>cena</title><style>' + CSS + '</style><body><div id="palco"><img id="vid" alt=""><div id="borda"></div><div id="tinta"></div>'
        '<div class="cn" id="c1"><p class="c1a">Piscina verde:</p><h2 class="c1b">3 caminhos</h2>'
        '<div class="cam" style="top:650px"><i>1</i><b>Mais cloro</b></div><div class="cam" style="top:836px"><i>2</i><b>Piscineiro</b></div><div class="cam" style="top:1022px"><i>3</i><b>Ordem do rótulo</b></div></div>'
        '<div class="cn" id="c3"><div class="c3t"><i>2</i><b>Piscineiro</b></div><div class="c3p"><b>R$ 100 a R$ 200</b><span>por visita</span></div><p class="c3f">Fonte: Revista Oeste, dez/2025</p></div>'
        '<div class="ia">Cena ilustrativa. Personagem criado por IA.</div><div class="tarja"><b></b></div><div class="marca"><div><i></i><b></b></div></div><div class="leg"></div></div>'
        '<script>var TODAS=' + json.dumps(G, ensure_ascii=False) + ';' + JS + '</script></body></html>')
open(os.path.join(aqui, 'cena.html'), 'w').write(HTML)
print('cena.html', len(HTML), 'bytes;', ', '.join(G))
