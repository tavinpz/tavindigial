import { useEffect, useState } from 'react'
import { supabase } from '../lib/supabase'
import { usePainel } from './Painel'

// Pipeline de ideias de um canal (tabela `ideias_conteudo`).
// "Surfar agora": assunto em alta, gravar e postar logo (tem prazo). "Validados": formato com prova, gravar e programar.
// Ideia com destaque manda alerta no WhatsApp quando entra (gatilho no banco). A rotina diária das 7:37 adiciona as novas.
const GRUPOS = [
  ['agora', 'Surfar agora', 'Assunto em alta: grave e poste antes do prazo.'],
  ['validado', 'Validados', 'Formato com prova: grave e programe.'],
]
const STATUS = [['nova', 'Nova'], ['gravando', 'Gravando'], ['gravado', 'Gravado'], ['postado', 'Postado']]
const fmtDia = (d) => new Date(`${d}T12:00:00-03:00`).toLocaleDateString('pt-BR', { weekday: 'short', day: '2-digit', month: '2-digit' })
const diasAte = (d) => Math.ceil((new Date(`${d}T23:59:00-03:00`) - Date.now()) / 86400000)
const links = (t) => String(t || '').split(/\s*·\s*/).filter((u) => /^https?:\/\//.test(u))

function textoParaGravar(i) {
  return [i.titulo, i.capa && `Capa: ${i.capa}`, i.gancho && `Gancho (0–5 s): ${i.gancho}`, i.roteiro && `\nO que falar:\n${i.roteiro}`,
    i.formato && `\nFormato: ${i.formato}${i.duracao ? ` · ${i.duracao}` : ''}`].filter(Boolean).join('\n')
}

function Cartao({ i, mudar }) {
  const { avisar } = usePainel()
  const [aberto, setAberto] = useState(false)
  const d = i.postar_ate ? diasAte(i.postar_ate) : null
  const urg = d !== null && d <= 3
  async function copiar() {
    try { await navigator.clipboard.writeText(textoParaGravar(i)); avisar('Roteiro copiado') } catch { avisar('Não consegui copiar') }
  }
  return (
    <article className={`id-card ${i.destaque ? 'id-card--top' : ''} ${i.status !== 'nova' ? 'id-card--anda' : ''}`}>
      <header className="id-card-cab">
        <div className="id-tags">
          {i.destaque && <span className="id-tag id-tag--top">Ideia muito boa</span>}
          {i.postar_ate && <span className={`id-tag ${urg ? 'id-tag--urg' : ''}`}>{d < 0 ? 'Prazo passou' : `Postar até ${fmtDia(i.postar_ate)}${d <= 7 ? ` · ${d === 0 ? 'hoje' : `${d} d`}` : ''}`}</span>}
          {i.formato && <span className="id-tag id-tag--leve">{i.formato}{i.duracao ? ` · ${i.duracao}` : ''}</span>}
        </div>
        <select className="id-status" value={i.status} onChange={(e) => mudar(i, { status: e.target.value })} aria-label="Situação da ideia">
          {STATUS.map(([k, n]) => <option key={k} value={k}>{n}</option>)}
        </select>
      </header>
      <h3>{i.titulo}</h3>
      {i.capa && <p className="id-capa"><b>Capa:</b> {i.capa}</p>}
      {i.gancho && <p className="id-gancho">{i.gancho}</p>}
      {aberto && <>
        {i.roteiro && <div className="id-roteiro"><b>O que falar</b><p>{i.roteiro}</p></div>}
        {i.prova && <p className="id-prova"><b>Por que funciona:</b> {i.prova}</p>}
        {links(i.fonte).length > 0 && <p className="id-fontes">{links(i.fonte).map((u) => <a key={u} href={u} target="_blank" rel="noreferrer">{new URL(u).hostname.replace(/^www\./, '')}</a>)}</p>}
      </>}
      <footer className="id-acoes">
        <button type="button" className="p-btn p-btn--mini" onClick={() => setAberto(!aberto)}>{aberto ? 'Fechar' : 'Ver roteiro'}</button>
        <button type="button" className="p-btn p-btn--mini" onClick={copiar}>Copiar para gravar</button>
        <button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => mudar(i, { status: 'descartada' })}>Descartar</button>
      </footer>
    </article>
  )
}

export default function Ideias({ canal }) {
  const { avisar } = usePainel()
  const [lista, setLista] = useState(null)
  const [verFeitas, setVerFeitas] = useState(false)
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
  return (
    <div className="id">
      <p className="id-intro">Toda manhã a rotina procura assunto em alta nos temas do canal e coloca aqui. As marcadas como <b>Ideia muito boa</b> também chegam no WhatsApp.</p>
      {GRUPOS.map(([k, nome, dica]) => {
        const g = ativas.filter((i) => i.tipo === k)
        return (
          <section key={k} className="id-grupo">
            <header><h2>{nome} <small>{g.length}</small></h2><p>{dica}</p></header>
            {g.length ? <div className="id-grade">{g.map((i) => <Cartao key={i.id} i={i} mudar={mudar} />)}</div> : <p className="p-vazio">Nada agora.</p>}
          </section>
        )
      })}
      {feitas.length > 0 && (
        <section className="id-grupo">
          <button type="button" className="p-btn p-btn--fraco" onClick={() => setVerFeitas(!verFeitas)}>{verFeitas ? 'Esconder postadas' : `Postadas (${feitas.length})`}</button>
          {verFeitas && <div className="id-grade">{feitas.map((i) => <Cartao key={i.id} i={i} mudar={mudar} />)}</div>}
        </section>
      )}
    </div>
  )
}
