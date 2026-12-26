#!/usr/bin/env python3
"""Criativos da Piscina no Ponto: 5 imagens 4:5 e 2 vídeos 9:16, a partir de um HTML só."""
import pathlib, re
aqui = pathlib.Path(__file__).parent
velha = (aqui.parent.parent / 'v2' / 'index.html').read_text(encoding='utf-8')
a = velha.find('Piscina no Ponto</a>'); s = velha.rfind('<svg', 0, a); e = velha.find('</svg>', s) + 6
MARCA = velha[s:e].replace('id="mg"', 'id="mgX"').replace('url(#mg)', 'url(#mgX)')

CSS = r'''
@font-face{font-family:"Bric";font-weight:600 800;src:url(../f/bric.woff2) format("woff2")}
@font-face{font-family:"Fig";font-weight:400 800;src:url(../f/fig.woff2) format("woff2")}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#111}
body{font-family:"Fig",sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
.q{position:relative;width:1080px;height:1350px;overflow:hidden;isolation:isolate;display:none}
.q.v{height:1920px}
body[data-c="s1"] #s1,body[data-c="s2"] #s2,body[data-c="s3"] #s3,body[data-c="s4"] #s4,body[data-c="s5"] #s5,body[data-c="v1"] #v1,body[data-c="v2"] #v2,body[data-c="s6"] #s6{display:block}
.t{font-family:"Bric",sans-serif;font-weight:800;letter-spacing:-.03em;line-height:.98}
/* água */
.azul{position:absolute;inset:0;z-index:-3;background:linear-gradient(180deg,#04335C 0%,#06518C 34%,#0A80C6 68%,#2BB5E7 100%)}
.verde{position:absolute;inset:0;z-index:-2;background:linear-gradient(180deg,#0B3A2A 0%,#1C6638 42%,#6CA43B 100%)}
.luz{position:absolute;inset:-760px;z-index:-1;background:url(../img/luz.webp) 0 0/760px 760px;opacity:.5;mix-blend-mode:soft-light}
.luz2{position:absolute;inset:-760px;z-index:-1;background:url(../img/luz.webp) 200px 90px/1300px 1300px;opacity:.38;mix-blend-mode:soft-light}
.sombra{position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(3,26,48,.55) 0%,rgba(3,26,48,.12) 38%,rgba(3,26,48,0) 60%)}
/* marca */
.m{display:flex;align-items:center;gap:18px;font:700 40px/1 "Fig";letter-spacing:-.01em}
.m svg{width:74px;height:74px;filter:drop-shadow(0 8px 14px rgba(3,26,48,.4))}
.preco{display:inline-flex;align-items:baseline;gap:14px;padding:20px 34px;border-radius:999px;background:linear-gradient(180deg,#FFD866,#FFC83A 50%,#FFB81C);color:#062C47;font:800 44px/1 "Fig";box-shadow:inset 0 2px 0 rgba(255,255,255,.6),0 22px 40px -16px rgba(3,26,48,.7)}
.preco small{font:700 30px/1 "Fig"}
.preco{white-space:nowrap}
/* celular */
.fone{position:relative;width:var(--w);padding:calc(var(--w)*.034);border-radius:calc(var(--w)*.172);background:linear-gradient(140deg,#42525F 0%,#0E161D 26%,#0A1016 72%,#2D3A46 100%);box-shadow:inset 0 0 0 2px rgba(255,255,255,.2),inset 0 0 0 5px #05080B,0 80px 90px -40px rgba(3,26,48,.8)}
.fone img{display:block;width:100%;aspect-ratio:600/1298;border-radius:calc(var(--w)*.14);background:#EEF5F9}
.fone img + img{position:absolute;left:calc(var(--w)*.034);top:calc(var(--w)*.034);width:calc(100% - var(--w)*.068)}
.fone::before{content:"";position:absolute;z-index:2;left:50%;top:calc(var(--w)*.058);width:calc(var(--w)*.29);height:calc(var(--w)*.084);margin-left:calc(var(--w)*-.145);border-radius:999px;background:#04070A}
.bil{position:absolute;z-index:3;padding:26px 34px 28px;border-radius:36px;background:#fff;color:#062C47;box-shadow:0 44px 60px -24px rgba(3,26,48,.7),0 4px 10px rgba(3,26,48,.16)}
.bil small{display:block;font:600 27px/1.2 "Fig";color:#4B6B80}
.bil b{display:block;margin-top:6px;font:800 62px/1 "Bric";letter-spacing:-.02em;color:#075A96;white-space:nowrap}
.bil span{display:block;margin-top:8px;font:500 26px/1.2 "Fig";color:#4B6B80}
.toq{position:absolute;z-index:4;width:calc(var(--w)*.2);height:calc(var(--w)*.2);margin:calc(var(--w)*-.1) 0 0 calc(var(--w)*-.1);border-radius:50%;background:rgba(255,255,255,.5);box-shadow:0 0 0 4px rgba(255,255,255,.95),0 10px 24px rgba(3,26,48,.45);opacity:0}

/* ---------- imagens ---------- */
#s1 .m{position:absolute;left:70px;top:64px}
#s1 h1{position:absolute;left:70px;top:200px;width:940px;font-size:150px}
#s1 p{position:absolute;left:70px;top:694px;width:480px;font:600 46px/1.24 "Fig";color:#EAF7E4}
#s1 .fone{position:absolute;right:40px;top:690px;--w:400px;transform:rotate(5deg)}
#s1 .preco{position:absolute;left:70px;bottom:84px}
#s1 .azulzin{position:absolute;inset:auto 0 0 0;height:44%;z-index:-2;background:linear-gradient(180deg,rgba(10,128,198,0),#0A80C6 60%,#2BB5E7)}

#s2 .m{position:absolute;left:70px;top:64px}
#s2 h1{position:absolute;left:70px;top:176px;width:940px;font-size:108px}
#s2 .cartao{position:absolute;left:70px;right:70px;top:548px;padding:44px 50px 46px;border-radius:52px;background:#fff;color:#062C47;box-shadow:0 60px 80px -40px rgba(3,26,48,.8)}
.md{display:grid;grid-template-columns:1fr auto;align-items:end;gap:16px}
.md + .md{margin-top:34px}
.md .ph{font:800 52px/1 "Bric";letter-spacing:-.01em}
.md .pct{font:800 84px/.9 "Bric";letter-spacing:-.02em}
.md .tb{grid-column:1/-1;height:50px;border-radius:999px;background:#E3EDF3;overflow:hidden}
.md .tb i{display:block;height:100%;border-radius:999px;background:linear-gradient(180deg,#3CC2EE,#0A86CC)}
.md.r .pct{color:#C2371F}
.md.r .tb i{background:linear-gradient(180deg,#8DBB55,#5C9A39)}
.md p{grid-column:1/-1;font:600 34px/1.2 "Fig";color:#4B6B80}
#s2 .pe{position:absolute;left:70px;right:70px;bottom:60px;display:flex;align-items:center;justify-content:space-between;gap:30px}
#s2 .pe p{font:700 37px/1.2 "Fig";max-width:620px}

#s3{background:#EEF5F9;color:#062C47}
#s3 .m{position:absolute;left:70px;top:64px;color:#062C47}
#s3 h1{position:absolute;left:70px;top:186px;width:940px;font-size:102px}
#s3 .rg{position:absolute;left:70px;right:70px;top:530px;display:grid;gap:34px}
.rl{display:grid;grid-template-columns:1fr auto;gap:14px 20px;align-items:baseline}
.rl .n{font:700 40px/1.1 "Fig";color:#4B6B80}
.rl .v{font:800 46px/1 "Fig"}
.rl .b{grid-column:1/-1;height:44px;border-radius:999px;background:#DCE8EF;overflow:hidden}
.rl .b i{display:block;height:100%;border-radius:999px;background:#9FB7C6}
.rl.nos .n{color:#062C47;font-weight:800}
.rl.nos .v{color:#075A96}
.rl.nos .b i{background:linear-gradient(180deg,#FFD866,#FFB81C);min-width:60px}
#s3 .ft{position:absolute;left:70px;right:70px;bottom:70px;display:flex;align-items:flex-end;justify-content:space-between;gap:30px}
#s3 .ft p{font:500 24px/1.3 "Fig";color:#6F8A9B;max-width:520px}

#s4 .m{position:absolute;left:70px;top:64px}
#s4 h1{position:absolute;left:70px;top:186px;width:940px;font-size:108px}
#s4 > p{position:absolute;left:70px;top:446px;width:900px;font:600 46px/1.22 "Fig";color:#E3F3FB}
#s4 .fone{position:absolute;left:290px;top:600px;--w:500px}
#s4 .bil{left:70px;top:860px;transform:rotate(-4deg)}
#s4 .preco{position:absolute;right:60px;bottom:84px}

#s5{background:linear-gradient(180deg,#DDF3FC,#BDE6F8);color:#062C47}
#s5 .m{position:absolute;left:70px;top:64px;color:#062C47}
#s5 h1{position:absolute;left:70px;top:186px;width:940px;font-size:104px}
#s5 > p{position:absolute;left:70px;top:520px;width:560px;font:600 44px/1.24 "Fig";color:#31566D}
#s5 .pis{position:absolute;right:-250px;bottom:-260px;width:820px;height:820px;border-radius:50%;background:#2F9CD8;box-shadow:inset 0 0 0 46px #5FB9EA,inset 0 0 0 58px #3C97CF,0 60px 80px -30px rgba(6,44,71,.5);overflow:hidden;isolation:isolate}
#s5 .pis::before{content:"";position:absolute;inset:58px;border-radius:50%;background:linear-gradient(160deg,#0A86CC,#37BDEB);z-index:-1}
#s5 .pis::after{content:"";position:absolute;inset:58px;border-radius:50%;background:url(../img/luz.webp) 40px 30px/520px 520px;opacity:.75;mix-blend-mode:soft-light}
#s5 ul{position:absolute;z-index:2;left:70px;top:770px;display:grid;gap:18px;list-style:none}
#s5 li{display:inline-flex;justify-self:start;padding:16px 26px;border-radius:999px;background:#fff;font:700 34px/1 "Fig";box-shadow:0 14px 26px -16px rgba(6,44,71,.5)}
#s5 .preco{position:absolute;left:70px;bottom:84px}

#s6 .m{position:absolute;left:70px;top:64px}
#s6 .cx{position:absolute;left:90px;right:90px;top:200px;border-radius:44px;background:#fff;color:#062C47;overflow:hidden;box-shadow:0 50px 70px -36px rgba(3,26,48,.8);text-align:center}
#s6 .cx small{display:block;padding:26px 30px;background:#EEF5F9;font:700 32px/1 "Fig";color:#4B6B80}
#s6 .cx b{display:block;padding:44px 50px 52px;font:800 58px/1.12 "Bric";letter-spacing:-.02em}
#s6 h1{position:absolute;left:70px;right:70px;top:650px;font-size:104px}
#s6 > p{position:absolute;left:70px;top:900px;width:880px;font:600 44px/1.26 "Fig";color:#E3F3FB}
#s6 .preco{position:absolute;left:70px;bottom:150px}
#s6 .peq{position:absolute;left:70px;bottom:84px;top:auto;width:auto;font:700 34px/1 "Fig";color:#DDF1FB}

/* ---------- vídeos ---------- */
.c{position:absolute;left:80px;right:80px;animation:ent .5s var(--i) both,sai .28s var(--o,999s) forwards}
@keyframes ent{from{opacity:0;transform:translateY(46px)}to{opacity:1;transform:none}}
@keyframes sai{from{opacity:1}to{opacity:0;transform:translateY(-30px)}}
@keyframes some{from{opacity:1}to{opacity:0}}
@keyframes surge{from{opacity:0}to{opacity:1}}
@keyframes cresce{from{width:0}to{width:var(--v)}}
@keyframes mare{from{transform:translate3d(0,0,0)}to{transform:translate3d(380px,380px,0)}}
@keyframes toque{0%{opacity:0;transform:scale(1.7)}22%{opacity:1;transform:scale(1)}60%{opacity:1;transform:scale(.8)}100%{opacity:0;transform:scale(1.3)}}
@keyframes pop{0%{opacity:0;transform:rotate(-4deg) translateY(30px) scale(.86)}70%{opacity:1;transform:rotate(-4deg) scale(1.04)}100%{opacity:1;transform:rotate(-4deg)}}
.v .luz{animation:mare var(--dur) linear both}
.v h1{font-size:132px}
.v .leg{font:700 58px/1.16 "Fig";color:#EAF6FC}
.v .md .ph{font-size:66px}
.v .md .pct{font-size:108px}
.v .md .tb{height:62px}
.v .md p{font-size:40px}
.v .md + .md{margin-top:54px}
.v .cartao{padding:60px 58px 64px;border-radius:56px;background:#fff;color:#062C47;box-shadow:0 60px 80px -40px rgba(3,26,48,.8)}
.v .md .tb i{animation:cresce .9s var(--i) cubic-bezier(.2,.8,.2,1) both}
.od{display:grid;gap:26px;list-style:none}
.od li{display:flex;align-items:center;gap:34px;padding:40px 42px;border-radius:46px;background:#fff;color:#062C47;font:800 74px/1 "Bric";letter-spacing:-.02em;box-shadow:0 40px 60px -34px rgba(3,26,48,.8);animation:ent .45s var(--i) both}
.od b{display:grid;place-items:center;flex:none;width:104px;height:104px;border-radius:50%;background:#0A86CC;color:#fff;font:800 44px/1 "Fig"}
.od span{display:block;margin-top:10px;font:600 38px/1.15 "Fig";letter-spacing:0;color:#4B6B80}
.v .fone{--w:560px;margin:0 auto}
.v .fone img + img{animation:surge .4s var(--i) both}
.v .toq{animation:toque .85s var(--i) both}
.v .bil{animation:pop .6s var(--i) both;left:-10px}
.fim{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:44px;text-align:center;animation:ent .6s var(--i) both}
.fim svg{width:220px;height:220px;filter:drop-shadow(0 20px 30px rgba(3,26,48,.45))}
.fim h2{font:800 110px/1 "Bric";letter-spacing:-.03em}
.fim p{font:600 50px/1.2 "Fig";color:#E3F3FB}
.fim .preco{font-size:60px;padding:28px 50px}
.fim .preco small{font-size:40px}
.fim .bt{margin-top:10px;padding:26px 54px;border-radius:999px;border:3px solid rgba(255,255,255,.85);font:800 46px/1 "Fig"}
.passo{display:flex;align-items:center;gap:26px;padding:22px 40px 22px 22px;border-radius:999px;background:rgba(4,40,72,.7);border:2px solid rgba(255,255,255,.3);font:800 52px/1.05 "Fig";width:max-content;max-width:920px;margin:0 auto}
.passo b{display:grid;place-items:center;flex:none;width:84px;height:84px;border-radius:50%;background:#FFC83A;color:#062C47;font:800 46px/1 "Fig"}
'''

def fone(extra=''):
    return '<div class="fone"%s><img src="../img/tela-inicio.webp" alt=""></div>' % extra

HTML = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>criativos</title><style>{CSS}</style></head><body>

<div class="q" id="s1"><div class="verde"></div><div class="azulzin"></div><div class="luz" style="inset:0"></div><div class="luz2" style="inset:0"></div><div class="sombra"></div>
  <div class="m">{MARCA}Piscina no Ponto</div>
  <h1 class="t">Pare de jogar cloro na água verde.</h1>
  <p>Quase nunca é falta de cloro. É o pH tirando a força dele.</p>
  <div class="fone"><img src="../img/tela-inicio.webp" alt=""></div>
  <div class="preco">R$ 17,90 <small>uma vez só</small></div>
</div>

<div class="q" id="s2"><div class="azul"></div><div class="luz" style="inset:0"></div><div class="luz2" style="inset:0"></div><div class="sombra"></div>
  <div class="m">{MARCA}Piscina no Ponto</div>
  <h1 class="t">O cloro está lá. Só não está trabalhando.</h1>
  <div class="cartao">
    <div class="md"><span class="ph">pH 7,4</span><span class="pct">57%</span><div class="tb"><i style="width:57%"></i></div><p>Mais da metade do cloro trabalhando.</p></div>
    <div class="md r"><span class="ph">pH 8,0</span><span class="pct">25%</span><div class="tb"><i style="width:25%"></i></div><p>Só um quarto do cloro trabalhando.</p></div>
  </div>
  <div class="pe"><p>Acerte a ordem: alcalinidade, pH, cloro. O app calcula a dose.</p><div class="preco">R$ 17,90</div></div>
</div>

<div class="q" id="s3">
  <div class="m">{MARCA}Piscina no Ponto</div>
  <h1 class="t">Água verde sai caro. Saber o que fazer custa R$ 17,90.</h1>
  <div class="rg">
    <div class="rl"><span class="n">Piscineiro por mês, no verão</span><span class="v">R$ 350 a R$ 600</span><div class="b"><i style="width:100%"></i></div></div>
    <div class="rl"><span class="n">Uma visita avulsa</span><span class="v">R$ 100 a R$ 200</span><div class="b"><i style="width:33%"></i></div></div>
    <div class="rl"><span class="n">Um frasco de algicida de choque</span><span class="v">R$ 28 a R$ 48</span><div class="b"><i style="width:8%"></i></div></div>
    <div class="rl nos"><span class="n">App Piscina no Ponto</span><span class="v">R$ 17,90, uma vez</span><div class="b"><i style="width:3%"></i></div></div>
  </div>
  <div class="ft"><p>Valores de piscineiro para o verão de 2026 publicados pela Revista Oeste. O app é de consulta, não é serviço de limpeza.</p><div class="preco">Garantia de 7 dias</div></div>
</div>

<div class="q" id="s4"><div class="azul"></div><div class="luz" style="inset:0"></div><div class="luz2" style="inset:0"></div><div class="sombra"></div>
  <div class="m">{MARCA}Piscina no Ponto</div>
  <h1 class="t">Quanto de cloro vai na sua piscina?</h1>
  <p>Você informa o tamanho. O app faz a conta e mostra a ordem.</p>
  <div class="fone"><img src="../img/tela-passos.webp" alt=""></div>
  <div class="bil"><small>Cloro para a sua piscina</small><b>320 a 450 g</b><span>calculado para 31.850 litros</span></div>
  <div class="preco">R$ 17,90 <small>uma vez só</small></div>
</div>

<div class="q" id="s5">
  <div class="m">{MARCA}Piscina no Ponto</div>
  <h1 class="t">Piscina de plástico sem trocar a água toda semana.</h1>
  <p>7 hábitos simples e a dose certa de cloro para o tamanho dela.</p>
  <ul><li>Capa quando não usar</li><li>Bacia com água na entrada</li><li>Cloro dia sim, dia não</li></ul>
  <div class="pis"></div>
  <div class="preco">R$ 17,90 <small>uma vez só</small></div>
</div>

<div class="q" id="s6"><div class="azul"></div><div class="luz" style="inset:0"></div><div class="luz2" style="inset:0"></div><div class="sombra"></div>
  <div class="m">{MARCA}Piscina no Ponto</div>
  <div class="cx"><small>Pergunta de quem tem piscina</small><b>Joguei cloro e a água continua verde. O que eu faço?</b></div>
  <h1 class="t">Pare o cloro. Meça o pH antes.</h1>
  <p>Com pH 8,0, só um quarto do cloro trabalha. A ordem é alcalinidade, pH e cloro.</p>
  <div class="preco">Teste grátis a dose da sua piscina</div>
  <p class="peq">App completo: R$ 17,90, uma vez só</p>
</div>

<div class="q v" id="v1" style="--dur:15s"><div class="azul"></div><div class="verde" style="animation:some 1.6s 10.6s both"></div><div class="luz"></div><div class="luz2" style="inset:0"></div><div class="sombra"></div>
  <div class="c" style="top:520px;--i:.15s;--o:2.5s"><h1 class="t" style="font-size:168px">Pare de jogar cloro na água verde.</h1></div>
  <div class="c" style="top:400px;--i:2.8s;--o:6.2s"><h1 class="t">O cloro está lá. Só não está trabalhando.</h1>
    <div class="cartao" style="margin-top:70px">
      <div class="md"><span class="ph">pH 7,4</span><span class="pct" data-n="57" data-t="3.2">0%</span><div class="tb"><i style="--v:57%;--i:3.2s"></i></div><p>Mais da metade do cloro trabalhando.</p></div>
      <div class="md r"><span class="ph">pH 8,0</span><span class="pct" data-n="25" data-t="3.9">0%</span><div class="tb"><i style="--v:25%;--i:3.9s"></i></div><p>Só um quarto do cloro trabalhando.</p></div>
    </div></div>
  <div class="c" style="top:420px;--i:6.5s;--o:9.1s"><h1 class="t">A ordem que faz o cloro render</h1>
    <ol class="od" style="margin-top:70px">
      <li style="--i:6.9s"><b>1</b><div>Alcalinidade<span>segura o pH no lugar</span></div></li>
      <li style="--i:7.4s"><b>2</b><div>pH<span>com ele certo, o cloro trabalha</span></div></li>
      <li style="--i:7.9s"><b>3</b><div>Cloro<span>na dose do tamanho da piscina</span></div></li>
    </ol></div>
  <div class="c" style="top:300px;--i:9.4s;--o:12.6s"><p class="leg" style="text-align:center">O app faz a conta para os litros da sua piscina</p>
    <div style="position:relative;width:560px;margin:56px auto 0">
      <div class="fone"><img src="../img/tela-inicio.webp" alt=""><img src="../img/tela-piscina.webp" alt="" style="--i:10.4s"><img src="../img/tela-passos.webp" alt="" style="--i:11.2s"></div>
      <i class="toq" style="left:27%;top:35%;--i:9.8s;--w:560px"></i><i class="toq" style="left:50%;top:88%;--i:10.75s;--w:560px"></i>
      <div class="bil" style="top:640px;--i:11.5s"><small>Cloro para a sua piscina</small><b>320 a 450 g</b><span>calculado para 31.850 litros</span></div>
    </div></div>
  <div class="fim" style="--i:12.9s">{MARCA}<h2>Piscina no Ponto</h2><p>Faça o teste grátis da sua piscina</p><div class="preco">App completo: R$ 17,90</div><p style="font-size:42px">Pagamento único. Garantia de 7 dias.</p></div>
</div>

<div class="q v" id="v2" style="--dur:11s"><div class="azul"></div><div class="luz"></div><div class="luz2" style="inset:0"></div><div class="sombra"></div>
  <div class="c" style="top:250px;--i:.1s;--o:8.5s"><h1 class="t" style="font-size:100px;text-align:center">Água verde? Três toques e você sabe o que fazer.</h1></div>
  <div class="c" style="top:790px;--i:.3s;--o:8.5s">
    <div style="position:relative;width:560px;margin:0 auto">
      <div class="fone"><img src="../img/tela-inicio.webp" alt=""><img src="../img/tela-piscina.webp" alt="" style="--i:3.2s"><img src="../img/tela-passos.webp" alt="" style="--i:5.9s"></div>
      <i class="toq" style="left:27%;top:35%;--i:2.2s;--w:560px"></i><i class="toq" style="left:50%;top:89%;--i:4.9s;--w:560px"></i>
      <div class="bil" style="top:470px;--i:6.4s"><small>Cloro para a sua piscina</small><b>320 a 450 g</b><span>calculado para 31.850 litros</span></div>
    </div></div>
  <div class="c" style="top:625px;--i:.5s;--o:3.1s"><p class="passo"><b>1</b>Toque em como está a água</p></div>
  <div class="c" style="top:625px;--i:3.25s;--o:5.8s"><p class="passo"><b>2</b>Informe o tamanho</p></div>
  <div class="c" style="top:625px;--i:5.95s;--o:8.5s"><p class="passo"><b>3</b>Siga o passo a passo</p></div>
  <div class="fim" style="--i:8.8s">{MARCA}<h2>Piscina no Ponto</h2><p>Faça o teste grátis da sua piscina</p><div class="preco">App completo: R$ 17,90</div><p style="font-size:42px">Pagamento único. Garantia de 7 dias.</p></div>
</div>

<script>
var q = new URLSearchParams(location.search); document.body.dataset.c = q.get('c') || 's1';
window.vaiPara = function(t){{
  document.getAnimations().forEach(function(a){{ a.pause(); a.currentTime = t * 1000; }});
  document.querySelectorAll('[data-n]').forEach(function(el){{ var p = Math.max(0, Math.min(1, (t - +el.dataset.t) / .9)); el.textContent = Math.round(+el.dataset.n * (1 - Math.pow(1 - p, 3))) + '%'; }});
}};
</script></body></html>'''
i = 0
while 'id="mgX"' in HTML:
    i += 1
    HTML = HTML.replace('id="mgX"', 'id="mg%d"' % i, 1).replace('url(#mgX)', 'url(#mg%d)' % i, 1)
(aqui / 'criativos.html').write_text(HTML, encoding='utf-8')
print('ok', len(HTML))
