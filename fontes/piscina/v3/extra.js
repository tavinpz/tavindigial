(function(){
'use strict';
var d = document;
function $(id){ return d.getElementById(id); }
function todos(sel){ return [].slice.call(d.querySelectorAll(sel)); }
var reduz = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
function evento(nome, dados){ try{ if (window.fbq) fbq('trackCustom', nome, dados||{}); }catch(e){} }

/* ---- números que sobem quando o bloco entra na tela ---- */
function conta(raiz){
  if (reduz) return;
  [].forEach.call(raiz.querySelectorAll('[data-n]'), function(el){
    var alvo = +el.getAttribute('data-n'), t0 = null;
    function f(t){ if (!t0) t0 = t; var p = Math.min(1, (t - t0) / 1100); el.textContent = Math.round(alvo * (1 - Math.pow(1 - p, 3))) + '%'; if (p < 1) requestAnimationFrame(f); }
    requestAnimationFrame(f);
  });
}
if ('IntersectionObserver' in window){
  var io = new IntersectionObserver(function(es){ es.forEach(function(en){ if (en.isIntersecting){ en.target.classList.add('vis'); conta(en.target); io.unobserve(en.target); } }); }, {threshold:.35});
  todos('[data-vis]').forEach(function(el){ io.observe(el); });
  /* a barra fixa some onde já existe botão de compra na tela */
  var zonas = todos('[data-sem-fixo]');
  var io2 = new IntersectionObserver(function(es){ es.forEach(function(en){ en.target._v = en.isIntersecting; }); d.body.classList.toggle('sem-fixo', zonas.some(function(z){ return z._v; })); });
  zonas.forEach(function(z){ io2.observe(z); });
  /* marca no pixel quem chegou aos planos */
  var pl = $('planos'), viu = false;
  if (pl){ var io3 = new IntersectionObserver(function(es){ if (es[0].isIntersecting && !viu){ viu = true; evento('ViuPlanos'); io3.disconnect(); } }, {threshold:.25}); io3.observe(pl); }
} else {
  todos('[data-vis]').forEach(function(el){ el.classList.add('vis'); });
}

/* ---- demonstração no celular do topo: três telas em sequência ---- */
var demo = $('demo');
if (demo && !reduz){
  var imgs = demo.querySelectorAll('img'), toque = demo.querySelector('.toque'), leg = $('demo-leg'), bil = d.querySelector('.bilhete'), pai = demo.parentNode;
  var passos = [
    {t:'Toque em como está a água', x:'27%', y:'35%', ms:2700},
    {t:'Informe o tamanho', x:'50%', y:'88%', ms:2900, b:['Sua piscina', '31.850 litros', 'pelas medidas que você digitou'], bm:900},
    {t:'Siga o passo a passo', ms:4400, b:['Cloro para a sua piscina', '320 a 450 g', 'calculado para 31.850 litros'], bm:450}
  ];
  var i = 0, timer = null, timer2 = null, timer3 = null, ativo = true;
  [].forEach.call(imgs, function(im){ im.loading = 'eager'; });
  pai.classList.add('demo-on');
  var vai = function(){
    var p = passos[i];
    [].forEach.call(imgs, function(im, j){ im.classList.toggle('on', j === i); });
    leg.innerHTML = '<b>' + (i + 1) + '</b>' + p.t;
    clearTimeout(timer3); bil.classList.remove('on');
    if (p.b) timer3 = setTimeout(function(){ bil.innerHTML = '<small>' + p.b[0] + '</small><b>' + p.b[1] + '</b><span>' + p.b[2] + '</span>'; bil.classList.add('on'); }, p.bm);
    toque.classList.remove('go');
    clearTimeout(timer2);
    if (p.x){ toque.style.setProperty('--x', p.x); toque.style.setProperty('--y', p.y); timer2 = setTimeout(function(){ void toque.offsetWidth; toque.classList.add('go'); }, p.ms - 1050); }
    timer = setTimeout(function(){ i = (i + 1) % passos.length; if (ativo) vai(); }, p.ms);
  };
  vai();
  if ('IntersectionObserver' in window){
    new IntersectionObserver(function(es){ var v = es[0].isIntersecting; if (v && !ativo){ ativo = true; vai(); } else if (!v && ativo){ ativo = false; clearTimeout(timer); clearTimeout(timer2); clearTimeout(timer3); } }).observe(demo);
  }
}

/* ---- barra fixa em três tempos: conhecer o app, ver o preço, comprar ---- */
var fx = $('fixo'), rec = $('recebe'), pls = $('planos');
if (fx && rec && pls && 'IntersectionObserver' in window){
  var fxB = fx.querySelector('b'), fxS = fx.querySelector('small'), fxA = fx.querySelector('a'), tempo = 0;
  var TEMPOS = [null,
    ['Piscina no Ponto', 'dose certa, na ordem certa', 'Ver planos', '#planos'],
    ['R$ 17,90', 'pagamento único', 'Quero o app', '#escolha']];
  var poe = function(n){ if (n <= tempo) return; tempo = n; var t = TEMPOS[n]; fxB.textContent = t[0]; fxS.textContent = t[1]; fxA.textContent = t[2]; fxA.setAttribute('href', t[3]); fx.setAttribute('data-tempo', n); };
  new IntersectionObserver(function(es){ var e = es[es.length - 1]; if (e.isIntersecting || e.boundingClientRect.top < 0) poe(1); }, {rootMargin:'0px 0px -45% 0px'}).observe(rec);
  new IntersectionObserver(function(es){ var e = es[es.length - 1]; if (e.intersectionRatio >= .2 || e.boundingClientRect.top < 0) poe(2); }, {threshold:[0, .2]}).observe(pls);
}

/* ---- bolhas na água: criadas aqui para não pesar o HTML ---- */
if (!reduz){
  todos('.bolhas').forEach(function(c){
    var n = +c.getAttribute('data-n') || 10, h = c.offsetHeight + 70, f = d.createDocumentFragment();
    for (var k = 0; k < n; k++){
      var b = d.createElement('i');
      b.style.cssText = '--x:' + (2 + Math.random() * 95).toFixed(1) + '%;--s:' + (6 + Math.random() * 20).toFixed(0) + 'px;--d:' + (8 + Math.random() * 9).toFixed(1) + 's;--a:-' + (Math.random() * 16).toFixed(1) + 's;--dx:' + (Math.random() * 70 - 35).toFixed(0) + 'px;--y:-' + h + 'px';
      f.appendChild(b);
    }
    c.appendChild(f);
    if ('IntersectionObserver' in window) new IntersectionObserver(function(es){ c.classList.toggle('parada', !es[es.length - 1].isIntersecting); }).observe(c);
  });
}

/* ---- blocos entram suaves quando chegam na tela (sem JS, tudo já aparece) ---- */
if (!reduz && 'IntersectionObserver' in window){
  var io4 = new IntersectionObserver(function(es){ es.forEach(function(en){ if (en.isIntersecting || en.boundingClientRect.top < 0){ en.target.classList.add('ok'); io4.unobserve(en.target); } }); }, {rootMargin:'0px 0px -4% 0px'});
  todos('main h2, main .sub, .pares > li, .galeria > li, #recebe .item, .cartoes > .plano, .garantia, .opcoes > li, .caminhos > li, .caixa').forEach(function(el){ el.classList.add('rv'); io4.observe(el); });
}

/* ---- prazo de verdade: dias até a virada, pela data do aparelho ---- */
var v = $('virada');
if (v){
  var hoje = new Date(), mes = hoje.getMonth(), dia = hoje.getDate(), txt = '';
  if (mes === 11){
    var faltam = 31 - dia;
    if (faltam >= 3) txt = 'Faltam ' + faltam + ' dias para a virada. Água muito verde pode levar dois ou três dias para voltar: começando hoje, dá tempo.';
    else if (faltam >= 1) txt = (faltam === 1 ? 'Falta 1 dia' : 'Faltam 2 dias') + ' para a virada. Comece hoje e entre no ano com a água em tratamento, não parada no verde.';
    else txt = 'O verão está só começando. Cada fim de semana de água verde é um fim de semana a menos de piscina.';
  } else if (mes <= 2){
    txt = 'O verão vai até março. Cada fim de semana de água verde é um fim de semana a menos de piscina.';
  }
  if (txt){ v.textContent = txt; v.hidden = false; }
}
})();

/* ---- v4: faixa em movimento e trilho das 13 situações ---- */
(function(){
  var f = document.querySelector('.faixa ul');
  if (f && !(window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches)){
    [].slice.call(f.children).forEach(function(li){ var c = li.cloneNode(true); c.setAttribute('aria-hidden', 'true'); f.appendChild(c); });
    f.classList.add('dup'); f.parentNode.style.overflow = 'hidden';
  }
  var t = document.getElementById('fichas'), b = document.querySelector('.passo-f i');
  if (t && b){ t.addEventListener('scroll', function(){ var m = t.scrollWidth - t.clientWidth; b.style.setProperty('--p', m > 0 ? (t.scrollLeft / m).toFixed(3) : 0); }, {passive:true}); }
})();

/* antes e depois: o botão escolhe a água no teste grátis e leva até ele */
document.querySelectorAll('.par-ver').forEach(function (b) {
  b.addEventListener('click', function () {
    var alvo = document.querySelector('#aguas button[data-a="' + b.dataset.agua + '"]');
    if (alvo) alvo.click();
    var t = document.getElementById('teste');
    if (t) t.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
  });
});

/* ---- relatos: prints reais de quem usou o app ----
   Só entra print verdadeiro, com a autorização de quem mandou.
   Com a lista vazia o bloco e o atalho do topo ficam escondidos.
   Modelo de item: {img:'img/relatos/01.webp', w:575, h:1242, nome:'Primeiro nome', ctx:'Piscina de 35 mil litros'} */
var RELATOS = [];
(function(){
  var L = RELATOS, d = document;
  var sec = d.getElementById('relatos'), ul = d.getElementById('relatos-l');
  if (!L.length || !sec || !ul) return;
  var zoom = d.createElement('dialog'), zi = d.createElement('img'), zb = d.createElement('button');
  zoom.className = 'rel-zoom'; zb.type = 'button'; zb.textContent = 'Fechar'; zi.alt = '';
  zoom.appendChild(zi); zoom.appendChild(zb); d.body.appendChild(zoom);
  zoom.addEventListener('click', function(){ if (zoom.open) zoom.close(); });
  L.forEach(function(r, i){
    var li = d.createElement('li'), b = d.createElement('button'), im = d.createElement('img');
    b.type = 'button'; b.className = 'rel-b';
    b.setAttribute('aria-label', 'Ampliar o print de ' + (r.nome || 'cliente'));
    im.src = r.img; im.loading = 'lazy'; im.decoding = 'async';
    if (r.w && r.h){ im.width = r.w; im.height = r.h; }
    im.alt = 'Print de conversa: relato de ' + (r.nome || 'cliente') + (r.ctx ? ', ' + r.ctx : '');
    b.appendChild(im); li.appendChild(b);
    if (r.nome){ var n = d.createElement('b'); n.textContent = r.nome; li.appendChild(n); }
    if (r.ctx){ var c = d.createElement('span'); c.textContent = r.ctx; li.appendChild(c); }
    b.addEventListener('click', function(){
      if (!zoom.showModal){ window.open(r.img, '_blank'); return; }
      zi.src = r.img; zi.alt = im.alt; zoom.showModal();
      try{ if (window.fbq) fbq('trackCustom', 'AbriuRelato', {n: i + 1}); }catch(e){}
    });
    ul.appendChild(li);
  });
  sec.hidden = false;
  var topo = d.getElementById('rel-topo'), pilha = d.getElementById('rel-pilha'), tt = d.getElementById('rel-topo-t'), nota = d.getElementById('nota-il');
  if (topo && pilha && tt){
    L.slice(0, 3).forEach(function(r){ var m = d.createElement('img'); m.src = r.img; m.alt = ''; m.loading = 'lazy'; pilha.appendChild(m); });
    tt.textContent = L.length === 1 ? '1 relato de quem já usou' : L.length + ' relatos de quem já usou';
    topo.hidden = false;
  }
  if (nota) nota.textContent = 'As fotos acima são ilustrativas, feitas por IA para mostrar cada situação. Os relatos de quem usou o app estão nos prints mais abaixo.';
})();
