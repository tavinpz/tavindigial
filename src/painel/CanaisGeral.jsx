import { useCallback, useEffect, useState } from 'react'
import { supabase } from '../lib/supabase'
import { usePainel } from './Painel'

// Visão geral dos canais: tarefas do dia, situação de cada canal e radar, sem abrir um por um.
const num = (n) => (n == null ? '—' : n >= 1e6 ? `${(n / 1e6).toFixed(1).replace('.', ',')} mi` : n >= 1e3 ? `${(n / 1e3).toFixed(1).replace('.', ',')} mil` : String(n))
const dataHora = (d) => (d ? new Date(d).toLocaleString('pt-BR', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit', timeZone: 'America/Sao_Paulo' }) : '—')
const ICO_ATV = { 'produção': '🎬', 'decisão': '🧭', 'análise': '🔎', capa: '🖼️', 'publicação': '📤', erro: '⚠️', estouro: '🚀', tarefa: '✅', agenda: '🗓️' }
const TIPO = { produzir: ['🎬', 'Produzir'], capa: ['🖼️', 'Trocar capa/título'], publicar: ['📤', 'Publicar à mão'] }

function filaEstado(c) {
  if (!c.fila) return ['vazia', 'g-ruim']
  const dias = (new Date(c.fila_ate) - Date.now()) / 86400000
  if (dias < 2) return [`${c.fila} · acaba ${dataHora(c.fila_ate).slice(0, 5)}`, 'g-ruim']
  if (dias < 4) return [`${c.fila} · até ${dataHora(c.fila_ate).slice(0, 5)}`, 'g-meio']
  return [`${c.fila} · até ${dataHora(c.fila_ate).slice(0, 5)}`, 'g-bom']
}

export default function CanaisGeral() {
  const { irPara, avisar, versao } = usePainel()
  const [d, setD] = useState(null)
  const [erro, setErro] = useState('')
  const [verFeitas, setVerFeitas] = useState(false)
  const [filtroAtv, setFiltroAtv] = useState('')
  const [maisAtv, setMaisAtv] = useState(false)

  const carregar = useCallback(() => {
    supabase.rpc('painel_canais_geral').then(({ data, error }) => {
      if (error) setErro(error.message)
      else { setErro(''); setD(data) }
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

  if (erro) return <p className="p-erro">Não carregou a visão geral: {erro}</p>
  if (!d) return <p className="p-vazio">Carregando visão geral…</p>

  const canais = d.canais || []
  const tarefas = d.tarefas || []
  const pendentes = tarefas.filter((t) => !t.feito)
  const lista = verFeitas ? tarefas : pendentes
  const total24 = canais.reduce((s, c) => s + (c.g24 || 0), 0)
  const semFila = canais.filter((c) => filaEstado(c)[1] === 'g-ruim').length
  const agendados = canais.reduce((s, c) => s + (c.fila || 0), 0)
  const nomeCanal = Object.fromEntries(canais.map((c) => [c.id, c]))

  return (
    <div className="cg">
      <div className="p-cab">
        <div>
          <h1>Visão geral dos canais</h1>
          <p className="cg-sub">Atualizado {dataHora(d.gerado_em)} · as mesmas tarefas chegam no WhatsApp às 8h57</p>
        </div>
        <button type="button" className="p-btn" onClick={carregar}>Atualizar</button>
      </div>

      <div className="p-kpis cg-kpis">
        <div className="p-kpi"><strong>+{num(total24)}</strong><small>views em 24 h</small><em>YouTube, todos os canais</em></div>
        <div className="p-kpi"><strong>{pendentes.length}</strong><small>tarefas pendentes</small><em>{tarefas.length - pendentes.length} feitas hoje</em></div>
        <div className="p-kpi"><strong>{semFila}</strong><small>canais sem fila</small><em>vazios ou acabando em 2 dias</em></div>
        <div className="p-kpi"><strong>{agendados}</strong><small>vídeos agendados</small><em>somando todos os canais</em></div>
      </div>

      <section className="p-cartao cg-bloco">
        <div className="cg-titulo">
          <h2>Tarefas do dia</h2>
          <label className="cg-check-mini"><input type="checkbox" checked={verFeitas} onChange={(e) => setVerFeitas(e.target.checked)} /> mostrar feitas</label>
        </div>
        {lista.length === 0 && <p className="p-vazio">Nada pendente. 🎉</p>}
        <ul className="cg-tarefas">
          {lista.map((t) => (
            <li key={t.chave} className={t.feito ? 'feito' : ''}>
              <input type="checkbox" checked={!!t.feito} onChange={() => marcar(t)} aria-label="Marcar como feita" />
              <span className="cg-ico" aria-hidden="true">{TIPO[t.tipo]?.[0]}</span>
              <div>
                <strong>{t.texto}</strong>
                <small>{t.detalhe}</small>
              </div>
              {nomeCanal[t.canal] && <button type="button" className="p-btn cg-ir" onClick={() => irPara(`canal:${t.canal}`)}>Abrir canal</button>}
            </li>
          ))}
        </ul>
      </section>


      <section className="p-cartao cg-bloco">
        <div className="cg-titulo">
          <h2>O que está acontecendo</h2>
          <select className="cg-filtro" value={filtroAtv} onChange={(e) => setFiltroAtv(e.target.value)}>
            <option value="">Todos os canais</option>
            <option value="-">Geral</option>
            {canais.map((c) => <option key={c.id} value={c.id}>{c.nome}</option>)}
          </select>
        </div>
        {(() => {
          const atv = (d.atividade || []).filter((a) => !filtroAtv || (filtroAtv === '-' ? !a.canal : a.canal === filtroAtv))
          if (!atv.length) return <p className="p-vazio">Nada registrado ainda.</p>
          return (
            <>
              <ul className="cg-feed">
                {atv.slice(0, maisAtv ? 60 : 12).map((a) => (
                  <li key={a.id} className={a.tipo === 'erro' ? 'erro' : a.tipo === 'estouro' ? 'estouro' : ''}>
                    <span className="cg-ico" aria-hidden="true">{ICO_ATV[a.tipo] || '•'}</span>
                    <div>
                      <strong>{a.link ? <a href={a.link} target="_blank" rel="noreferrer">{a.texto}</a> : a.texto}</strong>
                      <small>{dataHora(a.em)} · {a.canal_nome || 'Geral'} · {a.origem === 'chat' ? 'chat do Claude' : a.origem === 'painel' ? 'você no painel' : 'automático'}</small>
                    </div>
                  </li>
                ))}
              </ul>
              {atv.length > 12 && <button type="button" className="p-btn cg-ir" onClick={() => setMaisAtv(!maisAtv)}>{maisAtv ? 'Mostrar menos' : `Ver mais (${atv.length})`}</button>}
            </>
          )
        })()}
      </section>

      {d.estouros?.length > 0 && (
        <section className="p-cartao cg-bloco cg-estouro">
          <h2>🚀 Estourando</h2>
          {d.estouros.map((e, i) => <pre key={i}>{e.texto}<small> · {dataHora(e.em)}</small></pre>)}
        </section>
      )}

      <section className="cg-bloco">
        <h2 className="cg-h2">Canais</h2>
        <div className="p-tabela-wrap">
          <table className="p-tabela cg-tabela">
            <thead>
              <tr><th>Canal</th><th>Views 24 h</th><th>Views total</th><th>Fila</th><th>Último post</th><th>Melhor dos últimos 7 dias</th></tr>
            </thead>
            <tbody>
              {canais.map((c) => {
                const [txt, cls] = filaEstado(c)
                return (
                  <tr key={c.id} onClick={() => irPara(`canal:${c.id}`)}>
                    <td>
                      <span className="cg-canal">
                        {c.logo ? <img src={c.logo} alt="" /> : <i style={{ background: c.cor || '#ccc' }} />}
                        <span>{c.nome}<small>{c.tipo === 'longo' ? 'Longo' : 'Shorts'}</small></span>
                      </span>
                    </td>
                    <td className={c.g24 > 0 ? 'cg-sobe' : ''}>{c.g24 > 0 ? `+${num(c.g24)}` : '0'}</td>
                    <td>{num(c.total)}</td>
                    <td><span className={`cg-fila ${cls}`}>{txt}</span></td>
                    <td>{dataHora(c.ultimo_post)}</td>
                    <td className="cg-top">
                      {c.top_titulo
                        ? <a href={c.top_link || '#'} target="_blank" rel="noreferrer" onClick={(e) => e.stopPropagation()}>{c.top_titulo}<small>{num(c.top_views)} views</small></a>
                        : <small>—</small>}
                    </td>
                  </tr>
                )
              })}
            </tbody>
          </table>
        </div>
      </section>

      {d.radar && (
        <section className="p-cartao cg-bloco">
          <h2>🛰️ Radar: canais novos explodindo (24 h)</h2>
          <pre className="cg-radar">{d.radar.replace(/^.*\n\n/, '')}</pre>
        </section>
      )}
    </div>
  )
}
