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
    {t:'Informe o tamanho', x:'50%', y:'88%', ms:2700},
    {t:'Siga o passo a passo', ms:4400}
  ];
  var i = 0, timer = null, timer2 = null, ativo = true;
  [].forEach.call(imgs, function(im){ im.loading = 'eager'; });
  pai.classList.add('demo-on');
  var vai = function(){
    var p = passos[i];
    [].forEach.call(imgs, function(im, j){ im.classList.toggle('on', j === i); });
    leg.innerHTML = '<b>' + (i + 1) + '</b>' + p.t;
    bil.classList.toggle('on', i === 2);
    toque.classList.remove('go');
    clearTimeout(timer2);
    if (p.x){ toque.style.setProperty('--x', p.x); toque.style.setProperty('--y', p.y); timer2 = setTimeout(function(){ void toque.offsetWidth; toque.classList.add('go'); }, p.ms - 1050); }
    timer = setTimeout(function(){ i = (i + 1) % passos.length; if (ativo) vai(); }, p.ms);
  };
  vai();
  if ('IntersectionObserver' in window){
    new IntersectionObserver(function(es){ var v = es[0].isIntersecting; if (v && !ativo){ ativo = true; vai(); } else if (!v && ativo){ ativo = false; clearTimeout(timer); clearTimeout(timer2); } }).observe(demo);
  }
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
