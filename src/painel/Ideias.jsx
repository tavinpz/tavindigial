import { useEffect, useState } from 'react'
import { supabase } from '../lib/supabase'
import { usePainel } from './Painel'

// Pipeline de ideias de um canal (tabela `ideias_conteudo`).
// "Surfar agora": assunto em alta, gravar e postar logo (tem prazo). "Validados": formato com prova, gravar e programar.
// Ideia com destaque manda alerta no WhatsApp quando entra (gatilho no banco). A rotina diária das 7:37 adiciona as novas.
const GRUPOS = [
  ['agora', 'Surfar agora', 'Assunto em alta: grave e poste antes do prazo.'],
  ['validado', 'Validadas', 'Formato com prova: grave e programe.'],
]
const STATUS = [['nova', 'Nova'], ['gravando', 'Gravando'], ['gravado', 'Gravado'], ['postado', 'Postado']]
const fmtDia = (d) => new Date(`${d}T12:00:00-03:00`).toLocaleDateString('pt-BR', { weekday: 'short', day: '2-digit', month: '2-digit' })
const diasAte = (d) => Math.ceil((new Date(`${d}T23:59:00-03:00`) - Date.now()) / 86400000)

function textoParaGravar(i) {
  return [i.titulo, i.capa && `Capa: ${i.capa}`, i.gancho && `Gancho (0–5 s): ${i.gancho}`, i.palavras && `Palavras-chave: ${i.palavras}`, i.roteiro && `\nO que falar:\n${i.roteiro}`,
    i.formato && `\nFormato: ${i.formato}${i.duracao ? ` · ${i.duracao}` : ''}`].filter(Boolean).join('\n')
}

const fmtN = (n) => (n >= 1e6 ? `${(n / 1e6).toFixed(1).replace('.', ',')} mi` : n >= 1e3 ? `${Math.round(n / 1e3)} mil` : String(n || 0))

function Cartao({ i, mudar }) {
  const { avisar } = usePainel()
  const [aberto, setAberto] = useState(false)
  const d = i.postar_ate ? diasAte(i.postar_ate) : null
  const refs = Array.isArray(i.refs) ? i.refs : []
  async function copiar() {
    try { await navigator.clipboard.writeText(textoParaGravar(i)); avisar('Roteiro copiado') } catch { avisar('Não consegui copiar') }
  }
  return (
    <article className={`id-card ${i.destaque ? 'id-card--top' : ''}`}>
      <div className="id-linha">
        <h3>{i.titulo}</h3>
        <select className="id-status" value={i.status} onChange={(e) => mudar(i, { status: e.target.value })} aria-label="Situação da ideia">
          {STATUS.map(([k, n]) => <option key={k} value={k}>{n}</option>)}
        </select>
      </div>
      <div className="id-tags">
        {i.destaque && <span className="id-tag id-tag--top">Muito boa</span>}
        {d !== null && <span className={`id-tag ${d <= 3 ? 'id-tag--urg' : ''}`}>{d < 0 ? 'Prazo passou' : `Até ${fmtDia(i.postar_ate)}`}</span>}
        {i.capa && <span className="id-tag id-tag--leve">Capa: {i.capa}</span>}
      </div>
      {refs.length > 0 && (
        <ul className="id-refs" aria-label="Onde viralizou">
          {refs.map((r, k) => (
            <li key={k}>
              <b>{r.v ? fmtN(r.v) : '—'}</b>
              {r.u ? <a href={r.u} target="_blank" rel="noreferrer">{r.t}</a> : <span>{r.t}</span>}
              <small>{r.c}{r.i ? ` · ${fmtN(r.i)} inscritos` : ''}{r.nota ? ` · ${r.nota}` : ''}</small>
            </li>
          ))}
        </ul>
      )}
      {aberto && <>
        {i.gancho && <p className="id-gancho">{i.gancho}</p>}
        {i.palavras && <p className="id-palavras"><b>Palavras-chave:</b> {i.palavras}</p>}
        {i.roteiro && <p className="id-roteiro">{i.roteiro}</p>}
        {i.formato && <p className="id-palavras">{i.formato}{i.duracao ? ` · ${i.duracao}` : ''}</p>}
      </>}
      <div className="id-acoes">
        <button type="button" className="p-btn p-btn--mini" onClick={() => setAberto(!aberto)}>{aberto ? 'Fechar' : 'Ver roteiro'}</button>
        <button type="button" className="p-btn p-btn--mini" onClick={copiar}>Copiar</button>
        <button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => mudar(i, { status: 'descartada' })}>Descartar</button>
      </div>
    </article>
  )
}

export default function Ideias({ canal }) {
  const { avisar } = usePainel()
  const [lista, setLista] = useState(null)
  const [verFeitas, setVerFeitas] = useState(false)
  const [filtro, setFiltro] = useState('todas')
  async function carregar() {
    const { data, error } = await supabase.from('ideias_conteudo').select('*').eq('canal', canal.id).order('ordem').order('criado_em', { ascending: false })
    if (error) { avisar('Não carregou as ideias'); setLista([]); return }
    setLista(data || [])
  }
  useEffect(() => { carregar() }, [canal.id]) // eslint-disable-line react-hooks/exhaustive-deps
  async function mudar(i, d) {
    setLista((l) => l.map((x) => (x.id === i.id ? { ...x, ...d } : x)))
    const { error } = await supabase.from('ideias_conteudo').update({ ...d, atualizado_em: new Date().toISOString() }).eq('id', i.id)
    if (error) { avisar('Não salvou'); carregar() } else if (d.status === 'descartada') avisar('Ideia descartada')
  }
  if (!lista) return <p className="p-vazio">Carregando ideias…</p>
  const ativas = lista.filter((i) => !['postado', 'descartada'].includes(i.status))
  const feitas = lista.filter((i) => i.status === 'postado')
  const lista2 = ativas.filter((i) => filtro === 'todas' || i.tipo === filtro)
  return (
    <div className="id">
      <div className="id-barra">
        <div className="cal-filtros" role="group" aria-label="Filtrar ideias">
          {[['todas', 'Todas'], ...GRUPOS.map(([k, n]) => [k, n])].map(([k, n]) => (
            <button key={k} type="button" className={filtro === k ? 'on' : ''} onClick={() => setFiltro(k)}>{n} {k === 'todas' ? ativas.length : ativas.filter((i) => i.tipo === k).length}</button>
          ))}
        </div>
        {feitas.length > 0 && <button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => setVerFeitas(!verFeitas)}>{verFeitas ? 'Esconder postadas' : `Postadas (${feitas.length})`}</button>}
      </div>
      {lista2.length ? <div className="id-grade">{lista2.map((i) => <Cartao key={i.id} i={i} mudar={mudar} />)}</div> : <p className="p-vazio">Nada aqui agora.</p>}
      {verFeitas && <div className="id-grade">{feitas.map((i) => <Cartao key={i.id} i={i} mudar={mudar} />)}</div>}
      <p className="id-intro">Cada ideia mostra onde o formato viralizou. A rotina das 7:13 coloca pautas novas aqui; as muito boas chegam no WhatsApp.</p>
    </div>
  )
}
