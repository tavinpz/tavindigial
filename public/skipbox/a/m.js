// Conta visita e cliques da página, sem cookie. Quem abre o painel de números não é contado neste aparelho.
(function () {
  try { if (localStorage.getItem('skipbox_dono')) return } catch (e) {}
  if (navigator.webdriver) return
  var p = { '/skipbox/more/': 'mais12', '/skipbox/easy/': 'mais4' }[location.pathname.replace(/\/?$/, '/')] || 'venda', s, q = new URLSearchParams(location.search)
  try { s = sessionStorage.getItem('skipbox_s'); if (!s) { s = Math.random().toString(36).slice(2, 12) + Date.now().toString(36); sessionStorage.setItem('skipbox_s', s) } } catch (e) { s = Math.random().toString(36).slice(2, 12) + 'x' + Date.now().toString(36) }
  function ev(t) {
    var b = JSON.stringify({ t: t, p: p, s: s, o: [q.get('utm_source'), q.get('utm_campaign')].filter(Boolean).join(' '), r: document.referrer })
    if (!(navigator.sendBeacon && navigator.sendBeacon('/skipbox/api/e', b))) fetch('/skipbox/api/e', { method: 'POST', body: b, keepalive: true }).catch(function () {})
  }
  function entrou() { if (document.visibilityState === 'visible') { document.removeEventListener('visibilitychange', entrou); ev('visita') } }
  document.addEventListener('visibilitychange', entrou); entrou()
  document.addEventListener('click', function (e) {
    var x = e.target.closest && e.target.closest('a.buy,.pr button,[id^=kiwify-upsell-]'); if (!x || !e.isTrusted) { if (!(x && x.id)) return }
    if (x.matches('a.buy')) ev('comprar')
    else if (x.matches('.pr button')) ev('amostra')
    else if (/^kiwify-upsell-trigger/.test(x.id)) ev('aceitar')
    else if (/^kiwify-upsell-cancel/.test(x.id)) ev('recusar')
  }, true)
  var o = document.getElementById('get')
  if (o && 'IntersectionObserver' in window) { var io = new IntersectionObserver(function (l) { if (l[0].isIntersecting) { io.disconnect(); ev('oferta') } }, { threshold: 0.2 }); io.observe(o) }
})()
