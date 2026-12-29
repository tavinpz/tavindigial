import { useCallback, useEffect, useState } from 'react'
import { supabase } from '../lib/supabase'
import { usePainel } from './Painel'

// Freela: do achar a vaga até receber. A rotina diária grava aqui; só o dono aprova (o banco barra o resto).
const GRUPOS = [
  ['aprovar', 'Propostas para aprovar', ['aprovar']],
  ['responder', 'Clientes esperando resposta', ['conversa']],
  ['conferir', 'Trabalhos para conferir', ['conferir']],
  ['fazendo', 'Fazendo', ['fazendo']],
  ['aprovada', 'Aprovadas, saem na próxima rodada', ['aprovada']],
  ['enviada', 'Enviadas, esperando o cliente', ['enviada']],
  ['entregue', 'Entregues, esperando pagamento', ['entregue']],
  ['pago', 'Pagos', ['pago']],
]
const ESTADOS = { aprovar: 'Para aprovar', aprovada: 'Aprovada', enviada: 'Enviada', conversa: 'Em conversa', fazendo: 'Fazendo', conferir: 'Para conferir', entregue: 'Entregue', pago: 'Pago', descartada: 'Descartada' }
const MODO = { auto: ['Automático', 'ok'], anuncio: ['Por anúncio', 'ok'], manual: ['Você envia', 'meio'] }
const LINGUA = { pt: 'Português', es: 'Espanhol', en: 'Inglês' }
const dinheiro = (v, m) => Number(v || 0).toLocaleString('pt-BR', { style: 'currency', currency: m, minimumFractionDigits: 0, maximumFractionDigits: 2 })
const SIMBOLO = { BRL: 'R$', USD: 'US$', EUR: '€' }
const MOEDA = { BRL: 'real', USD: 'dólar', EUR: 'euro' }
const dia = (d) => new Date(d).toLocaleDateString('en-CA', { timeZone: 'America/Sao_Paulo' })
const quando = (d) => new Date(d).toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo', day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' })

function Plataforma({ p, salvar }) {
  const [modo, cor] = MODO[p.modo] || MODO.manual
  const pronta = p.conta_ok && p.perfil_ok
  return (
    <li className="fl-plat">
      <div className="fl-linha"><strong>{p.nome}</strong><span className={`lt-pilula lt-pilula--${cor}`}>{modo}</span></div>
      <p>{p.resumo}</p>
      {!pronta && p.falta && <p className="fl-falta"><b>Falta:</b> {p.falta}</p>}
      <div className="fl-checks">
        <label><input type="checkbox" checked={p.conta_ok} onChange={(e) => salvar(p.id, { conta_ok: e.target.checked })} /> Conta logada</label>
        <label><input type="checkbox" checked={p.perfil_ok} onChange={(e) => salvar(p.id, { perfil_ok: e.target.checked })} /> Perfil pronto</label>
      </div>
      {p.modo === 'auto' && (
        <label className="p-campo">Enviar sozinho até (R$)
          <input type="number" min="0" step="10" defaultValue={Number(p.auto_ate || 0)} onBlur={(e) => { const v = Math.max(0, Number(e.target.value) || 0); if (v !== Number(p.auto_ate || 0)) salvar(p.id, { auto_ate: v }) }} />
          <small>0 desliga: tudo passa por você</small>
        </label>
      )}
      <div className="fl-botoes">
        {!p.conta_ok && <a className="p-btn p-btn--mini p-btn--forte" href={p.url_cadastro} target="_blank" rel="noreferrer">Criar conta</a>}
        <a className="p-btn p-btn--mini p-btn--fraco" href={p.url_login} target="_blank" rel="noreferrer">Entrar</a>
        {p.url_vagas && <a className="p-btn p-btn--mini p-btn--fraco" href={p.url_vagas} target="_blank" rel="noreferrer">Ver vagas</a>}
      </div>
      <small>{[p.limite, p.lido_em && `Última leitura ${quando(p.lido_em)}`].filter(Boolean).join('. ')}</small>
    </li>
  )
}

function Item({ i, plat, mudar, avisar }) {
  const [f, setF] = useState({ proposta: i.proposta || '', preco: i.preco ?? '', prazo_dias: i.prazo_dias ?? '', resposta: i.resposta || '' })
  const [salvando, setSalvando] = useState(false)
  const manual = plat?.modo === 'manual'
  const campo = (k) => ({ value: f[k], onChange: (e) => setF({ ...f, [k]: e.target.value }) })
  const ir = async (campos, texto) => { setSalvando(true); await mudar(i.id, campos, texto); setSalvando(false) }
  const oferta = () => ({ proposta: f.proposta.trim(), preco: f.preco === '' ? null : Number(f.preco), prazo_dias: f.prazo_dias === '' ? null : Number(f.prazo_dias) })
  const copiar = async (t) => { try { await navigator.clipboard.writeText(t); avisar('Copiado') } catch { avisar('Não copiou, selecione o texto') } }
  const receber = () => {
    const v = window.prompt(`Quanto caiu na conta, em ${MOEDA[i.moeda]}?`, i.preco ?? '')
    if (v === null) return
    const valor = Number(String(v).replace(',', '.'))
    if (!Number.isFinite(valor)) { avisar('Valor inválido'); return }
    ir({ status: 'pago', recebido: valor }, 'Recebimento salvo')
  }
  return (
    <li className="fl-item">
      <div className="fl-linha">
        <strong>{i.link ? <a href={i.link} target="_blank" rel="noreferrer">{i.titulo}</a> : i.titulo}</strong>
        <select className="fr-status" value={i.status} aria-label={`Situação de ${i.titulo}`} onChange={(e) => ir({ status: e.target.value }, 'Situação salva')}>
          {Object.entries(ESTADOS).map(([k, v]) => <option key={k} value={k}>{v}</option>)}
        </select>
      </div>
      <div className="fl-tags">
        {[plat?.nome, LINGUA[i.lingua] || i.lingua, i.orcamento && `Cliente paga ${i.orcamento}`, i.concorrencia].filter(Boolean).map((t) => <span key={t} className="lt-tag">{t}</span>)}
      </div>
      {i.motivo && <p>{i.motivo}</p>}

      {i.status === 'aprovar' ? (
        <>
          <label className="p-campo">Proposta<textarea rows={7} {...campo('proposta')} /></label>
          <div className="fl-valores">
            <label className="p-campo">Preço ({SIMBOLO[i.moeda]})<input type="number" min="0" step="any" {...campo('preco')} /></label>
            <label className="p-campo">Prazo (dias)<input type="number" min="1" {...campo('prazo_dias')} /></label>
          </div>
          <div className="fl-botoes">
            {manual ? <>
              <button type="button" className="p-btn p-btn--forte" onClick={() => copiar(f.proposta)}>Copiar proposta</button>
              {i.link && <a className="p-btn" href={i.link} target="_blank" rel="noreferrer">Abrir vaga</a>}
              <button type="button" className="p-btn" disabled={salvando} onClick={() => ir({ ...oferta(), status: 'enviada' }, 'Marcada como enviada')}>Já enviei</button>
            </> : <button type="button" className="p-btn p-btn--forte" disabled={salvando || !f.proposta.trim() || f.preco === ''} onClick={() => ir({ ...oferta(), status: 'aprovada' }, 'Aprovada, sai na próxima rodada')}>Aprovar envio</button>}
            <button type="button" className="p-btn p-btn--fraco" disabled={salvando} onClick={() => ir({ status: 'descartada' }, 'Descartada')}>Descartar</button>
          </div>
        </>
      ) : (i.proposta && <details><summary>{i.preco != null ? `Proposta de ${dinheiro(i.preco, i.moeda)}${i.prazo_dias ? `, ${i.prazo_dias} dias` : ''}` : 'Proposta'}</summary><p className="fl-texto">{i.proposta}</p></details>)}

      {i.msg_cliente && ['conversa', 'fazendo', 'conferir', 'entregue'].includes(i.status) && <div className="fl-msg"><small>Cliente escreveu</small><p className="fl-texto">{i.msg_cliente}</p></div>}
      {i.status === 'conversa' && (i.resposta_ok ? <p>Resposta aprovada, sai na próxima rodada.</p> : i.resposta && (
        <>
          <label className="p-campo">Resposta sugerida<textarea rows={5} {...campo('resposta')} /></label>
          <div className="fl-botoes">
            {manual ? <button type="button" className="p-btn p-btn--forte" onClick={() => copiar(f.resposta)}>Copiar resposta</button>
              : <button type="button" className="p-btn p-btn--forte" disabled={salvando || !f.resposta.trim()} onClick={() => ir({ resposta: f.resposta.trim(), resposta_ok: true }, 'Resposta aprovada')}>Aprovar resposta</button>}
          </div>
        </>
      ))}
      {i.status === 'conferir' && (
        <>
          {i.entrega_texto && <p className="fl-texto">{i.entrega_texto}</p>}
          <div className="fl-botoes">
            {i.entrega_link && <a className="p-btn" href={i.entrega_link} target="_blank" rel="noreferrer">Ver o trabalho</a>}
            {i.entrega_ok ? <span>Entrega aprovada, sai na próxima rodada.</span>
              : <button type="button" className="p-btn p-btn--forte" disabled={salvando} onClick={() => ir({ entrega_ok: true }, 'Entrega aprovada')}>Aprovar entrega</button>}
          </div>
        </>
      )}
      {i.status === 'entregue' && <div className="fl-botoes"><button type="button" className="p-btn p-btn--forte" disabled={salvando} onClick={receber}>Recebi</button></div>}
      {i.status === 'pago' && i.recebido != null && <p><b>{dinheiro(i.recebido, i.moeda)}</b> recebidos</p>}
      {i.nota && <p className="fl-nota">{i.nota}</p>}
    </li>
  )
}

export default function Freela() {
  const { avisar, versao } = usePainel() || { avisar: () => {} }
  const [plats, setPlats] = useState(null)
  const [itens, setItens] = useState([])
  const [erro, setErro] = useState(false)

  const carregar = useCallback(async () => {
    const [p, i] = await Promise.all([
      supabase.from('freela_plataformas').select('*').order('ordem'),
      supabase.from('freela_itens').select('*').neq('status', 'descartada').order('criado_em', { ascending: false }).limit(300),
    ])
    if (p.error || i.error) { setErro(true); setPlats((v) => v || []); return }
    setErro(false); setPlats(p.data || []); setItens(i.data || [])
  }, [])
  useEffect(() => { carregar() }, [carregar, versao])

  async function salvarPlat(id, campos) {
    const { error } = await supabase.from('freela_plataformas').update({ ...campos, atualizado_em: new Date().toISOString() }).eq('id', id)
    avisar(error ? 'Não salvou' : 'Salvo'); carregar()
  }
  async function mudar(id, campos, texto) {
    const { error } = await supabase.from('freela_itens').update(campos).eq('id', id)
    avisar(error ? 'Não salvou' : texto); await carregar()
  }

  if (!plats) return <p className="p-vazio">Carregando…</p>
  if (erro && !plats.length) return <p className="p-vazio">Não consegui ler a área de freela. Recarregue a página.</p>
  const n = (...s) => itens.filter((i) => s.includes(i.status)).length
  const soma = (m) => itens.filter((i) => i.status === 'pago' && i.moeda === m).reduce((t, i) => t + Number(i.recebido || 0), 0)
  const hoje = dia(new Date())
  const enviadasHoje = itens.filter((i) => i.enviado_em && dia(i.enviado_em) === hoje).length
  const fechados = itens.filter((i) => i.fechado_em)
  const fechadosHoje = fechados.filter((i) => dia(i.fechado_em) === hoje).length
  const fechadosMes = fechados.filter((i) => dia(i.fechado_em).slice(0, 7) === hoje.slice(0, 7)).length
  return (
    <section className="fl">
      <div className="p-cab"><div><h1>Freela</h1><p className="p-sub">O Claude procura, escreve e faz o trabalho. Propostas até o seu limite saem sozinhas. O resto e a entrega final passam por você.</p></div></div>
      <div className="jg-nums">
        <div><b>{n('aprovar')}</b><span>para aprovar</span></div>
        <div><b>{n('aprovada', 'enviada')}</b><span>propostas na rua</span></div>
        <div><b>{n('conversa')}</b><span>em conversa</span></div>
        <div><b>{n('fazendo', 'conferir')}</b><span>em produção</span></div>
        <div><b>{dinheiro(soma('BRL'), 'BRL')}</b><span>recebido em real</span></div>
        <div><b>{dinheiro(soma('USD'), 'USD')}</b><span>recebido em dólar</span></div>
        {soma('EUR') > 0 && <div><b>{dinheiro(soma('EUR'), 'EUR')}</b><span>recebido em euro</span></div>}
      </div>
      <article className="jg-card"><h2 className="fl-h2">Meta: fechar 1 trabalho por dia</h2>
        <p className="fl-meta"><b>{fechadosHoje}</b> fechado{fechadosHoje === 1 ? '' : 's'} hoje, <b>{fechadosMes}</b> no mês, <b>{enviadasHoje}</b> proposta{enviadasHoje === 1 ? '' : 's'} enviada{enviadasHoje === 1 ? '' : 's'} hoje</p></article>
      <article className="jg-card"><h2 className="fl-h2">Plataformas</h2><ul className="fl-plats">{plats.filter((p) => p.modo !== 'fora').map((p) => <Plataforma key={p.id} p={p} salvar={salvarPlat} />)}</ul></article>
      {GRUPOS.map(([id, nome, estados]) => {
        const lista = itens.filter((i) => estados.includes(i.status))
        if (!lista.length) return null
        return <article key={id} className="jg-card"><h2 className="fl-h2">{nome} <small>{lista.length}</small></h2>
          <ul className="fl-itens">{lista.map((i) => <Item key={`${i.id}-${i.status}-${i.resposta || ''}`} i={i} plat={plats.find((p) => p.id === i.plataforma)} mudar={mudar} avisar={avisar} />)}</ul></article>
      })}
      {!itens.length && <p className="p-vazio">Nenhuma vaga ainda. A próxima rodada traz as primeiras.</p>}
    </section>
  )
}
