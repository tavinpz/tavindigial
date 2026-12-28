#!/usr/bin/env python3
# Gera gancho.html: abertura com o clipe real do Beto + tarja, legenda, congelamento e mergulho.
# Abrir com ?g=<nome>&t=<segundos>. Os quadros do clipe ficam em g/b1/NNN.jpg (24 q/s).
import json, os
from ganchos import G
aqui = os.path.dirname(os.path.abspath(__file__))
CSS = r'''
@font-face{font-family:"Bric";font-weight:600 800;src:url(../v3/f/bric.woff2) format("woff2")}
@font-face{font-family:"Fig";font-weight:400 800;src:url(../v3/f/fig.woff2) format("woff2")}
.ia{position:absolute;left:0;right:0;top:1584px;text-align:center;font:600 27px/1 "Fig",sans-serif;color:rgba(255,255,255,.86);text-shadow:0 2px 8px rgba(3,24,44,.9),0 0 2px rgba(3,24,44,.9);z-index:19}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#000;overflow:hidden}
body{width:1080px;height:1920px;-webkit-font-smoothing:antialiased}
#palco{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#0d1a14}
#vid{position:absolute;left:0;top:0;width:1080px;height:1920px;display:block;will-change:transform}
#borda{position:absolute;inset:0;background:radial-gradient(1250px 1500px at 50% 46%,rgba(0,0,0,0) 52%,rgba(2,14,10,.34) 100%)}
#tinta{position:absolute;inset:0;background:radial-gradient(900px 1300px at 50% 55%,#5E9F3C,#356F2B);opacity:0}
#flash{position:absolute;inset:0;background:#fff;opacity:0}
.tarja{position:absolute;left:0;right:0;top:292px;display:flex;justify-content:center;z-index:20}
.tarja b{display:block;padding:13px 32px 17px;border-radius:22px;background:#FFC83A;color:#062C47;font:800 54px/1 "Bric",sans-serif;letter-spacing:-.02em;white-space:nowrap;box-shadow:0 0 0 6px #fff,0 18px 34px -8px rgba(3,24,44,.55)}
.selo{position:absolute;left:90px;top:520px;width:900px;padding:26px 0 34px;border-radius:34px;background:#E5391F;color:#fff;font:800 68px/1.08 "Bric",sans-serif;letter-spacing:-.02em;text-align:center;box-shadow:0 0 0 8px #fff,0 26px 50px -10px rgba(120,20,10,.6);z-index:21;opacity:0}
.leg{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:50;font-family:"Bric",sans-serif;font-weight:800;font-size:92px;line-height:1.04;letter-spacing:-.02em;text-align:center}
.leg div{position:absolute;left:40px;right:40px;display:none}
.leg div.on{display:block}
.leg span{display:inline-block;padding:0 .11em;color:#fff;text-shadow:0 4px 0 rgba(3,24,44,.55),0 10px 34px rgba(3,24,44,.75);-webkit-text-stroke:10px rgba(3,24,44,.92);paint-order:stroke fill}
.leg span.at{color:#FFC83A}
'''
JS = r'''
var q=new URLSearchParams(location.search), g=TODOS[q.get('g')||'churrasco'];
var ez={lin:function(k){return k},out:function(k){return 1-Math.pow(1-k,3)},'in':function(k){return k*k*k}};
function cl(k){return Math.max(0,Math.min(1,k))}
var img=document.getElementById('vid'), tinta=document.getElementById('tinta'), flash=document.getElementById('flash');
var tarja=document.querySelector('.tarja b'), selo=document.querySelector('.selo'), leg=document.querySelector('.leg'), pags=[], atual=0;
tarja.textContent=g.tarja; var fs=54; while(tarja.scrollWidth>930&&fs>30){fs-=1; tarja.style.fontSize=fs+'px'}
if(g.P===null) selo.remove();
g.leg.forEach(function(p){var d=document.createElement('div'), pal=[]; d.style.top=p[3]+'px';
  p[2].split('|').forEach(function(l,i){ if(i) d.appendChild(document.createElement('br')); l.split(' ').forEach(function(w){var s=document.createElement('span'); s.textContent=w; d.appendChild(s); pal.push(s)})});
  leg.appendChild(d); pags.push({d:d,t0:p[0],t1:p[1],pal:pal})});
window.vaiPara=function(t){
  var s=g.seg[g.seg.length-1], i; for(i=0;i<g.seg.length;i++){ if(t<g.seg[i].t1-1e-6){ s=g.seg[i]; break } }
  var k=cl((t-s.t0)/(s.t1-s.t0)), tau=(s.fr!==undefined)?s.fr:s.a+(s.b-s.a)*k;
  var idx=Math.max(1,Math.min(144,Math.round(tau*24)+1));
  var z=s.z[0]+(s.z[1]-s.z[0])*ez[s.z[2]](k);
  if(s.soco) z*=1+.045*(1-ez.out(cl((t-s.t0)/.16)));
  var m=cl((t-g.merg[0])/(g.merg[1]-g.merg[0]));
  z*=1+2.3*m*m*m;
  img.style.transformOrigin=s.o[0]+'% '+s.o[1]+'%';
  img.style.transform='scale('+z.toFixed(4)+')';
  img.style.filter='contrast(1.05) saturate(1.14)'+(s.frio?' brightness(.9)':'')+(m>0?' blur('+(20*m*m).toFixed(1)+'px)':'');
  tinta.style.opacity=(.62*m*m).toFixed(3);
  flash.style.opacity=(g.P!==null&&t>=g.P-1e-6&&t<g.P+.15)?(.85*(1-(t-g.P)/.15)).toFixed(3):0;
  var von=t<g.tarja_fim-1e-6; tarja.style.opacity=von?1:0; document.querySelector('.ia').style.opacity=von?1:0;
  tarja.style.transform='rotate(-1.5deg) scale('+(1+.09*(1-ez.out(cl(t/.28)))).toFixed(4)+')';
  if(g.P!==null){ var a=g.P+.50, ks=cl((t-a)/.17);
    selo.style.opacity=t<a?0:Math.min(1,(t-a)/.05)*(1-cl((t-(g.C-.12))/.10));
    selo.style.transform='rotate(-2deg) scale('+(1.75-.75*ez.out(ks)).toFixed(4)+')' }
  pags.forEach(function(p){var on=t>=p.t0-1e-6&&t<p.t1; p.d.classList.toggle('on',on); if(!on) return;
    var kk=Math.min(1,(t-p.t0)/.12); p.d.style.transform='scale('+(.88+.12*ez.out(cl(kk)))+')';
    var n=p.pal.length, passo=(p.t1-p.t0-.1)/n, j=Math.min(n-1,Math.max(0,Math.floor((t-p.t0)/passo))); p.pal.forEach(function(sp,x){sp.classList.toggle('at',x===j)})});
  if(idx!==atual){ atual=idx; img.src='g/b1/'+('00'+idx).slice(-3)+'.jpg'; return img.decode().then(function(){return idx}) }
  return Promise.resolve(idx);
};
window.pronto=vaiPara(+(q.get('t')||0));
'''
HTML = ('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>gancho</title><style>' + CSS + '</style><body><div id="palco"><img id="vid" alt="">'
        '<div id="borda"></div><div id="tinta"></div><div class="ia">Cena ilustrativa. Personagem criado por IA.</div><div class="tarja"><b></b></div><div class="selo">Não jogue mais cloro<br>na piscina verde</div><div id="flash"></div><div class="leg"></div></div>'
        '<script>var TODOS=' + json.dumps(G, ensure_ascii=False) + ';' + JS + '</script></body></html>')
open(os.path.join(aqui, 'gancho.html'), 'w').write(HTML)
print('gancho.html', len(HTML), 'bytes;', ', '.join(G))
