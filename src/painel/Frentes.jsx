import { useCallback, useEffect, useMemo, useState } from 'react'
import { supabase } from '../lib/supabase'
import { usePainel } from './Painel'

// Frentes: o mapa geral do Ecoom. Toda forma de renda numa tela só, por setor,
// com status, de onde vem o dinheiro, a prova que justifica e o próximo passo.
const SETORES = [
  ['conteudo', 'Conteúdo', 'Ganha com anúncio da plataforma ou com a audiência'],
  ['ofertas', 'Ofertas', 'Produto próprio vendido direto'],
  ['servicos', 'Serviços', 'Venda para empresas'],
  ['afiliados', 'Afiliados', 'Comissão sobre produto dos outros'],
  ['trafego', 'Tráfego', 'Compra visita e ganha na diferença'],
]
const STATUS = { rendendo: 'Já deu dinheiro', rodando: 'Rodando', montando: 'Montando', fila: 'Na fila', travada: 'Travada', pausada: 'Pausada', descartada: 'Descartada' }
const ORDEM = Object.keys(STATUS)
const FILTROS = [['ativas', 'Ativas', ['rendendo', 'rodando', 'montando']], ['fila', 'Na fila', ['fila']], ['paradas', 'Paradas', ['travada', 'pausada']], ['descartadas', 'Descartadas', ['descartada']]]
const COR = { rendendo: 'jg-status--publicado', rodando: 'jg-status--publicado', montando: 'jg-status--teste', travada: 'jg-status--teste' }

function Linha({ f, salvar, irPara }) {
  const [proximo, setProximo] = useState(f.proximo || '')
  return (
    <li className={`fr-linha fr-linha--${f.status}`}>
      <div className="fr-linha-topo">
        <strong>{f.nome}</strong>
        <select value={f.status} onChange={(e) => salvar(f.id, { status: e.target.value })} aria-label={`Status de ${f.nome}`} className={`fr-status ${COR[f.status] || ''}`}>
          {ORDEM.map((k) => <option key={k} value={k}>{STATUS[k]}</option>)}
        </select>
        {f.aba && <button type="button" className="p-btn p-btn--mini" onClick={() => irPara(f.aba)}>Abrir</button>}
      </div>
      {f.como_ganha && <p>{f.como_ganha}</p>}
      {f.prova && <p className="fr-prova">{f.prova}{f.fonte && <> <a href={f.fonte} target="_blank" rel="noreferrer">ver a fonte</a></>}</p>}
      {f.status !== 'descartada' && (
        <label className="fr-proximo">Próximo passo
          <input value={proximo} onChange={(e) => setProximo(e.target.value)} onBlur={() => proximo !== (f.proximo || '') && salvar(f.id, { proximo: proximo.trim() || null })} placeholder="O que falta fazer" />
        </label>
      )}
    </li>
  )
}

export default function Frentes() {
  const { avisar, irPara } = usePainel() || { avisar: () => {}, irPara: () => {} }
  const [frentes, setFrentes] = useState(null)
  const [erro, setErro] = useState(false)
  const [filtro, setFiltro] = useState(() => { try { return JSON.parse(localStorage.getItem('fr-filtro')) || ['ativas', 'fila'] } catch { return ['ativas', 'fila'] } })
  const [nova, setNova] = useState(null)

  const carregar = useCallback(async () => {
    const { data, error } = await supabase.from('frentes').select('*').order('prioridade').order('criado_em')
    if (error) { setErro(true); setFrentes([]); return }
    setFrentes(data || [])
  }, [])
  useEffect(() => { carregar() }, [carregar])

  async function salvar(id, campos) {
    const { error } = await supabase.from('frentes').update({ ...campos, atualizado_em: new Date().toISOString() }).eq('id', id)
    if (error) avisar('Não salvou'); else { if (campos.proximo !== undefined) avisar('Próximo passo salvo'); carregar() }
  }
  async function criar(e) {
    e.preventDefault()
    const id = nova.nome.trim().toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')
    if (!id) return
    const { error } = await supabase.from('frentes').insert({ id, nome: nova.nome.trim(), setor: nova.setor, como_ganha: nova.como_ganha?.trim() || null, proximo: nova.proximo?.trim() || null, status: 'fila' })
    if (error) avisar('Não criou (já existe uma com esse nome?)', 5000); else { setNova(null); carregar() }
  }
  const alternar = (k) => {
    const v = filtro.includes(k) ? filtro.filter((x) => x !== k) : [...filtro, k]
    setFiltro(v); try { localStorage.setItem('fr-filtro', JSON.stringify(v)) } catch { /* sem storage */ }
  }
  const visiveis = useMemo(() => {
    const estados = FILTROS.filter(([k]) => filtro.includes(k)).flatMap(([, , s]) => s)
    return (frentes || []).filter((f) => estados.includes(f.status)).sort((a, b) => ORDEM.indexOf(a.status) - ORDEM.indexOf(b.status) || a.prioridade - b.prioridade)
  }, [frentes, filtro])
  const agora = useMemo(() => (frentes || []).filter((f) => ['rendendo', 'rodando', 'montando', 'travada'].includes(f.status) && f.proximo).slice(0, 5), [frentes])
  const conta = (estados) => (frentes || []).filter((f) => estados.includes(f.status)).length

  if (!frentes) return <p className="p-vazio">Carregando…</p>
  if (erro) return <p className="p-vazio">O mapa de frentes ainda não foi ligado no banco.</p>
  return (
    <section className="fr">
      <div className="p-cab">
        <div><h1>Frentes</h1><p className="p-sub">Todas as formas de renda do Ecoom num lugar só: {conta(['rendendo', 'rodando', 'montando'])} ativas, {conta(['fila'])} na fila.</p></div>
        <div className="fr-filtros" role="group" aria-label="Mostrar">
          {FILTROS.map(([k, nome, estados]) => <button key={k} type="button" className={filtro.includes(k) ? 'on' : ''} aria-pressed={filtro.includes(k)} onClick={() => alternar(k)}>{nome}<small>{conta(estados)}</small></button>)}
        </div>
      </div>

      {agora.length > 0 && (
        <div className="fr-agora">
          <h2>Fazer agora</h2>
          <ol>{agora.map((f) => <li key={f.id}><strong>{f.nome}</strong><span>{f.proximo}</span>{f.aba && <button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => irPara(f.aba)}>Abrir</button>}</li>)}</ol>
        </div>
      )}

      {SETORES.map(([id, nome, desc]) => {
        const lista = visiveis.filter((f) => f.setor === id)
        if (!lista.length) return null
        return (
          <article key={id} className="jg-card">
            <header className="fr-setor"><h2>{nome}</h2><span>{desc}</span></header>
            <ul className="fr-lista">{lista.map((f) => <Linha key={f.id} f={f} salvar={salvar} irPara={irPara} />)}</ul>
          </article>
        )
      })}
      {visiveis.length === 0 && <p className="p-vazio">Nada para mostrar com esse filtro.</p>}

      {nova ? (
        <form className="lt-form" onSubmit={criar}>
          <label className="p-campo">Nome<input value={nova.nome} onChange={(e) => setNova({ ...nova, nome: e.target.value })} required autoFocus /></label>
          <label className="p-campo">Setor<select value={nova.setor} onChange={(e) => setNova({ ...nova, setor: e.target.value })}>{SETORES.map(([k, n]) => <option key={k} value={k}>{n}</option>)}</select></label>
          <label className="p-campo">Como ganha<input value={nova.como_ganha || ''} onChange={(e) => setNova({ ...nova, como_ganha: e.target.value })} /></label>
          <label className="p-campo">Próximo passo<input value={nova.proximo || ''} onChange={(e) => setNova({ ...nova, proximo: e.target.value })} /></label>
          <div className="lt-form-botoes"><button className="p-btn p-btn--forte">Salvar</button><button type="button" className="p-btn p-btn--fraco" onClick={() => setNova(null)}>Cancelar</button></div>
        </form>
      ) : <div><button type="button" className="p-btn" onClick={() => setNova({ nome: '', setor: 'conteudo' })}>Nova frente</button></div>}
    </section>
  )
}
