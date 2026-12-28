#!/usr/bin/env python3
# Gera comp.html: as partes da edicao que saem daqui (app, graficos, cartao final, storyboard).
# Uso: python3 comp.py  ->  comp.html?c=app|medidas|ordem|fim|story  (&leg=0 tira a legenda)
import json, pathlib
aqui = pathlib.Path(__file__).parent
pos = json.load(open(aqui / 'telas/pos.json'))
S = 860 / 390  # escala da tela do app dentro do celular

def kf(nome, dur, pontos):
    """pontos: [(t, 'css', 'ease opcional')]"""
    out = ['@keyframes %s{' % nome]
    for p in pontos:
        t, css = p[0], p[1]
        ez = (';animation-timing-function:%s' % p[2]) if len(p) > 2 else ''
        out.append('%.3f%%{%s%s}' % (100 * t / dur, css, ez))
    out.append('}')
    return ''.join(out)

def toque(i, x, y, t, dur):
    css = kf('tq%d' % i, dur, [(0, 'opacity:0;transform:scale(.5)'), (max(0, t - .14), 'opacity:0;transform:scale(.5)'),
                               (t, 'opacity:.95;transform:scale(1)'), (t + .1, 'opacity:.9;transform:scale(.86)'),
                               (t + .36, 'opacity:0;transform:scale(1.7)'), (dur, 'opacity:0;transform:scale(1.7)')])
    html = '<i class="tq" style="left:%.1fpx;top:%.1fpx;animation:tq%d %ss linear both"></i>' % (x - 24, y - 24, i, dur)
    return css, html

# ---------- APP (6 s) ----------
D = 6.0
ROL_FORM, ROL_FICHA = 660, 900
EZ = 'cubic-bezier(.2,.8,.2,1)'
css_app = [
    kf('l3', D, [(0, 'transform:translateX(102%)'), (1.05, 'transform:translateX(102%)', EZ), (1.3, 'transform:none'), (D, 'transform:none')]),
    kf('l4', D, [(0, 'transform:translateX(102%)'), (2.45, 'transform:translateX(102%)', EZ), (2.7, 'transform:none'), (D, 'transform:none')]),
    kf('r4', D, [(0, 'transform:none'), (2.85, 'transform:none', 'cubic-bezier(.45,0,.2,1)'), (3.55, 'transform:translateY(-%dpx)' % ROL_FICHA), (D, 'transform:translateY(-%dpx)' % ROL_FICHA)]),
    kf('c1', D, [(0, 'opacity:0'), (1.549, 'opacity:0'), (1.55, 'opacity:1'), (D, 'opacity:1')]),
    kf('c2', D, [(0, 'opacity:0'), (1.799, 'opacity:0'), (1.8, 'opacity:1'), (D, 'opacity:1')]),
    kf('c3', D, [(0, 'opacity:0'), (2.049, 'opacity:0'), (2.05, 'opacity:1'), (D, 'opacity:1')]),
    kf('p1', D, [(0, 'opacity:0;transform:scale(1)'), (3.6, 'opacity:0;transform:scale(1)', 'cubic-bezier(.3,1.5,.5,1)'), (3.85, 'opacity:1;transform:scale(1.07)'), (D, 'opacity:1;transform:scale(1.07)')]),
    kf('p2', D, [(0, 'opacity:0;transform:scale(1)'), (4.15, 'opacity:0;transform:scale(1)', 'cubic-bezier(.3,1.5,.5,1)'), (4.4, 'opacity:1;transform:scale(1.07)'), (D, 'opacity:1;transform:scale(1.07)')]),
    kf('zoom', D, [(0, 'transform:none'), (4.55, 'transform:none', 'cubic-bezier(.3,0,.2,1)'), (5.1, 'transform:scale(1.17)'), (D, 'transform:scale(1.17)')]),
    kf('hom', D, [(0, 'transform:none'), (.62, 'transform:none'), (.72, 'transform:scale(.985)'), (.9, 'transform:none'), (D, 'transform:none')]),
]
tq = []
for i, (x, y, t) in enumerate([
        (pos['verde'][0], pos['verde'][1], .66),
        (pos['comp'][0], pos['comp'][1] - ROL_FORM, 1.5),
        (pos['larg'][0], pos['larg'][1] - ROL_FORM, 1.75),
        (pos['prof1'][0], pos['prof1'][1] - ROL_FORM, 2.0),
        (pos['salvar'][0], pos['salvar'][1] - ROL_FORM, 2.32)]):
    c, h = toque(i, x, y, t, D); css_app.append(c); tq.append(h)
pops = ''
for i, (x, y, w, h) in enumerate(pos['doses'][:2]):
    pops += ('<div class="pop" style="left:%.1fpx;top:%.1fpx;width:%.1fpx;height:%.1fpx;background-position:-%.1fpx -%.1fpx;'
             'animation:p%d %ss linear both"></div>') % (x, y, w, h, x, y, i + 1, D)
APP = '''<section class="cena app" data-c="app" data-dur="6">
 <div class="fone" style="transform-origin:50%% 430px;animation:zoom 6s linear both"><div class="tela">
  <div class="lay" style="animation:hom 6s linear both"><img src="telas/a.png"></div>
  <div class="lay" style="animation:l3 6s linear both"><div style="transform:translateY(-%dpx)">
    <img src="telas/c0.png"><img class="ov" src="telas/c1.png" style="animation:c1 6s linear both"><img class="ov" src="telas/c2.png" style="animation:c2 6s linear both"><img class="ov" src="telas/c3.png" style="animation:c3 6s linear both"></div></div>
  <div class="lay" style="animation:l4 6s linear both"><div style="animation:r4 6s linear both"><img src="telas/d.png">%s</div></div>
  %s
 </div></div>
 <div class="leg" style="top:250px" data-leg='[[0,1.2,"em como|tá a água,"],[1.2,2.4,"fala o|tamanho"],[2.4,3.6,"e recebe|a dose"],[3.6,5.2,"de cada|produto."]]'></div>
</section>''' % (ROL_FORM, pops, ''.join(tq))

# ---------- MEDIDAS (4 s) ----------
D2 = 4.0
COLHER = '''<svg viewBox="0 0 200 200"><path class="mo" d="M36 92 Q92 14 148 92 Z"/><circle class="mo" cx="60" cy="74" r="7"/><circle class="mo" cx="126" cy="72" r="6"/>
<path class="cp" d="M26 90 H158 L146 168 Q144 182 130 182 H54 Q40 182 38 168 Z"/><rect class="cp" x="150" y="92" width="46" height="20" rx="10"/></svg>'''
css_med = [kf('chip', D2, [(0, 'opacity:0;transform:scale(.7)'), (.1, 'opacity:0;transform:scale(.7)', 'cubic-bezier(.3,1.5,.5,1)'), (.32, 'opacity:1;transform:none'), (D2, 'opacity:1;transform:none')])]
col = ''
for i in range(4):
    t = .3 + i * .14
    css_med.append(kf('co%d' % i, D2, [(0, 'opacity:0;transform:translateY(40px) scale(.8)'), (t, 'opacity:0;transform:translateY(40px) scale(.8)', 'cubic-bezier(.3,1.4,.5,1)'), (t + .26, 'opacity:1;transform:none'), (D2, 'opacity:1;transform:none')]))
    if i:
        ta = 2.0 + i * .2
        css_med.append(kf('ap%d' % i, D2, [(0, 'opacity:1;filter:none'), (ta, 'opacity:1;filter:none'), (ta + .3, 'opacity:.3;filter:grayscale(1)'), (D2, 'opacity:.3;filter:grayscale(1)')]))
        css_med.append(kf('ro%d' % i, D2, [(0, 'opacity:0'), (ta + .1, 'opacity:0'), (ta + .35, 'opacity:1'), (D2, 'opacity:1')]))
        col += '<div class="col" style="animation:co%d 4s linear both"><div style="animation:ap%d 4s linear both">%s</div><b class="rot" style="animation:ro%d 4s linear both">parada</b></div>' % (i, i, COLHER, i)
    else:
        css_med.append(kf('an', D2, [(0, 'box-shadow:0 0 0 0 rgba(255,200,58,0)'), (2.9, 'box-shadow:0 0 0 0 rgba(255,200,58,0)'), (3.15, 'box-shadow:0 0 0 8px #FFC83A,0 0 60px 6px rgba(255,200,58,.55)'), (D2, 'box-shadow:0 0 0 8px #FFC83A,0 0 60px 6px rgba(255,200,58,.55)')]))
        css_med.append(kf('ro0', D2, [(0, 'opacity:0'), (2.95, 'opacity:0'), (3.2, 'opacity:1'), (D2, 'opacity:1')]))
        col += '<div class="col" style="animation:co0 4s linear both"><div class="anel" style="animation:an 4s linear both">%s</div><b class="rot sim" style="animation:ro0 4s linear both">trabalha</b></div>' % COLHER
css_med.append(kf('nota', D2, [(0, 'opacity:0'), (3.0, 'opacity:0'), (3.3, 'opacity:1'), (D2, 'opacity:1')]))
MED = '''<section class="cena meia" data-c="medidas" data-dur="4">
 <div class="painel"><span class="chip" style="animation:chip 4s linear both">pH 8,0</span><span class="aolado" style="animation:chip 4s linear both">o cloro perde a força</span>
  <div class="colheres">%s</div>
  <p class="nota" style="animation:nota 4s linear both">Com pH 8,0, só cerca de 25%% do cloro fica ativo.</p></div>
 <div class="vaga"><span>Clipe L2 · Lívia falando</span></div>
 <div class="leg" style="top:880px" data-leg='[[0.1,1.0,"Com o|pH alto,"],[1.0,2.3,"de cada quatro|medidas de cloro,"],[2.3,3.9,"só uma|trabalha."]]'></div>
</section>''' % col

# ---------- ORDEM (4 s) ----------
css_ord = []
linhas = ''
for i, (nome, det, t) in enumerate([('Alcalinidade', '80 a 120 ppm', .9), ('pH', '7,2 a 7,6', 1.6), ('Cloro', 'só agora', 2.6)]):
    cor = '#FFC83A' if i == 2 else '#fff'
    css_ord.append(kf('li%d' % i, D2, [(0, 'background:rgba(255,255,255,.07);color:rgba(255,255,255,.5);transform:none'), (t, 'background:rgba(255,255,255,.07);color:rgba(255,255,255,.5);transform:none', 'cubic-bezier(.3,1.5,.5,1)'),
                                         (t + .22, 'background:%s;color:#062C47;transform:scale(1.03)' % cor), (D2, 'background:%s;color:#062C47;transform:scale(1.03)' % cor)]))
    css_ord.append(kf('nu%d' % i, D2, [(0, 'background:rgba(255,255,255,.14);color:rgba(255,255,255,.6)'), (t, 'background:rgba(255,255,255,.14);color:rgba(255,255,255,.6)'), (t + .2, 'background:#075A96;color:#fff'), (D2, 'background:#075A96;color:#fff')]))
    linhas += '<div class="lin" style="animation:li%d 4s linear both"><i style="animation:nu%d 4s linear both">%d</i><b>%s</b><em>%s</em></div>' % (i, i, i + 1, nome, det)
ORD = '''<section class="cena meia" data-c="ordem" data-dur="4">
 <div class="painel"><span class="chip" style="animation:chip 4s linear both">A Ordem do Ponto</span>
  <div class="linhas">%s</div></div>
 <div class="vaga"><span>Clipe L3 · Lívia falando</span></div>
 <div class="leg" style="top:880px" data-leg='[[0.1,0.9,"A ordem|certa:"],[0.9,1.6,"alcalinidade,"],[1.6,2.5,"pH"],[2.5,3.9,"e só depois|o cloro."]]'></div>
</section>''' % linhas

# ---------- CARTAO FINAL (3 s) ----------
D3 = 3.0
def entra(n, t):
    return kf(n, D3, [(0, 'opacity:0;transform:translateY(34px)'), (t, 'opacity:0;transform:translateY(34px)', EZ), (t + .35, 'opacity:1;transform:none'), (D3, 'opacity:1;transform:none')])
css_fim = [entra('f1', .0), entra('f2', .12), entra('f3', .3), entra('f4', .5), entra('f5', .7),
           kf('f6', D3, [(0, 'transform:translateY(420px)'), (.2, 'transform:translateY(420px)', EZ), (.9, 'transform:none'), (D3, 'transform:none')]),
           kf('seta', D3, [(0, 'opacity:0;transform:none'), (.9, 'opacity:0;transform:none'), (1.1, 'opacity:1;transform:none'), (1.5, 'opacity:1;transform:translateY(22px)'), (1.9, 'opacity:1;transform:none'), (2.3, 'opacity:1;transform:translateY(22px)'), (2.7, 'opacity:1;transform:none'), (D3, 'opacity:1;transform:none')])]
MARCA = '<svg class="mk" viewBox="0 0 64 64"><defs><linearGradient id="mgX" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#18A0E8"/><stop offset="1" stop-color="#075A96"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#mgX)"/><circle cx="46" cy="17" r="6" fill="#FFC83A"/><path d="M10 34q7-7 14 0t14 0 14 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M10 47q7-7 14 0t14 0 14 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/></svg>'
FIM = '''<section class="cena fim" data-c="fim" data-dur="3">
 <div class="mrc" style="animation:f1 3s linear both">%s<b>Piscina no Ponto</b></div>
 <h1 style="animation:f2 3s linear both">Teste grátis<br>da sua piscina</h1>
 <p class="sub" style="animation:f3 3s linear both">Toque em como está a água, informe o tamanho e veja a dose.</p>
 <div class="preco" style="animation:f4 3s linear both">App completo: R$ 17,90</div>
 <p class="mini" style="animation:f5 3s linear both">Pagamento único. Garantia de 7 dias.</p>
 <p class="ia" style="animation:f5 3s linear both">Vídeo com personagens criados por IA.</p>
 <svg class="seta" style="animation:seta 3s linear both" viewBox="0 0 80 80"><path d="M16 22l24 22 24-22M16 44l24 22 24-22" fill="none" stroke="#FFC83A" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div class="fone f2" style="animation:f6 3s linear both"><div class="tela"><div class="lay"><img src="telas/a.png"></div></div></div>
</section>''' % MARCA


# ---------- TRILHA DE LEGENDAS do anuncio de 15 s (fundo transparente) ----------
import json as _j
L_B1 = [[0.05,1.45,"Três dias|jogando cloro."],[1.88,3.00,"Olha a cor|disso aqui."]]
L_L1 = [[4.65,5.80,"Para de|jogar cloro."],[6.25,6.95,"Ele tá aí."],[7.25,8.40,"Só não tá|trabalhando."]]
L_APP = [[8.78,10.75,"Faz o teste grátis|da sua piscina."],[10.95,12.15,"A dose para|os seus litros."]]
L_L5 = [[12.30,13.55,"Tá no link|aqui embaixo."]]
TRILHA = ('<section class="cena trilha" data-c="trilha" data-dur="15.4">'
  '<span class="tagc" data-de="0" data-ate="4.5">Encenação</span>'
  + "<div class=\"leg\" style=\"top:1090px\" data-leg='%s'></div>" % _j.dumps(L_B1 + L_L1 + L_L5, ensure_ascii=False)
  + "<div class=\"leg\" style=\"top:196px\" data-leg='%s'></div>" % _j.dumps(L_APP, ensure_ascii=False)
  + '</section>')

CSS = '''
@font-face{font-family:"Bric";font-weight:600 800;src:url(../v3/f/bric.woff2) format("woff2")}
@font-face{font-family:"Fig";font-weight:400 800;src:url(../v3/f/fig.woff2) format("woff2")}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#000;overflow:hidden}
body{font-family:"Fig",sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
.cena{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;display:none;background:radial-gradient(1200px 900px at 50% 8%,#0B6FB3 0%,#053A66 46%,#04284A 100%)}
.cena.on{display:block}
.fone{position:absolute;left:90px;top:470px;width:900px;height:1700px;border-radius:98px;background:#0A1B28;box-shadow:0 0 0 3px rgba(255,255,255,.16),0 50px 120px rgba(0,16,34,.6)}
.tela{position:absolute;left:20px;top:20px;width:390px;height:760px;transform:scale(%(S).5f);transform-origin:0 0;border-radius:36px;overflow:hidden;background:#EEF5F9}
.lay{position:absolute;inset:0;background:#EEF5F9;will-change:transform}
.lay img{display:block;width:390px}
.lay img.ov{position:absolute;left:0;top:0}
.tq{position:absolute;width:48px;height:48px;border-radius:50%%;background:rgba(6,44,71,.28);box-shadow:0 0 0 3px rgba(255,255,255,.9),0 4px 14px rgba(6,44,71,.35);z-index:9}
.pop{position:absolute;border-radius:14px;background-image:url(telas/d.png);background-size:390px auto;box-shadow:0 0 0 3px #FFC83A,0 14px 34px rgba(6,44,71,.4);transform-origin:50%% 50%%}
.leg{position:absolute;left:0;width:1080px;text-align:center;z-index:20;font-family:"Bric",sans-serif;font-weight:800;font-size:92px;line-height:1.04;letter-spacing:-.02em}
.leg div{position:absolute;left:40px;right:40px;top:0;display:none}
.leg div.on{display:block}
.leg span{display:inline-block;padding:0 .11em;color:#fff;text-shadow:0 4px 0 rgba(3,24,44,.55),0 10px 34px rgba(3,24,44,.75);-webkit-text-stroke:10px rgba(3,24,44,.92);paint-order:stroke fill}
.leg span.at{color:#FFC83A}
.meia .painel{position:absolute;left:0;top:0;width:1080px;height:960px;padding:280px 60px 0;background:radial-gradient(900px 700px at 20%% 10%%,#0B6FB3 0%%,#053A66 55%%,#04284A 100%%)}
.meia .vaga{position:absolute;left:0;top:960px;width:1080px;height:960px;background:linear-gradient(180deg,#5d7684,#2c3d47);display:grid;place-items:center}
.meia .vaga span{font:600 40px "Fig";color:rgba(255,255,255,.75);border:3px dashed rgba(255,255,255,.5);border-radius:28px;padding:26px 40px;margin-top:140px}
.chip{display:inline-block;background:#FFC83A;color:#062C47;font:800 58px "Bric";letter-spacing:-.01em;padding:14px 34px 18px;border-radius:999px;transform-origin:0 50%%}
.aolado{display:inline-block;margin-left:26px;font:600 42px "Fig";color:#CFEBFA;vertical-align:14px}
.colheres{display:flex;gap:26px;margin-top:62px}
.col{flex:1;text-align:center}
.col svg{display:block;width:100%%}
.col .mo{fill:#fff}.col .cp{fill:#7CCBF2}
.col .anel{border-radius:40px}
.rot{display:block;margin-top:14px;font:700 36px "Fig";color:#9CC3DB}
.rot.sim{color:#FFC83A}
.nota{margin-top:34px;font:500 34px "Fig";color:#A9D3EA}
.linhas{margin-top:44px;display:grid;gap:22px}
.lin{display:flex;align-items:center;gap:30px;height:140px;border-radius:40px;padding:0 34px;transform-origin:0 50%%}
.lin i{flex:none;width:88px;height:88px;border-radius:50%%;display:grid;place-items:center;font:800 52px "Bric";font-style:normal}
.lin b{font:800 68px "Bric";letter-spacing:-.02em}
.lin em{margin-left:auto;font:600 38px "Fig";font-style:normal;opacity:.8}
.fim{text-align:center}
.fim .mrc{position:absolute;left:0;right:0;top:290px;display:flex;justify-content:center;align-items:center;gap:24px;font:700 54px "Bric"}
.fim .mk{width:104px;height:104px}
.fim h1{position:absolute;left:40px;right:40px;top:450px;font:800 132px/1 "Bric";letter-spacing:-.035em}
.fim .sub{position:absolute;left:110px;right:110px;top:742px;font:500 44px/1.25 "Fig";color:#CFEBFA}
.fim .preco{position:absolute;left:50%%;top:890px;margin-left:-360px;width:720px;background:#FFC83A;color:#062C47;font:800 60px "Bric";padding:22px 0 28px;border-radius:999px}
.fim .mini{position:absolute;left:0;right:0;top:1030px;font:500 38px "Fig";color:#A9D3EA}
.fim .seta{position:absolute;left:500px;top:1090px;width:80px;height:80px}
.fim .f2{top:1250px}
.fim .ia{position:absolute;left:0;right:0;top:1178px;font:500 28px "Fig";color:#8FBAD3}
.cena.trilha{background:none}
.tagc{position:absolute;left:54px;top:286px;display:none;padding:10px 22px 12px;border-radius:999px;background:rgba(3,24,44,.55);font:600 30px "Fig";color:#fff}
.tagc.on{display:block}
'''.replace('%%','%').replace('%(S).5f','%.5f' % S)

JS = '''
var q=new URLSearchParams(location.search), C=q.get('c')||'app', LEG=q.get('leg')!=='0';
var cena=document.querySelector('[data-c="'+C+'"]'); if(cena) cena.classList.add('on');
document.querySelectorAll('.cena:not(.on)').forEach(function(e){e.remove()});
if(C==='trilha'){document.documentElement.style.background='transparent';document.body.style.background='transparent'}
var legs=[], tags=[].slice.call(document.querySelectorAll('[data-de]'));
document.querySelectorAll('.leg').forEach(function(L){
  if(!LEG){L.remove();return}
  JSON.parse(L.dataset.leg).forEach(function(p){
    var d=document.createElement('div'), pal=[];
    p[2].split('|').forEach(function(lin,i){ if(i) d.appendChild(document.createElement('br'));
      lin.split(' ').forEach(function(w){var s=document.createElement('span'); s.textContent=w; d.appendChild(s); pal.push(s)})});
    L.appendChild(d); legs.push({d:d,t0:p[0],t1:p[1],pal:pal});
  });
});
window.vaiPara=function(t){
  document.getAnimations().forEach(function(a){a.pause();a.currentTime=t*1000});
  tags.forEach(function(e){e.classList.toggle('on',t>=+e.dataset.de&&t<+e.dataset.ate)});
  legs.forEach(function(g){
    var on=t>=g.t0&&t<g.t1; g.d.classList.toggle('on',on); if(!on) return;
    var k=Math.min(1,(t-g.t0)/.12), e=1-Math.pow(1-k,3); g.d.style.transform='scale('+(.88+.12*e)+')';
    var n=g.pal.length, passo=(g.t1-g.t0-.1)/n, i=Math.min(n-1,Math.floor((t-g.t0)/passo));
    g.pal.forEach(function(s,j){s.classList.toggle('at',j===i)});
  });
};
vaiPara(0);
'''
HTML = '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>comp</title><style>' + CSS + ''.join(css_app + css_med + css_ord + css_fim) + '</style><body>' + APP + MED + ORD + FIM + TRILHA + '<script>' + JS + '</script></body></html>'
(aqui / 'comp.html').write_text(HTML, encoding='utf-8')
print('ok', len(HTML))
