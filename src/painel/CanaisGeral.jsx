import { useCallback, useEffect, useMemo, useState } from 'react'
import { supabase } from '../lib/supabase'
import { usePainel } from './Painel'

// Central dos canais: como cada canal está, o que fazer hoje e o que está acontecendo, sem abrir um por um.
const num = (n) => (n == null ? '—' : n >= 1e6 ? `${(n / 1e6).toFixed(1).replace('.', ',')} mi` : n >= 1e3 ? `${(n / 1e3).toFixed(1).replace('.', ',')} mil` : String(n))
const fmt = (d, o) => (d ? new Date(d).toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo', ...o }) : '—')
const dataHora = (d) => fmt(d, { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' })
const diaMes = (d) => fmt(d, { day: '2-digit', month: '2-digit' })
function atras(d) {
  if (!d) return '—'
  const m = Math.round((Date.now() - new Date(d)) / 60000)
  if (m < 60) return `há ${Math.max(1, m)} min`
  if (m < 1440) return `há ${Math.round(m / 60)} h`
  return `há ${Math.round(m / 1440)} d`
}

const P = {
  olho: 'M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z',
  check: 'M9 11l3 3L22 4M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11',
  alerta: 'M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0zM12 9v4M12 17h.01',
  fila: 'M3 4h18v4H3zM3 10h18v4H3zM3 16h18v4H3z',
  filme: 'M4 4h16v16H4zM4 9h16M9 4l2 5M15 4l2 5',
  imagem: 'M4 4h16v16H4zM8.5 10a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3zM20 15l-5-5L5 20',
  enviar: 'M12 16V4M7 9l5-5 5 5M4 20h16',
  relogio: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7v5l3 2',
  barras: 'M4 20V10M10 20V4M16 20v-7M22 20H2',
  radar: 'M12 12m-9 0a9 9 0 1 0 18 0 9 9 0 1 0-18 0M12 12m-5 0a5 5 0 1 0 10 0 5 5 0 1 0-10 0M12 12l6-6',
  raio: 'M13 2 3 14h9l-1 8 10-12h-9z',
  atual: 'M21 12a9 9 0 1 1-3-6.7L21 8M21 3v5h-5',
  luz: 'M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z',
  foguete: 'M4.5 16.5c-1.5 1.3-2 5-2 5s3.7-.5 5-2c.7-.8.7-2.1-.1-2.9a2.2 2.2 0 0 0-2.9-.1zM12 15l-3-3a22 22 0 0 1 2-3.9A12.9 12.9 0 0 1 22 2c0 2.7-.8 7.5-6 11a22.4 22.4 0 0 1-4 2z',
}
const Ico = ({ d, cls = '' }) => <svg viewBox="0 0 24 24" className={`cc-ico ${cls}`} aria-hidden="true"><path d={d} /></svg>

const TAREFA = {
  produzir: { ico: P.filme, cor: 't-roxo' },
  capa: { ico: P.imagem, cor: 't-amarelo' },
  publicar: { ico: P.enviar, cor: 't-azul' },
}
const ATV = { 'produção': P.filme, 'decisão': P.check, 'análise': P.barras, capa: P.imagem, 'publicação': P.enviar, erro: P.alerta, estouro: P.foguete, tarefa: P.check, agenda: P.relogio }

function Logo({ c }) {
  if (c?.logo) return <img className="cc-logo" src={c.logo} alt="" />
  return <span className="cc-logo" style={{ background: c?.cor || '#B9AFC2' }}>{(c?.nome || 'E').slice(0, 1)}</span>
}

function Spark({ serie, cor }) {
  const v = (serie || []).map((x) => Math.max(0, x.v || 0))
  if (v.length < 2) return <svg className="cc-spark" viewBox="0 0 110 34" />
  const max = Math.max(...v, 1)
  const pts = v.map((y, i) => `${(i / (v.length - 1)) * 106 + 2},${32 - (y / max) * 28}`).join(' ')
  return (
    <svg className="cc-spark" viewBox="0 0 110 34" aria-hidden="true">
      <polyline points={`2,32 ${pts} 108,32`} fill={cor} opacity=".12" stroke="none" />
      <polyline points={pts} fill="none" stroke={cor} strokeWidth="2" strokeLinejoin="round" strokeLinecap="round" />
    </svg>
  )
}

// texto pronto para colar num chat do Claude: ele faz a tarefa e marca como feita no painel
function promptClaude(c, ts) {
  const linhas = ts.filter((t) => !t.feito).map((t) => `- ${t.texto.split(' — ')[0]} · ${t.detalhe}`).join('\n')
  const tipos = [...new Set(ts.filter((t) => !t.feito).map((t) => t.tipo))]
  return `Tarefa do painel (Central dos canais) — ${c.nome} (canal \`${c.id}\`):
${linhas}

Antes: leia as últimas atividades (select em, canal, tipo, texto from ecoom_atividade order by em desc limit 30;), o doc 74 (como subir no painel) e os docs do canal.
Faça a tarefa completa. Quando terminar e conferir que está no painel, marque como feita:
${tipos.map((t) => `select * from ecoom_concluir('${c.id}', '${t}', '<o que foi feito, 1 frase>');`).join('\n')}`
}

function PedirClaude({ c, ts, avisar }) {
  if (!ts.some((t) => !t.feito)) return null
  async function copiar(e) {
    e.stopPropagation()
    try { await navigator.clipboard.writeText(promptClaude(c, ts)); avisar('Copiado. Cole num chat do Claude ✓') } catch { avisar('Não consegui copiar') }
  }
  return (
    <button type="button" className="cc-pedir" onClick={copiar} title="Copia o pedido pronto para colar num chat do Claude">
      <Ico d="M8 4h10a2 2 0 0 1 2 2v12M16 8H6a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V10a2 2 0 0 0-2-2z" />Pedir ao Claude
    </button>
  )
}

function Chips({ ts, marcar }) {
  if (!ts.length) return null
  return (
    <div className="cc-chips" onClick={(e) => e.stopPropagation()}>
      {ts.map((t) => {
        const tp = TAREFA[t.tipo] || TAREFA.produzir
        return (
          <button key={t.chave} type="button" className={`cc-chip ${tp.cor} ${t.feito ? 'feito' : ''}`} title={`${t.detalhe} · clique para marcar como feita`} onClick={() => marcar(t)}>
            <Ico d={t.feito ? P.check : tp.ico} />{t.texto.split(' — ')[0].replace('Trocar capa/título', 'Trocar capa')}
          </button>
        )
      })}
    </div>
  )
}

// saúde do canal: o que olhar primeiro
function saude(c, tarefas) {
  const capa = tarefas.some((t) => t.canal === c.id && t.tipo === 'capa' && !t.feito)
  const noAr = c.postados > 0 || c.total > 0 || c.ultimo_post
  // mesma regra do aviso: Shorts avisa com 3 ou menos na fila, longos com 2 ou menos
  const acabando = c.fila > 0 && c.fila <= (c.fila_limite ?? 2) && c.fila < (c.fila_alvo ?? 3)
  if (!c.fila && !noAr) return { txt: 'Não começou', cls: 't-vermelho', cor: '#B42318', ordem: 0 }
  if (!c.fila) return { txt: 'Fila vazia', cls: 't-vermelho', cor: '#B42318', ordem: 0 }
  if (acabando || capa) return { txt: capa ? 'Capa fraca' : 'Fila acabando', cls: 't-amarelo', cor: '#D99A00', ordem: 1 }
  if (c.g24 > 0) return { txt: 'Crescendo', cls: 't-verde', cor: '#18794E', ordem: 2 }
  return { txt: 'Parado', cls: 't-amarelo', cor: '#D99A00', ordem: 1 }
}

// ideias de melhoria a partir dos números do canal
function dicas(c) {
  const out = []
  const media = c.postados ? c.total / c.postados : 0
  if (c.top_views && media && c.top_views >= 2 * media) out.push(`"${c.top_titulo}" fez ${Math.round(c.top_views / media)}x a média do canal: repetir o molde (assunto, gancho e capa).`)
  if (c.postados > 0 && c.g24 === 0) out.push('Sem views em 24 h: conferir no Studio se o YouTube ainda está mostrando (impressões).')
  if (c.ultimo_post && c.fila > 0 && (Date.now() - new Date(c.ultimo_post)) / 86400000 > 3) out.push('Tem fila mas o último post foi há mais de 3 dias: conferir se o agendamento está saindo.')
  if (c.tipo === 'longo' && c.postados > 0 && c.postados < 3) out.push('Ainda são poucos vídeos: validar com 3 a 5 antes de mudar o formato.')
  if (c.tipo !== 'longo' && c.postados >= 10 && media && media < 300) out.push('Média abaixo de 300 por vídeo: o começo está perdendo gente. Rosto grande no 1º quadro e título igual à 1ª frase.')
  if (!c.postados && c.fila) out.push('Fila pronta e nenhum post ainda: publicar o primeiro.')
  return out.slice(0, 2)
}

function parseRadar(txt) {
  if (!txt) return []
  return txt.split('\n• ').slice(1).map((b) => {
    const [l1 = '', l2 = '', l3 = ''] = b.split('\n').map((s) => s.trim())
    const m = l2.match(/^(.*) — ([\d.,]+ ?(?:mi|mil)?)$/)
    return { canal: l1, titulo: m ? m[1] : l2, views: m ? m[2] : '', url: l3 ? `https://${l3}` : null }
  })
}

// Ranking único por canal + rede: cada perfil do Instagram, YouTube e TikTok vira uma linha,
// para ver qual plataforma está puxando as views. TikTok só entrega curtidas (o perfil público não mostra views).
const REDES = { youtube: ['YouTube', '#E02424'], instagram: ['Instagram', '#D62F8C'], tiktok: ['TikTok', '#1D1622'] }

export function RankingRedes({ canais, redes, irPara }) {
  const [por, setPor] = useState('g24')
  const [tudo, setTudo] = useState(false)
  const porId = Object.fromEntries(canais.map((c) => [c.id, c]))
  const linhas = redes.filter((r) => porId[r.canal] && REDES[r.rede]).map((r) => {
    const tt = r.rede === 'tiktok'
    return { ...r, c: porId[r.canal], tt, g24: tt ? (r.curtidas_hoje || 0) : (r.views_hoje || 0), total: r.total_atual || 0 }
  })
  if (!linhas.length) return null
  const views = linhas.filter((l) => !l.tt).sort((a, b) => b[por] - a[por] || b.total - a.total)
  const curtidas = linhas.filter((l) => l.tt).sort((a, b) => b[por] - a[por])
  const max = Math.max(1, ...views.map((l) => l[por]))
  const soma = views.reduce((s, l) => s + l[por], 0)
  const porRede = ['youtube', 'instagram'].map((k) => ({ k, n: views.filter((l) => l.rede === k).reduce((s, l) => s + l[por], 0), perfis: views.filter((l) => l.rede === k).length }))
    .filter((x) => x.perfis).sort((a, b) => b.n - a.n)
  const curto = views.filter((l) => l[por] > 0).slice(0, 10)
  const lista = tudo ? views : curto
  const sinal = por === 'g24' ? '+' : ''
  return (
    <div className="cc-painel cc-rank">
      <div className="cc-sec-cab">
        <h2><Ico d={P.barras} /> Ranking por plataforma</h2>
        <div className="cc-seg">
          {[['g24', '24 h'], ['total', 'Total']].map(([k, n]) => <button key={k} type="button" className={por === k ? 'on' : ''} onClick={() => setPor(k)}>{n}</button>)}
        </div>
      </div>
      <div className="cc-rank-redes">
        {porRede.map((x, i) => (
          <div key={x.k} className={i === 0 && x.n > 0 ? 'lider' : ''}>
            <small><i className="cc-dot" style={{ '--c': REDES[x.k][1] }} />{REDES[x.k][0]} · {x.perfis} {x.perfis === 1 ? 'perfil' : 'perfis'}</small>
            <strong>{sinal}{num(x.n)}</strong>
            <span>{soma ? `${Math.round((x.n / soma) * 100)}% das views` : 'sem views'}</span>
          </div>
        ))}
        {curtidas.map((l) => (
          <div key={`${l.canal}-tt`}>
            <small><i className="cc-dot" style={{ '--c': REDES.tiktok[1] }} />TikTok · {l.c.nome}</small>
            <strong>{sinal}{num(l[por])}</strong>
            <span>curtidas (o TikTok não mostra views)</span>
          </div>
        ))}
      </div>
      {lista.length === 0 && <p className="p-vazio">Nenhuma view nas últimas 24 h.</p>}
      <ol className="cc-rank-lista">
        {lista.map((l, i) => (
          <li key={`${l.canal}-${l.rede}`} onClick={() => irPara(`canal:${l.canal}`)}>
            <span className="cc-rank-pos">{i + 1}</span>
            <Logo c={l.c} />
            <div className="cc-rank-meio">
              <p><strong>{l.c.nome}</strong><em><i className="cc-dot" style={{ '--c': REDES[l.rede][1] }} />{REDES[l.rede][0]}</em></p>
              <span className="cc-rank-trilho"><i style={{ width: `${(l[por] / max) * 100}%`, background: REDES[l.rede][1] }} /></span>
            </div>
            <div className="cc-rank-n">
              <b className={por === 'g24' && l.g24 > 0 ? 'sobe' : ''}>{l[por] > 0 ? sinal : ''}{num(l[por])}</b>
              <small>{por === 'g24' ? `${num(l.total)} no total` : `${l.g24 > 0 ? '+' : ''}${num(l.g24)} em 24 h`}</small>
            </div>
          </li>
        ))}
      </ol>
      {views.length > curto.length && (
        <button type="button" className="cc-link" onClick={() => setTudo(!tudo)}>{tudo ? 'mostrar menos' : `ver todos (${views.length})`}</button>
      )}
    </div>
  )
}

export default function CanaisGeral() {
  const { irPara, avisar, versao } = usePainel()
  const [d, setD] = useState(null)
  const [redes, setRedes] = useState([])
  const [erro, setErro] = useState('')
  const [filtro, setFiltro] = useState('todos')
  const [verFeitas, setVerFeitas] = useState(false)
  const [filtroAtv, setFiltroAtv] = useState('')
  const [tipoAtv, setTipoAtv] = useState('tudo')
  const [abaLado, setAbaLado] = useState('feed')
  const [formato, setFormato] = useState('todos')
  const [busca, setBusca] = useState('')
  const [ordem, setOrdem] = useState('acao')
  const [modo, setModo] = useState(() => { try { return localStorage.getItem('cc-modo') || 'cards' } catch { return 'cards' } })
  const trocarModo = (m) => { setModo(m); try { localStorage.setItem('cc-modo', m) } catch { /* sem storage */ } }

  const carregar = useCallback(() => {
    supabase.rpc('painel_canais_geral').then(({ data, error }) => {
      if (error) setErro(error.message)
      else { setErro(''); setD(data) }
    })
    // views das últimas 24 h e total de cada canal em cada rede (a linha mais recente de cada par)
    const ontem = new Date(Date.now() - 2 * 864e5).toISOString().slice(0, 10)
    supabase.from('views_dia').select('canal,rede,dia,views_hoje,curtidas_hoje,total_atual').gte('dia', ontem).order('dia', { ascending: false })
      .then(({ data }) => {
        const visto = new Set()
        setRedes((data || []).filter((r) => { const k = `${r.canal}|${r.rede}`; if (visto.has(k)) return false; visto.add(k); return true }))
      })
  }, [])
  useEffect(() => { carregar() }, [carregar, versao])

  async function marcar(t) {
    const feito = !t.feito
    setD((x) => ({ ...x, tarefas: x.tarefas.map((y) => (y.chave === t.chave ? { ...y, feito } : y)) }))
    const { error } = feito
      ? await supabase.from('tarefas_feitas').upsert({ chave: t.chave })
      : await supabase.from('tarefas_feitas').delete().eq('chave', t.chave)
    if (error) { avisar('Não salvou, tente de novo'); carregar() } else if (feito) avisar('Tarefa feita ✓')
  }

  const tarefas = useMemo(() => d?.tarefas || [], [d])
  const canais = useMemo(() => (d?.canais || []).map((c) => ({ ...c, s: saude(c, tarefas) })), [d, tarefas])
  const porId = useMemo(() => Object.fromEntries(canais.map((c) => [c.id, c])), [canais])

  if (erro) return <p className="p-erro">Não carregou a central: {erro}</p>
  if (!d) return <p className="p-vazio">Carregando a central dos canais…</p>

  const pendentes = tarefas.filter((t) => !t.feito)
  const total24 = canais.reduce((s, c) => s + (c.g24 || 0), 0)
  const alerta = canais.filter((c) => c.s.ordem < 2).length
  const agendados = canais.reduce((s, c) => s + (c.fila || 0), 0)
  const ORD = {
    acao: (a, b) => a.s.ordem - b.s.ordem || b.g24 - a.g24,
    views: (a, b) => b.g24 - a.g24,
    total: (a, b) => b.total - a.total,
    fila: (a, b) => (a.fila || 0) - (b.fila || 0),
    nome: (a, b) => a.nome.localeCompare(b.nome),
  }
  const noAr = (c) => (c.postados > 0 || c.total > 0 || c.ultimo_post ? 1 : 0)
  const q = busca.trim().toLowerCase()
  const visiveis = canais
    .filter((c) => filtro === 'todos' || (filtro === 'acao' ? c.s.ordem < 2 : c.s.txt === filtro))
    .filter((c) => formato === 'todos' || (formato === 'shorts' ? c.tipo !== 'longo' : c.tipo === 'longo'))
    .filter((c) => !q || c.nome.toLowerCase().includes(q))
    // canais com vídeo no ar sempre em cima; os que ainda não começaram vão para o fim
    .sort((a, b) => (noAr(b) - noAr(a)) || ORD[ordem](a, b))
  const tarefasDe = (id) => (verFeitas ? tarefas : pendentes).filter((t) => t.canal === id)
  const TIPOS_ATV = {
    tudo: () => true,
    chat: (a) => a.origem === 'chat',
    'publicação': (a) => a.tipo === 'publicação' || a.tipo === 'agenda',
    'produção': (a) => a.tipo === 'produção',
    alerta: (a) => a.tipo === 'erro' || a.tipo === 'estouro',
    'você': (a) => a.origem === 'painel',
  }
  const atvBase = (d.atividade || []).filter((a) => !filtroAtv || (filtroAtv === '-' ? !a.canal : a.canal === filtroAtv))
  const atv = atvBase.filter(TIPOS_ATV[tipoAtv])
  const contAtv = Object.fromEntries(Object.entries(TIPOS_ATV).map(([k, f]) => [k, atvBase.filter(f).length]))
  const diaDe = (x) => { const k = fmt(x, { year: 'numeric', month: '2-digit', day: '2-digit' }); const h = fmt(new Date(), { year: 'numeric', month: '2-digit', day: '2-digit' }); const o = fmt(new Date(Date.now() - 864e5), { year: 'numeric', month: '2-digit', day: '2-digit' }); return k === h ? 'Hoje' : k === o ? 'Ontem' : diaMes(x) }
  const STATUS = ['Fila vazia', 'Fila acabando', 'Capa fraca', 'Não começou', 'Parado', 'Crescendo']
  const contStatus = Object.fromEntries(STATUS.map((t) => [t, canais.filter((c) => c.s.txt === t).length]))
  const radar = parseRadar(d.radar)

  return (
    <div className="cc">
      <div className="cc-cab">
        <div>
          <h1>Central dos canais</h1>
          <p>Atualizado {dataHora(d.gerado_em)} · as tarefas também chegam no WhatsApp às 8h57</p>
        </div>
        <button type="button" className="p-btn" onClick={carregar}>Atualizar</button>
      </div>

      <div className="cc-kpis">
        <div className="cc-kpi"><span className="t-verde"><Ico d={P.olho} /></span><div><strong>+{num(total24)}</strong><small>views nas últimas 24 h</small></div></div>
        <div className="cc-kpi"><span className="t-roxo"><Ico d={P.check} /></span><div><strong>{pendentes.length}</strong><small>tarefas pendentes · {tarefas.length - pendentes.length} feitas</small></div></div>
        <div className="cc-kpi"><span className={alerta ? 't-vermelho' : 't-verde'}><Ico d={P.alerta} /></span><div><strong>{alerta}</strong><small>canais pedindo ação</small></div></div>
        <div className="cc-kpi"><span className="t-azul"><Ico d={P.fila} /></span><div><strong>{agendados}</strong><small>vídeos agendados na fila</small></div></div>
      </div>

      {d.estouros?.length > 0 && (
        <div className="cc-painel cc-estouro">
          <div className="cc-sec-cab" style={{ marginBottom: 0 }}><h2><Ico d={P.foguete} /> Estourando agora</h2></div>
          {d.estouros.map((e, i) => <p key={i}>{e.texto}</p>)}
        </div>
      )}

      <RankingRedes canais={canais} redes={redes} irPara={irPara} />

      <div className="cc-grade">
        <div className="cc-col">
          <section>
            <div className="cc-barra">
              <div className="cc-filtros">
                <button type="button" className={filtro === 'todos' ? 'on' : ''} onClick={() => setFiltro('todos')}>Todos <b>{canais.length}</b></button>
                <button type="button" className={filtro === 'acao' ? 'on' : ''} onClick={() => setFiltro('acao')}>Pedem ação <b>{alerta}</b></button>
                {STATUS.filter((t) => contStatus[t]).map((t) => {
                  const c0 = canais.find((c) => c.s.txt === t)
                  return <button key={t} type="button" className={filtro === t ? 'on' : ''} onClick={() => setFiltro(filtro === t ? 'todos' : t)}><i className="cc-dot" style={{ '--c': c0?.s.cor }} />{t} <b>{contStatus[t]}</b></button>
                })}
              </div>
              <div className="cc-barra-dir">
                <div className="cc-seg">
                  {[['todos', 'Todos'], ['shorts', 'Shorts'], ['longos', 'Longos']].map(([k, n]) => <button key={k} type="button" className={formato === k ? 'on' : ''} onClick={() => setFormato(k)}>{n}</button>)}
                </div>
                <input className="cc-busca" type="search" placeholder="Buscar canal" value={busca} onChange={(e) => setBusca(e.target.value)} />
                <select className="cc-select" value={ordem} onChange={(e) => setOrdem(e.target.value)} aria-label="Ordenar">
                  <option value="acao">Urgência</option><option value="views">Views 24 h</option><option value="total">Views total</option><option value="fila">Menor fila</option><option value="nome">Nome</option>
                </select>
                <div className="cc-modo">
                  <button type="button" className={modo === 'cards' ? 'on' : ''} onClick={() => trocarModo('cards')} title="Cards"><Ico d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z" /></button>
                  <button type="button" className={modo === 'lista' ? 'on' : ''} onClick={() => trocarModo('lista')} title="Lista compacta"><Ico d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01" /></button>
                </div>
                <button type="button" className="cc-link" onClick={() => setVerFeitas(!verFeitas)}>{verFeitas ? 'esconder feitas' : 'ver feitas'}</button>
              </div>
            </div>

            {visiveis.length === 0 && <p className="p-vazio">Nenhum canal nesse filtro. <button type="button" className="cc-link" onClick={() => { setFiltro('todos'); setFormato('todos'); setBusca('') }}>limpar filtros</button></p>}

            {modo === 'lista' ? (
              <div className="cc-lista">
                {visiveis.map((c) => {
                  const ds = dicas(c)
                  return (
                    <div key={c.id} className="cc-linha" style={{ '--c': c.s.cor }} onClick={() => irPara(`canal:${c.id}`)}>
                      <Logo c={c} />
                      <div className="cc-linha-nome"><strong>{c.nome}</strong><small><i className="cc-dot" />{c.s.txt} · {c.tipo === 'longo' ? 'Longo' : 'Shorts'}</small></div>
                      <div className="cc-linha-num"><b className={c.g24 > 0 ? 'sobe' : ''}>{c.g24 > 0 ? '+' : ''}{num(c.g24)}</b><small>24 h</small></div>
                      <div className="cc-linha-num"><b>{num(c.total)}</b><small>total</small></div>
                      <div className="cc-linha-num"><b>{c.fila ? `${c.fila} · ${diaMes(c.fila_ate)}` : 'vazia'}</b><small>fila</small></div>
                      <Spark serie={c.serie} cor={c.s.cor} />
                      <div className="cc-linha-acoes">
                        <div className="cc-card-acoes"><Chips ts={tarefasDe(c.id)} marcar={marcar} /><PedirClaude c={c} ts={tarefasDe(c.id)} avisar={avisar} /></div>
                        {ds[0] && <span className="cc-luz" title={ds.join('\n')}><Ico d={P.luz} /></span>}
                      </div>
                    </div>
                  )
                })}
              </div>
            ) : (
              <div className="cc-cards">
                {visiveis.map((c) => {
                  const ds = dicas(c)
                  return (
                    <article key={c.id} className="cc-card" style={{ '--c': c.s.cor }} onClick={() => irPara(`canal:${c.id}`)}>
                      <div className="cc-card-topo">
                        <Logo c={c} />
                        <div className="cc-card-nome"><strong>{c.nome}</strong><small>{c.tipo === 'longo' ? 'Longo' : 'Shorts'} · {c.postados} postados</small></div>
                        <span className={`cc-status ${c.s.cls}`}><i />{c.s.txt}</span>
                      </div>
                      <div className="cc-num">
                        <div><strong className={c.g24 > 0 ? 'sobe' : ''}>{c.g24 > 0 ? '+' : ''}{num(c.g24)}</strong><small>views em 24 h</small></div>
                        <Spark serie={c.serie} cor={c.s.cor} />
                      </div>
                      <div className="cc-mini">
                        <div><small><Ico d={P.olho} />Total</small><b>{num(c.total)}</b></div>
                        <div><small><Ico d={P.fila} />Fila</small><b>{c.fila ? `${c.fila} · ${diaMes(c.fila_ate)}` : 'vazia'}</b></div>
                        <div><small><Ico d={P.relogio} />Último</small><b>{atras(c.ultimo_post)}</b></div>
                      </div>
                      <div className="cc-card-acoes"><Chips ts={tarefasDe(c.id)} marcar={marcar} /><PedirClaude c={c} ts={tarefasDe(c.id)} avisar={avisar} /></div>
                      {ds[0] && <p className="cc-dica" title={ds.join('\n')}><Ico d={P.luz} />{ds[0]}</p>}
                      {c.top_titulo && (
                        <a className="cc-top" href={c.top_link || '#'} target="_blank" rel="noreferrer" onClick={(e) => e.stopPropagation()}>
                          {c.top_capa ? <img src={c.top_capa} alt="" /> : null}
                          <span>{c.top_titulo}</span><em>{num(c.top_views)}</em>
                        </a>
                      )}
                    </article>
                  )
                })}
              </div>
            )}
          </section>
        </div>

        <aside className="cc-lado">
          <div className="cc-painel cc-lado-box">
            <div className="cc-abas">
              <button type="button" className={abaLado === 'feed' ? 'on' : ''} onClick={() => setAbaLado('feed')}><Ico d={P.raio} /> Acontecendo <b>{atvBase.length}</b></button>
              <button type="button" className={abaLado === 'radar' ? 'on' : ''} onClick={() => setAbaLado('radar')}><Ico d={P.radar} /> Radar <b>{radar.length}</b></button>
            </div>
            {abaLado === 'feed' ? (
              <>
                <div className="cc-feed-filtros">
                  <div className="cc-filtros cc-filtros--mini">
                    {[['tudo', 'Tudo'], ['chat', 'Chats'], ['publicação', 'Publicações'], ['produção', 'Produção'], ['alerta', 'Erros e estouros'], ['você', 'Você']].map(([k, n]) => (
                      <button key={k} type="button" className={tipoAtv === k ? 'on' : ''} onClick={() => setTipoAtv(k)} disabled={k !== 'tudo' && !contAtv[k]}>{n} <b>{contAtv[k]}</b></button>
                    ))}
                  </div>
                  <select className="cc-select" value={filtroAtv} onChange={(e) => setFiltroAtv(e.target.value)} aria-label="Canal">
                    <option value="">Todos os canais</option>
                    <option value="-">Geral</option>
                    {canais.map((c) => <option key={c.id} value={c.id}>{c.nome}</option>)}
                  </select>
                </div>
                {atv.length === 0 && <p className="p-vazio">Nada nesse filtro.</p>}
                <ul className="cc-feed">
                  {atv.map((a, i) => {
                    const dia = diaDe(a.em)
                    const novoDia = i === 0 || diaDe(atv[i - 1].em) !== dia
                    return (
                      <li key={a.id} className={`${a.tipo === 'erro' ? 'erro' : a.tipo === 'estouro' ? 'estouro' : ''}`}>
                        {novoDia && <span className="cc-dia">{dia}</span>}
                        {a.canal ? <Logo c={porId[a.canal] || { nome: a.canal_nome, logo: a.canal_logo }} /> : <span className="cc-logo t-roxo"><Ico d={ATV[a.tipo] || P.check} /></span>}
                        <div>
                          <p>{a.link ? <a href={a.link} target="_blank" rel="noreferrer">{a.texto}</a> : a.texto}</p>
                          <small><span className={`cc-origem o-${a.origem}`}>{a.origem === 'chat' ? 'chat' : a.origem === 'painel' ? 'você' : 'auto'}</span>{fmt(a.em, { hour: '2-digit', minute: '2-digit' })} · {a.canal_nome || 'Geral'}</small>
                        </div>
                      </li>
                    )
                  })}
                </ul>
              </>
            ) : (
              <ul className="cc-radar">
                {radar.length === 0 && <p className="p-vazio">Nenhum canal novo explodindo nas últimas 24 h.</p>}
                {radar.map((r, i) => (
                  <li key={i}>
                    {r.url ? <a href={r.url} target="_blank" rel="noreferrer">{r.titulo}</a> : r.titulo}
                    <small>{r.canal} · {r.views}</small>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </aside>
      </div>
    </div>
  )
}
