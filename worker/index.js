// Contador de visitas dos funis (Grandma Clara e Skip the Box). Sem cookie e sem guardar IP.
import { DurableObject } from 'cloudflare:workers'

// SHA-256 da chave que abre os números. A chave nunca entra aqui: o repositório é público.
const CHAVE_HASH = '50bf6accce1d728f0ee3bcc49a42fc9ec064e27e62771796e40240acb9b2a767'
const TIPOS = new Set(['visita', 'amostra', 'oferta', 'comprar', 'aceitar', 'recusar'])
const PAGINAS = new Set(['venda', 'mais12', 'mais4'])
const ROBO = /bot|crawl|spider|slurp|preview|facebookexternalhit|headless|lighthouse|monitor|curl|python|wget/i

const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' } })
const sha = async (t) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))].map((b) => b.toString(16).padStart(2, '0')).join('')
const limpo = (t, n) => String(t || '').replace(/[^\w.\- ]/g, '').slice(0, n)
const diaSP = (ms) => new Date(ms - 3 * 3600e3).toISOString().slice(0, 10)

function origem(q, ref) {
  if (q) return q
  try {
    const h = new URL(ref).hostname.replace(/^(www|m|l|lm)\./, '')
    return h && !h.endsWith('tavindigital.online') && !h.endsWith('kiwify.com') ? h.slice(0, 40) : 'direto'
  } catch { return 'direto' }
}

export class Contador extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env)
    this.sql = ctx.storage.sql
    this.sql.exec('CREATE TABLE IF NOT EXISTS ev (ts INTEGER, dia TEXT, pessoa TEXT, sessao TEXT, pagina TEXT, tipo TEXT, origem TEXT, pais TEXT, aparelho TEXT)')
    this.sql.exec('CREATE INDEX IF NOT EXISTS ev_dia ON ev (dia, sessao)')
    this.sql.exec('CREATE TABLE IF NOT EXISTS sal (dia TEXT PRIMARY KEY, v TEXT)')
  }

  async gravar(e) {
    const dia = diaSP(e.ts)
    // sal novo a cada dia: dá para contar pessoas no dia, não para seguir alguém depois
    this.sql.exec('DELETE FROM sal WHERE dia < ?', dia)
    this.sql.exec('INSERT OR IGNORE INTO sal VALUES (?, ?)', dia, crypto.randomUUID())
    const sal = this.sql.exec('SELECT v FROM sal WHERE dia = ?', dia).one().v
    const pessoa = (await sha(sal + e.ip + e.ua)).slice(0, 16)
    const n = this.sql.exec('SELECT count(*) n FROM ev WHERE dia = ? AND pessoa = ?', dia, pessoa).one().n
    if (n >= 80) return
    const ja = this.sql.exec('SELECT count(*) n FROM ev WHERE dia = ? AND sessao = ? AND pagina = ? AND tipo = ?', dia, e.sessao, e.pagina, e.tipo).one().n
    if (ja) return
    this.sql.exec('INSERT INTO ev VALUES (?,?,?,?,?,?,?,?,?)', e.ts, dia, pessoa, e.sessao, e.pagina, e.tipo, e.origem, e.pais, e.aparelho)
  }

  async ler(dias) {
    const agora = Date.now()
    const desde = diaSP(agora - (dias - 1) * 864e5)
    // uma linha por visita (sessão), com até onde a pessoa foi
    const s = this.sql.exec(`SELECT sessao, min(ts) ts, min(dia) dia, min(pessoa) pessoa, pais, aparelho,
      coalesce(min(CASE WHEN pagina='venda' AND tipo='visita' THEN origem END), min(origem)) origem,
      max(pagina='venda' AND tipo='visita') entrou, max(tipo='amostra') amostra, max(tipo='oferta') oferta, max(tipo='comprar') comprar,
      max(pagina='mais12' AND tipo='visita') v12, max(pagina='mais12' AND tipo='aceitar') a12,
      max(pagina='mais4' AND tipo='visita') v4, max(pagina='mais4' AND tipo='aceitar') a4
      FROM ev WHERE dia >= ? GROUP BY sessao ORDER BY ts DESC`, desde).toArray()
    const soma = (k) => s.reduce((n, x) => n + (x[k] ? 1 : 0), 0)
    const grupo = (k) => Object.values(s.reduce((o, x) => { const g = (o[x[k]] ||= { nome: x[k], visitas: 0, comprar: 0, depois: 0 }); g.visitas += x.entrou; g.comprar += x.comprar; g.depois += x.v12; return o }, {})).sort((a, b) => b.visitas - a.visitas).slice(0, 12)
    const porDia = []
    for (let i = dias - 1; i >= 0; i--) { const d = diaSP(agora - i * 864e5); const l = s.filter((x) => x.dia === d); porDia.push({ dia: d, visitas: l.filter((x) => x.entrou).length, comprar: l.filter((x) => x.comprar).length }) }
    return {
      dias, agora, pessoas: new Set(s.filter((x) => x.entrou).map((x) => x.dia + x.pessoa)).size,
      visitas: soma('entrou'), amostra: soma('amostra'), oferta: soma('oferta'), comprar: soma('comprar'), v12: soma('v12'), a12: soma('a12'), v4: soma('v4'), a4: soma('a4'),
      porDia, origens: grupo('origem'), paises: grupo('pais'), aparelhos: grupo('aparelho'),
      ultimas: s.slice(0, 40).map(({ sessao, pessoa, ...x }) => x),
    }
  }
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url)
    const funil = /^\/(clara|skipbox)\/api\/(.*)$/.exec(url.pathname)
    if (!funil) return env.ASSETS.fetch(req)
    // cada funil tem o seu próprio contador, separado
    const c = env.CONTADOR.get(env.CONTADOR.idFromName(funil[1])), rota = funil[2]
    try {
      if (rota === 'e' && req.method === 'POST') {
        const ua = req.headers.get('user-agent') || ''
        const de = req.headers.get('origin')
        if (!ua || ROBO.test(ua) || (de && de !== url.origin)) return new Response(null, { status: 204 })
        const txt = await req.text()
        if (txt.length > 900) return new Response(null, { status: 204 })
        const b = JSON.parse(txt)
        if (!TIPOS.has(b.t) || !PAGINAS.has(b.p) || !/^[a-z0-9]{8,24}$/.test(b.s || '')) return new Response(null, { status: 204 })
        await c.gravar({
          ts: Date.now(), ip: req.headers.get('cf-connecting-ip') || '', ua, sessao: b.s, pagina: b.p, tipo: b.t,
          origem: origem(limpo(b.o, 60), b.r), pais: limpo(req.cf?.country, 2) || '??',
          aparelho: /ipad|tablet|android(?!.*mobile)/i.test(ua) ? 'Tablet' : /mobi|iphone/i.test(ua) ? 'Celular' : 'Computador',
        })
        return new Response(null, { status: 204 })
      }
      if (rota === 'numeros' && req.method === 'GET') {
        if ((await sha(req.headers.get('x-chave') || '')) !== CHAVE_HASH) return json({ erro: 'chave' }, 401)
        const d = Number(url.searchParams.get('dias'))
        return json(await c.ler([1, 7, 30].includes(d) ? d : 7))
      }
    } catch (e) { console.error(e); return rota === 'e' ? new Response(null, { status: 204 }) : json({ erro: 'falha' }, 500) }
    return json({ erro: 'nada aqui' }, 404)
  },
}
