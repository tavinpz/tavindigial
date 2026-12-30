import { useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react'
import { supabase } from '../lib/supabase'
import { usePainel } from './Painel'

// Low ticket: uma oferta por vez, com tudo dela no mesmo lugar e na largura da tela.
// Visão (dinheiro, dia a dia, funil, o que falta) · Anúncios e Páginas em galeria com prévia · Visitas (como cada pessoa andou pela página) · Entregáveis · Versões · Custos · Meta.
// Os números de anúncio vêm do Meta (função meta-ads); as vendas você lança a partir da Kiwify.
const ST_OFERTA = { ideia: 'Ideia', montando: 'Montando', pronta: 'Pronta para subir', no_ar: 'No ar', pausada: 'Pausada', encerrada: 'Encerrada' }
const SECOES = [['visao', 'Visão'], ['anuncios', 'Anúncios'], ['paginas', 'Páginas'], ['visitas', 'Visitas'], ['entregaveis', 'Entregáveis'], ['versoes', 'Versões'], ['custos', 'Custos'], ['meta', 'Meta']]
const TIPO = { anuncios: 'anuncio', paginas: 'pagina', entregaveis: 'entregavel', versoes: 'versao' }
const ST_ITEM = {
  anuncio: { rascunho: 'Rascunho', producao: 'Em produção', pronto: 'Pronto', no_ar: 'No ar', pausado: 'Pausado', reprovado: 'Reprovado' },
  pagina: { producao: 'Em produção', no_ar: 'No ar', fora: 'Fora do ar' },
  entregavel: { falta: 'Falta fazer', producao: 'Em produção', pronto: 'Pronto' },
  versao: { feito: 'Publicada' },
}
const PADRAO = { anuncio: 'producao', pagina: 'no_ar', entregavel: 'pronto', versao: 'feito' }
const VAZIO = { anuncio: 'Nenhum anúncio cadastrado.', pagina: 'Nenhuma página cadastrada.', entregavel: 'Nenhum entregável cadastrado.', versao: 'Nenhuma versão registrada.' }
const NOVO = { anuncio: 'Novo anúncio', pagina: 'Nova página', entregavel: 'Novo entregável', versao: 'Registrar versão' }
const CATS = { ferramenta: 'Ferramenta', producao: 'Produção', taxa: 'Taxa', trafego: 'Tráfego fora do Meta', outro: 'Outro' }
const FORA = ['reprovado', 'pausado', 'fora']
const COR = { no_ar: 'ok', pronto: 'ok', producao: 'meio', rascunho: 'meio', falta: 'meio', reprovado: 'off', pausado: 'off', fora: 'off' }

const brl = (n) => Number(n || 0).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })
const num = (n) => Number(n || 0).toLocaleString('pt-BR')
const pct = (a, b) => (b ? `${((a / b) * 100).toLocaleString('pt-BR', { maximumFractionDigits: 1 })}%` : 'sem dado')
const diaSP = (d) => d.toLocaleDateString('en-CA', { timeZone: 'America/Sao_Paulo' })
const hoje = () => diaSP(new Date())
const diasAtras = (d) => diaSP(new Date(Date.now() - (d - 1) * 86400000))
const dataBR = (iso) => (iso ? iso.split('-').reverse().join('/') : '')
const quando = (iso) => (iso ? new Date(iso).toLocaleString('pt-BR', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' }) : 'nunca')
const lembrar = (k, v) => { try { localStorage.setItem(k, v) } catch { /* sem storage */ } }
const lembrado = (k, padrao) => { try { return localStorage.getItem(k) || padrao } catch { return padrao } }
const somar = (linhas, campo) => linhas.reduce((a, l) => a + Number(l[campo] || 0), 0)
const ehVideo = (u) => /\.(mp4|webm|mov|m4v)(\?|#|$)/i.test(u || '')
const host = (u) => { try { return new URL(u, window.location.href).host.replace(/^www\./, '') } catch { return '' } }
const caminho = (u) => { try { return new URL(u, window.location.href).pathname } catch { return '' } }
// Página nossa (mesmo site do painel) abre em prévia. Os scripts ficam desligados nela, para o pixel não contar a sua visita.
const ehNossa = (u) => { const h = host(u); return !!h && (h === window.location.host.replace(/^www\./, '') || h === 'tavindigital.online') }

function useLargura() {
  const ref = useRef(null)
  const [w, setW] = useState(0)
  useLayoutEffect(() => {
    if (!ref.current) return undefined
    const ro = new ResizeObserver(([e]) => setW(e.contentRect.width))
    ro.observe(ref.current)
    return () => ro.disconnect()
  }, [])
  return [ref, w]
}

// Página dentro de uma moldura, reduzida para caber (largura de celular ou de computador)
function Quadro({ url, largura = 390, altura = 780, rolar = false, teto = 0 }) {
  const [ref, w] = useLargura()
  const s = w ? Math.min(1, w / largura) : 0
  const h = s && teto ? Math.min(altura, teto / s) : altura
  return (
    <span ref={ref} className="lt-quadro" style={{ height: s ? h * s : undefined }}>
      {s > 0 && <iframe src={url} title="Prévia da página" loading="lazy" sandbox="allow-same-origin" scrolling={rolar ? 'yes' : 'no'} tabIndex={rolar ? 0 : -1}
        style={{ width: largura, height: h, transform: `scale(${s})`, pointerEvents: rolar ? 'auto' : 'none' }} />}
    </span>
  )
}

function Previa({ item, abrir }) {
  const midia = item.dados?.midia
  const pagina = item.tipo === 'pagina' && item.link && ehNossa(item.link) && !midia
  let dentro
  if (ehVideo(midia)) dentro = <video src={midia} muted playsInline preload="metadata" />
  else if (midia) dentro = <img src={midia} alt="" loading="lazy" />
  else if (pagina) dentro = <Quadro url={item.link} />
  else dentro = <span className="lt-sem">{item.tipo === 'pagina' && item.link ? host(item.link) : 'Sem arquivo ainda'}<small>{item.tipo === 'pagina' ? 'Abre em outra aba' : 'Em Editar, cole o link da imagem ou do vídeo'}</small></span>
  const temVisor = !!midia || pagina
  return (
    <button type="button" className={`lt-previa lt-previa--${item.tipo} ${temVisor ? '' : 'lt-previa--vazia'}`} onClick={() => (temVisor ? abrir(item) : item.link && window.open(item.link, '_blank', 'noopener'))}
      aria-label={temVisor ? `Ver ${item.titulo} em tamanho grande` : `Abrir ${item.titulo}`}>
      {dentro}
      {ehVideo(midia) && <i className="lt-play" aria-hidden="true" />}
    </button>
  )
}

// Tela cheia para ver o anúncio ou a página de perto
function Visor({ item, fechar }) {
  const [modo, setModo] = useState('celular')
  const midia = item.dados?.midia
  useEffect(() => {
    const f = (e) => { if (e.key === 'Escape') fechar() }
    window.addEventListener('keydown', f)
    return () => window.removeEventListener('keydown', f)
  }, [fechar])
  const pagina = !midia && item.link
  return (
    <div className="lt-visor" role="dialog" aria-modal="true" aria-label={item.titulo} onClick={fechar}>
      <div className={`lt-visor-caixa ${pagina ? `lt-visor-caixa--${modo}` : ''}`} onClick={(e) => e.stopPropagation()}>
        <header>
          <strong>{item.titulo}</strong>
          {pagina && (
            <span className="mc-periodo" role="group" aria-label="Tamanho da prévia">
              {[['celular', 'Celular'], ['pc', 'Computador']].map(([k, n]) => <button key={k} type="button" className={modo === k ? 'on' : ''} onClick={() => setModo(k)}>{n}</button>)}
            </span>
          )}
          {item.link && <a className="p-btn p-btn--mini" href={item.link} target="_blank" rel="noreferrer">Abrir ao vivo</a>}
          <button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={fechar}>Fechar</button>
        </header>
        <div className="lt-visor-corpo">
          {ehVideo(midia) ? <video src={midia} controls autoPlay playsInline />
            : midia ? <img src={midia} alt={item.titulo} />
              : <Quadro key={modo} url={item.link} largura={modo === 'pc' ? 1280 : 390} altura={modo === 'pc' ? 800 : 760} teto={Math.max(360, window.innerHeight * 0.94 - 130)} rolar />}
        </div>
        {pagina && <p className="jg-nota">Prévia com os scripts desligados, para o pixel não contar a sua visita. Animações e o teste ao vivo só rodam em "Abrir ao vivo".</p>}
      </div>
    </div>
  )
}

function Kpi({ rotulo, valor, nota, tom }) {
  return <div className={tom ? `lt-kpi--${tom}` : ''}><span>{rotulo}</span><b>{valor}</b>{nota && <small>{nota}</small>}</div>
}

function Formulario({ tipo, inicial, salvar, cancelar, apagar }) {
  const [f, setF] = useState(inicial)
  const [confirma, setConfirma] = useState(false)
  const campo = (k, rotulo, extra = {}) => <label className={`p-campo ${extra.largo ? 'lt-form-largo' : ''}`}>{rotulo}<input value={f[k] || ''} onChange={(e) => setF({ ...f, [k]: e.target.value })} {...(extra.props || {})} /></label>
  return (
    <form className="lt-form" onSubmit={(e) => { e.preventDefault(); salvar(f) }}>
      {campo('titulo', 'Nome', { props: { required: true, autoFocus: true } })}
      {campo('link', tipo === 'anuncio' ? 'Link de destino' : 'Link', { props: { placeholder: 'https://' } })}
      {tipo !== 'versao' && campo('midia', 'Imagem ou vídeo (link)', { props: { placeholder: 'https://…/arquivo.mp4' } })}
      {tipo === 'anuncio' && campo('formato', 'Formato', { props: { placeholder: 'Vídeo 9x16, 30 s' } })}
      {tipo === 'anuncio' && campo('meta_nome', 'Nome do anúncio no Meta', { props: { placeholder: 'igual ao do Gerenciador' } })}
      {campo('detalhe', 'Observação', { largo: true })}
      <div className="lt-form-botoes">
        <button className="p-btn p-btn--forte">Salvar</button>
        <button type="button" className="p-btn p-btn--fraco" onClick={cancelar}>Cancelar</button>
        {apagar && (confirma
          ? <button type="button" className="p-btn p-btn--perigo" onClick={apagar}>Confirmar que apaga</button>
          : <button type="button" className="p-btn p-btn--fraco" onClick={() => setConfirma(true)}>Apagar</button>)}
      </div>
    </form>
  )
}

// Anúncios, páginas e entregáveis em galeria (com prévia); versões em linha do tempo
function Itens({ tipo, itens, oferta, meta, recarregar, avisar }) {
  const estados = ST_ITEM[tipo]
  const [editando, setEditando] = useState(null) // id do item, ou 'novo'
  const [visor, setVisor] = useState(null)
  const ativos = itens.filter((i) => !FORA.includes(i.status)), fora = itens.filter((i) => FORA.includes(i.status))
  const numeros = (item) => {
    const chave = String(item.dados?.meta_nome || item.titulo).toLowerCase()
    const l = meta.filter((m) => String(m.ad_nome || '').toLowerCase().includes(chave))
    return l.length ? { gasto: somar(l, 'gasto'), cliques: somar(l, 'cliques'), imp: somar(l, 'impressoes'), compras: somar(l, 'compras') } : null
  }
  async function mudar(id, status) {
    const { error } = await supabase.from('lt_itens').update({ status, atualizado_em: new Date().toISOString() }).eq('id', id)
    if (error) avisar('Não salvou'); else recarregar()
  }
  async function salvar(item, f) {
    const dados = { ...(item?.dados || {}) }
    if (tipo !== 'versao') for (const k of ['midia', 'formato', 'meta_nome']) { const v = (f[k] || '').trim(); if (v) dados[k] = v; else delete dados[k] }
    const linha = { titulo: f.titulo.trim(), link: f.link?.trim() || null, detalhe: f.detalhe?.trim() || null, dados, atualizado_em: new Date().toISOString() }
    const { error } = item
      ? await supabase.from('lt_itens').update(linha).eq('id', item.id)
      : await supabase.from('lt_itens').insert({ ...linha, oferta, tipo, status: PADRAO[tipo], data: tipo === 'versao' ? hoje() : null, ordem: tipo === 'versao' ? -Math.round(Date.now() / 1000) : itens.length })
    if (error) avisar('Não salvou'); else { avisar('Salvo'); setEditando(null); recarregar() }
  }
  async function remover(id) {
    const { error } = await supabase.from('lt_itens').delete().eq('id', id)
    if (error) avisar('Não apagou'); else { setEditando(null); recarregar() }
  }
  const paraForm = (i) => ({ titulo: i.titulo, link: i.link || '', detalhe: i.detalhe || '', midia: i.dados?.midia || '', formato: i.dados?.formato || '', meta_nome: i.dados?.meta_nome || '' })

  const cartao = (i) => {
    const n = tipo === 'anuncio' ? numeros(i) : null
    if (editando === i.id) return <li key={i.id} className="lt-cartao lt-cartao--form"><Formulario tipo={tipo} inicial={paraForm(i)} salvar={(f) => salvar(i, f)} cancelar={() => setEditando(null)} apagar={() => remover(i.id)} /></li>
    return (
      <li key={i.id} className={`lt-cartao lt-cartao--${COR[i.status] || 'meio'}`}>
        <Previa item={i} abrir={setVisor} />
        <div className="lt-cartao-txt">
          <strong>{i.titulo}</strong>
          {i.dados?.formato && <span className="lt-tag">{i.dados.formato}</span>}
          {i.detalhe && <p>{i.detalhe}</p>}
          {n && <p className="lt-nums">{brl(n.gasto)} gastos, {num(n.cliques)} cliques ({pct(n.cliques, n.imp)}), {num(n.compras)} {n.compras === 1 ? 'compra' : 'compras'}{n.compras ? `, ${brl(n.gasto / n.compras)} cada` : ''}</p>}
        </div>
        <div className="lt-cartao-pe">
          <select className={`lt-pilula lt-pilula--${COR[i.status] || 'meio'}`} value={i.status} onChange={(e) => mudar(i.id, e.target.value)} aria-label={`Status de ${i.titulo}`}>{Object.entries(estados).map(([k, v]) => <option key={k} value={k}>{v}</option>)}</select>
          {i.link && <a className="p-btn p-btn--mini p-btn--fraco" href={i.link} target="_blank" rel="noreferrer">Abrir</a>}
          <button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => setEditando(i.id)}>Editar</button>
        </div>
      </li>
    )
  }
  const linha = (i) => (editando === i.id
    ? <li key={i.id} className="lt-versao lt-versao--form"><Formulario tipo={tipo} inicial={paraForm(i)} salvar={(f) => salvar(i, f)} cancelar={() => setEditando(null)} apagar={() => remover(i.id)} /></li>
    : (
      <li key={i.id} className="lt-versao">
        <time>{dataBR(i.data)}</time>
        <div><strong>{i.titulo}</strong>{i.detalhe && <p>{i.detalhe}</p>}</div>
        {i.link && <a className="lt-tag" href={i.link} target="_blank" rel="noreferrer">{i.dados?.commit || 'abrir'}</a>}
        <button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => setEditando(i.id)}>Editar</button>
      </li>
    ))

  return (
    <div className="lt-bloco">
      <div className="lt-bloco-topo">
        <p className="p-sub">{tipo === 'versao' ? 'O que mudou na oferta, da mais nova para a mais antiga.' : `${ativos.length} em uso${fora.length ? `, ${fora.length} fora` : ''}. Toque na prévia para ver em tamanho grande.`}</p>
        {editando !== 'novo' && <button type="button" className="p-btn p-btn--forte" onClick={() => setEditando('novo')}>{NOVO[tipo]}</button>}
      </div>
      {editando === 'novo' && <Formulario tipo={tipo} inicial={{ titulo: '' }} salvar={(f) => salvar(null, f)} cancelar={() => setEditando(null)} />}
      {itens.length === 0 && editando !== 'novo' && <p className="p-vazio">{VAZIO[tipo]}</p>}
      {tipo === 'versao'
        ? <ol className="lt-versoes">{itens.map(linha)}</ol>
        : (
          <>
            {ativos.length > 0 && <ul className={`lt-galeria lt-galeria--${tipo}`}>{ativos.map(cartao)}</ul>}
            {fora.length > 0 && (
              <details className="lt-fora">
                <summary>Descartados e pausados ({fora.length})</summary>
                <ul className={`lt-galeria lt-galeria--${tipo}`}>{fora.map(cartao)}</ul>
              </details>
            )}
          </>
        )}
      {visor && <Visor item={visor} fechar={() => setVisor(null)} />}
    </div>
  )
}

function Custos({ oferta, custos, gastoMeta, recarregar, avisar }) {
  const [f, setF] = useState({ data: hoje(), categoria: 'ferramenta', descricao: '', valor: '' })
  async function incluir(e) {
    e.preventDefault()
    const { error } = await supabase.from('lt_custos').insert({ oferta, data: f.data, categoria: f.categoria, descricao: f.descricao.trim() || null, valor: Number(f.valor) })
    if (error) avisar('Não salvou'); else { avisar('Custo lançado'); setF({ ...f, descricao: '', valor: '' }); recarregar() }
  }
  async function remover(id) {
    const { error } = await supabase.from('lt_custos').delete().eq('id', id)
    if (error) avisar('Não apagou'); else recarregar()
  }
  const porTipo = Object.entries(CATS).map(([k, n]) => [n, somar(custos.filter((c) => c.categoria === k), 'valor')]).filter(([, v]) => v > 0)
  return (
    <div className="lt-bloco lt-painel">
      <div className="lt-col">
        <div className="lt-kpis">
          <Kpi rotulo="Anúncio no Meta" valor={brl(gastoMeta)} nota="entra sozinho pela aba Meta" />
          <Kpi rotulo="Outros custos" valor={brl(somar(custos, 'valor'))} nota={porTipo.map(([n, v]) => `${n} ${brl(v)}`).join(', ') || 'nada lançado no período'} />
          <Kpi rotulo="Custo total no período" valor={brl(gastoMeta + somar(custos, 'valor'))} />
        </div>
        {custos.length > 0 ? (
          <table className="jg-tabela">
            <thead><tr><th>O que foi</th><th>Tipo</th><th>Data</th><th>Valor</th><th /></tr></thead>
            <tbody>{custos.map((c) => (
              <tr key={c.id}><td>{c.descricao || 'Sem descrição'}</td><td>{CATS[c.categoria]}</td><td>{dataBR(c.data)}</td><td>{brl(c.valor)}</td>
                <td><button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => remover(c.id)}>Apagar</button></td></tr>
            ))}</tbody>
          </table>
        ) : <p className="p-vazio">Nenhum custo lançado no período. Ferramenta, produção e taxa entram aqui; o gasto de anúncio vem do Meta.</p>}
      </div>
      <form className="lt-caixa lt-caixa--form" onSubmit={incluir}>
        <h3>Lançar custo</h3>
        <label className="p-campo">Data<input type="date" value={f.data} onChange={(e) => setF({ ...f, data: e.target.value })} required /></label>
        <label className="p-campo">Tipo<select value={f.categoria} onChange={(e) => setF({ ...f, categoria: e.target.value })}>{Object.entries(CATS).map(([k, v]) => <option key={k} value={k}>{v}</option>)}</select></label>
        <label className="p-campo">O que foi<input value={f.descricao} onChange={(e) => setF({ ...f, descricao: e.target.value })} placeholder="Ex.: gerador de vídeo" /></label>
        <label className="p-campo">Valor (R$)<input type="number" step="0.01" min="0" value={f.valor} onChange={(e) => setF({ ...f, valor: e.target.value })} required /></label>
        <button className="p-btn p-btn--forte">Lançar custo</button>
      </form>
    </div>
  )
}

function Meta({ oferta, meta, st, setSt, dias, recarregar, avisar }) {
  const [conta, setConta] = useState('')
  const [token, setToken] = useState('')
  const [filtro, setFiltro] = useState(oferta.meta_filtro || '')
  const [pixel, setPixel] = useState(oferta.pixel_id || '')
  const [verba, setVerba] = useState(oferta.verba_dia ?? '')
  const [ocupado, setOcupado] = useState(false)
  const chamar = async (body) => {
    setOcupado(true)
    const { data, error } = await supabase.functions.invoke('meta-ads', { body })
    setOcupado(false)
    if (error) return { ok: false, erro: 'A função do Meta não respondeu.' }
    return data || { ok: false, erro: 'Resposta vazia.' }
  }
  async function conectar(e) {
    e.preventDefault()
    const r = await chamar({ acao: 'conectar', conta, token })
    if (r.ok) { setSt(r); setToken(''); avisar('Conta do Meta conectada') } else avisar(r.erro || 'Não conectou', 6000)
  }
  async function desconectar() {
    const r = await chamar({ acao: 'desconectar' })
    if (r.ok) { setSt({ conectado: false }); avisar('Conta desconectada') }
  }
  async function salvarOferta(e) {
    e.preventDefault()
    const { error } = await supabase.from('lt_ofertas').update({ meta_filtro: filtro.trim() || null, pixel_id: pixel.trim() || null, verba_dia: verba === '' ? null : Number(verba), atualizado_em: new Date().toISOString() }).eq('id', oferta.id)
    if (error) avisar('Não salvou'); else { avisar('Salvo'); recarregar() }
  }
  async function sincronizar() {
    const r = await chamar({ acao: 'sincronizar', oferta: oferta.id, dias: dias || 90 })
    if (r.ok) { setSt({ ...st, ultima_leitura: r.ultima_leitura }); avisar(`${r.linhas} linhas lidas do Meta`); recarregar() } else avisar(r.erro || 'Não leu', 7000)
  }
  const porAnuncio = useMemo(() => {
    const m = {}
    for (const l of meta) {
      m[l.ad_id] ||= { id: l.ad_id, nome: l.ad_nome, campanha: l.campanha, gasto: 0, imp: 0, cliques: 0, lp: 0, ck: 0, compras: 0 }
      const a = m[l.ad_id]
      a.gasto += Number(l.gasto); a.imp += l.impressoes; a.cliques += l.cliques; a.lp += l.lp_views; a.ck += l.checkouts; a.compras += l.compras
    }
    return Object.values(m).sort((a, b) => b.gasto - a.gasto)
  }, [meta])
  return (
    <div className="lt-bloco lt-painel">
      <div className="lt-col">
        <div className="lt-caixa lt-conexao">
          <span className={`lt-pilula lt-pilula--${st?.conectado ? 'ok' : 'meio'}`}>{st?.conectado ? 'Conectado' : 'Não conectado'}</span>
          {st?.conectado
            ? <p>Conta {st.conta_nome || st.conta}{st.moeda ? ` (${st.moeda})` : ''}. Última leitura: {quando(st.ultima_leitura)}.</p>
            : <p>Cole o ID da conta de anúncios e um token de leitura. O token fica guardado no banco, fora do código, e esta tela nunca mostra ele de novo.</p>}
          {st?.conectado && (
            <div className="lt-form-botoes">
              <button type="button" className="p-btn p-btn--forte" onClick={sincronizar} disabled={ocupado}>{ocupado ? 'Lendo…' : 'Ler números do Meta agora'}</button>
              <button type="button" className="p-btn p-btn--fraco" onClick={desconectar} disabled={ocupado}>Desconectar</button>
            </div>
          )}
          {!st?.conectado && (
            <form className="lt-form" onSubmit={conectar}>
              <label className="p-campo">ID da conta de anúncios<input value={conta} onChange={(e) => setConta(e.target.value)} placeholder="só os números" inputMode="numeric" required /></label>
              <label className="p-campo">Token de leitura (ads_read)<input type="password" value={token} onChange={(e) => setToken(e.target.value)} autoComplete="off" required /></label>
              <div className="lt-form-botoes"><button className="p-btn p-btn--forte" disabled={ocupado}>{ocupado ? 'Conferindo…' : 'Conectar'}</button></div>
              <ol className="lt-passos lt-form-largo">
                <li>No Gerenciador de Negócios da BM Tavin Digital, abra Configurações do negócio, Usuários, Usuários do sistema.</li>
                <li>Crie um usuário do sistema, dê a ele a conta de anúncios e gere um token só com a permissão ads_read.</li>
                <li>O ID da conta aparece no Gerenciador de Anúncios, no seletor de contas.</li>
              </ol>
            </form>
          )}
        </div>
        {porAnuncio.length > 0 && (
          <table className="jg-tabela">
            <thead><tr><th>Anúncio no Meta</th><th>Gasto</th><th>Cliques</th><th>Viram a página</th><th>Checkout</th><th>Compras</th><th>Por compra</th></tr></thead>
            <tbody>{porAnuncio.map((a) => (
              <tr key={a.id}><td>{a.nome}<small className="lt-sub">{a.campanha}</small></td><td>{brl(a.gasto)}</td><td>{num(a.cliques)}</td><td>{num(a.lp)}</td><td>{num(a.ck)}</td><td>{num(a.compras)}</td><td>{a.compras ? brl(a.gasto / a.compras) : 'sem compra'}</td></tr>
            ))}</tbody>
          </table>
        )}
        {st?.conectado && porAnuncio.length === 0 && <p className="p-vazio">Nenhum número lido ainda para esta oferta no período.</p>}
      </div>
      <form className="lt-caixa lt-caixa--form" onSubmit={salvarOferta}>
        <h3>Como o Meta encontra esta oferta</h3>
        <label className="p-campo">Trecho do nome da campanha<input value={filtro} onChange={(e) => setFiltro(e.target.value)} placeholder="Ex.: PISCINA" /></label>
        <p className="jg-nota">Toda campanha com esse trecho no nome entra nesta oferta. Use o mesmo trecho em todas.</p>
        <label className="p-campo">Pixel da página<input value={pixel} onChange={(e) => setPixel(e.target.value)} inputMode="numeric" /></label>
        <label className="p-campo">Verba por dia (R$)<input type="number" step="0.01" min="0" value={verba} onChange={(e) => setVerba(e.target.value)} /></label>
        <button className="p-btn">Salvar</button>
      </form>
    </div>
  )
}

// Custo e receita dia a dia, em barras
function Dias({ meta, custos, vendas, dias }) {
  const serie = useMemo(() => {
    const m = {}
    const p = (d) => (m[d] ||= { d, gasto: 0, receita: 0, vendas: 0 })
    for (const l of meta) p(l.dia).gasto += Number(l.gasto)
    for (const c of custos) p(c.data).gasto += Number(c.valor)
    for (const v of vendas) { p(v.dia).receita += Number(v.receita); p(v.dia).vendas += v.vendas }
    const com = Object.keys(m).sort()
    if (!com.length) return []
    const n = dias || Math.min(60, Math.round((Date.now() - new Date(`${com[0]}T12:00:00`).getTime()) / 86400000) + 1)
    return Array.from({ length: n }, (_, i) => { const d = diasAtras(n - i); return m[d] || { d, gasto: 0, receita: 0, vendas: 0 } })
  }, [meta, custos, vendas, dias])
  if (!serie.length) return <p className="jg-nota">Ainda sem movimento no período. As barras aparecem com a primeira venda lançada ou a primeira leitura do Meta.</p>
  const max = Math.max(1, ...serie.map((s) => Math.max(s.gasto, s.receita)))
  return (
    <>
      <div className="lt-dias" role="img" aria-label="Custo e receita por dia">
        {serie.map((s) => (
          <span key={s.d} title={`${dataBR(s.d)}: ${brl(s.receita)} de receita (${s.vendas} ${s.vendas === 1 ? 'venda' : 'vendas'}), ${brl(s.gasto)} de custo`}>
            <i style={{ height: `${(s.gasto / max) * 100}%` }} /><b style={{ height: `${(s.receita / max) * 100}%` }} />
          </span>
        ))}
      </div>
      <div className="lt-dias-pe"><span>{dataBR(serie[0].d).slice(0, 5)}</span><span className="lt-legenda"><i />custo <b />receita</span><span>{dataBR(serie[serie.length - 1].d).slice(0, 5)}</span></div>
    </>
  )
}

function Visao({ oferta, itens, custos, vendas, meta, st, dias, recarregar, avisar, irSecao }) {
  const [v, setV] = useState({ dia: hoje(), vendas: '', receita: '' })
  const [notas, setNotas] = useState(oferta.notas || '')
  const gastoMeta = somar(meta, 'gasto'), outros = somar(custos, 'valor'), custo = gastoMeta + outros
  const nVendas = somar(vendas, 'vendas'), receita = somar(vendas, 'receita'), resultado = receita - custo
  const imp = somar(meta, 'impressoes'), cliques = somar(meta, 'cliques'), lp = somar(meta, 'lp_views'), ck = somar(meta, 'checkouts'), comprasMeta = somar(meta, 'compras')
  const tem = (tipo, estados) => itens.some((i) => i.tipo === tipo && estados.includes(i.status))
  const falta = [
    ['Página de vendas no ar', tem('pagina', ['no_ar']), 'paginas'],
    ['Checkout ligado', (oferta.planos || []).some((p) => p.checkout), 'paginas'],
    ['Pixel na página', !!oferta.pixel_id, 'meta'],
    ['Pelo menos um anúncio pronto', tem('anuncio', ['pronto', 'no_ar']), 'anuncios'],
    ['Conta do Meta conectada', !!st?.conectado, 'meta'],
    ['Campanha ligada à oferta', !!oferta.meta_filtro, 'meta'],
    ['Campanha no ar', oferta.status === 'no_ar', null],
    ['Primeira venda lançada', nVendas > 0, null],
  ]
  const feitos = falta.filter(([, ok]) => ok).length
  const etapas = [['Viram o anúncio', imp, null], ['Clicaram', cliques, imp], ['Viram a página', lp, cliques], ['Abriram o checkout', ck, lp], ['Compraram (pixel)', comprasMeta, ck]]
  async function lancar(e) {
    e.preventDefault()
    const { error } = await supabase.from('lt_vendas_dia').upsert({ oferta: oferta.id, dia: v.dia, vendas: Number(v.vendas), receita: Number(v.receita), atualizado_em: new Date().toISOString() }, { onConflict: 'oferta,dia' })
    if (error) avisar('Não salvou'); else { avisar('Vendas do dia salvas'); setV({ ...v, vendas: '', receita: '' }); recarregar() }
  }
  async function salvarNotas() {
    if (notas === (oferta.notas || '')) return
    const { error } = await supabase.from('lt_ofertas').update({ notas: notas.trim() || null, atualizado_em: new Date().toISOString() }).eq('id', oferta.id)
    if (error) avisar('Não salvou'); else avisar('Anotação salva')
  }
  return (
    <div className="lt-bloco">
      <div className="lt-kpis">
        <Kpi rotulo="Receita" valor={brl(receita)} nota={`${num(nVendas)} ${nVendas === 1 ? 'venda' : 'vendas'}`} />
        <Kpi rotulo="Custo total" valor={brl(custo)} nota={`${brl(gastoMeta)} em anúncio`} />
        <Kpi rotulo="Resultado" valor={brl(resultado)} nota={custo ? `retorno de ${(receita / custo).toLocaleString('pt-BR', { maximumFractionDigits: 2 })}x` : 'sem custo lançado'} tom={receita || custo ? (resultado >= 0 ? 'ok' : 'ruim') : null} />
        <Kpi rotulo="Custo por venda" valor={nVendas ? brl(custo / nVendas) : 'sem venda'} nota={nVendas ? `ticket médio ${brl(receita / nVendas)}` : 'aparece com a primeira venda'} />
        <Kpi rotulo="Custo por clique" valor={cliques ? brl(gastoMeta / cliques) : 'sem dado'} nota={imp ? `${pct(cliques, imp)} de quem viu clicou` : 'vem do Meta'} />
        <Kpi rotulo="Verba por dia" valor={oferta.verba_dia != null ? brl(oferta.verba_dia) : 'não definida'} nota="ajuste na aba Meta" />
      </div>
      <div className="lt-painel">
        <div className="lt-col">
          <div className="lt-caixa">
            <h3>Custo e receita por dia</h3>
            <Dias meta={meta} custos={custos} vendas={vendas} dias={dias} />
          </div>
          <div className="lt-caixa">
            <h3>Do anúncio até a compra</h3>
            {imp ? (
              <ul className="lt-funil">
                {etapas.map(([nome, n, base]) => (
                  <li key={nome}><span>{nome}</span><span className="lt-trilho"><i style={{ width: `${base ? Math.min(100, (n / base) * 100) : 100}%` }} /></span><b>{num(n)}</b><small>{base == null ? '' : pct(n, base)}</small></li>
                ))}
              </ul>
            ) : <p className="jg-nota">O funil aparece depois da primeira leitura do Meta (aba Meta).</p>}
          </div>
          {vendas.length > 0 && (
            <div className="lt-caixa">
              <h3>Vendas lançadas</h3>
              <table className="jg-tabela"><thead><tr><th>Dia</th><th>Vendas</th><th>Receita</th><th>Ticket médio</th></tr></thead>
                <tbody>{vendas.slice(0, 10).map((x) => <tr key={x.dia}><td>{dataBR(x.dia)}</td><td>{num(x.vendas)}</td><td>{brl(x.receita)}</td><td>{x.vendas ? brl(x.receita / x.vendas) : 'sem venda'}</td></tr>)}</tbody></table>
            </div>
          )}
        </div>
        <div className="lt-col">
          <div className="lt-caixa">
            <h3>O que falta para rodar <small>{feitos} de {falta.length}</small></h3>
            <div className="lt-progresso"><i style={{ width: `${(feitos / falta.length) * 100}%` }} /></div>
            <ul className="lt-falta">{falta.map(([t, ok, sec]) => (
              <li key={t} className={ok ? 'ok' : ''}><i aria-hidden="true">{ok ? '✓' : ''}</i><span>{t}</span>{!ok && sec && <button type="button" onClick={() => irSecao(sec)}>resolver</button>}</li>
            ))}</ul>
          </div>
          <form className="lt-caixa lt-caixa--form" onSubmit={lancar}>
            <h3>Lançar vendas do dia</h3>
            <label className="p-campo">Dia<input type="date" value={v.dia} onChange={(e) => setV({ ...v, dia: e.target.value })} required /></label>
            <div className="lt-dupla">
              <label className="p-campo">Vendas<input type="number" min="0" step="1" value={v.vendas} onChange={(e) => setV({ ...v, vendas: e.target.value })} required /></label>
              <label className="p-campo">Receita líquida (R$)<input type="number" min="0" step="0.01" value={v.receita} onChange={(e) => setV({ ...v, receita: e.target.value })} required /></label>
            </div>
            <button className="p-btn p-btn--forte">Lançar</button>
            <p className="jg-nota">Copie da Kiwify o total do dia já sem a taxa. Lançar o mesmo dia de novo substitui o valor.</p>
          </form>
          <label className="p-campo lt-caixa">Anotações da oferta<textarea rows={4} value={notas} onChange={(e) => setNotas(e.target.value)} onBlur={salvarNotas} /></label>
        </div>
      </div>
    </div>
  )
}

// ---------- Visitas: como cada pessoa andou pela página de vendas ----------
// A página manda um resumo por visita (função lt-visita): tempo, rolagem, seções vistas e cada clique com o nome do botão (atributo data-b).
// Os mesmos nomes vão para a Kiwify no parâmetro src dos botões de compra.
const PG_SECOES = [['topo', 'Topo'], ['teste', 'Teste grátis'], ['direto', 'Preço, os dois planos'], ['antes-depois', 'Antes e depois'], ['carta', 'Carta'], ['porque', 'Por que o cloro não age'],
  ['recebe', 'O app por dentro'], ['conversa', 'Perguntas e respostas'], ['galeria', 'Galeria'], ['planos', 'Quanto custa o chute'], ['escolha', 'Cartões de plano'], ['garantia', 'Garantia'],
  ['paraquem', 'Para quem é'], ['planob', 'Plano B'], ['resumo', 'Resumo da oferta'], ['duvidas', 'Dúvidas'], ['fim', 'Fechamento']]
const PG_BOTOES = {
  'topo-teste': 'Topo: Fazer o teste grátis', 'topo-ver-app': 'Topo: ou veja o app por dentro',
  'teste-tam-5000': 'Teste: 5.000 L', 'teste-tam-15000': 'Teste: 15.000 L', 'teste-tam-30000': 'Teste: 30.000 L', 'teste-tam-60000': 'Teste: 60.000 L', 'teste-volume': 'Teste: digitou o volume',
  'teste-agua-verde': 'Teste: água verde', 'teste-agua-turva': 'Teste: água turva', 'teste-agua-amarela': 'Teste: água amarelada', 'teste-quero-passo': 'Teste: Quero o passo a passo completo',
  'direto-basico': 'Comprar só o app, bloco de preço', 'direto-completo': 'Comprar o completo, bloco de preço',
  'planos-basico': 'Comprar só o app, seção de planos', 'planos-completo': 'Comprar o completo, seção de planos',
  'pares-dose-verde': 'Antes e depois: ver a dose, verde', 'pares-dose-turva': 'Antes e depois: ver a dose, turva', 'pares-dose-amarela': 'Antes e depois: ver a dose, amarelada', 'pares-conta-minha': 'Antes e depois: Fazer a conta da minha',
  'pares-ver-prints': 'Antes e depois: ver os prints', 'recebe-quanto-custa': 'App por dentro: Ver quanto custa', 'video-app': 'Vídeo do app tocou', 'planos-fonte': 'Planos: fonte do preço do piscineiro',
  'garantia-quero': 'Garantia: Quero testar por 7 dias', 'planob-quero': 'Plano B: Quero o app', 'resumo-quero': 'Resumo: Quero o app', 'fim-quero': 'Fechamento: Quero o app', 'fim-teste': 'Fechamento: voltar ao teste',
  'duvida-gratis-youtube': 'Dúvida: já tem grátis no YouTube', 'duvida-ja-joguei-cloro': 'Dúvida: já joguei cloro', 'duvida-doses-confiar': 'Dúvida: de onde vêm as doses', 'duvida-serve-minha': 'Dúvida: serve para a minha piscina',
  'duvida-tenho-piscineiro': 'Dúvida: tenho piscineiro', 'duvida-quanto-tempo': 'Dúvida: em quanto tempo clareia', 'duvida-custa-pouco': 'Dúvida: por que custa pouco', 'duvida-como-recebo': 'Dúvida: como recebo',
  'duvida-mensalidade': 'Dúvida: é mensalidade', 'duvida-reembolso': 'Dúvida: dinheiro de volta', 'duvida-email': 'Dúvida: e-mail de suporte',
  'fixo-ver-app': 'Barra fixa: Ver o app', 'fixo-ver-planos': 'Barra fixa: Ver planos', 'fixo-quero-app': 'Barra fixa: Quero o app',
  'rodape-email': 'Rodapé: e-mail', 'rodape-termos': 'Rodapé: termos', 'cookies-saiba': 'Cookies: Saiba mais', 'cookies-ok': 'Cookies: Entendi',
  // nomes usados até 30/12, antes de cada botão ter o seu
  cta_topo: 'Topo: botão principal (até 30/12)', cta_planos: 'Botão para os planos (até 30/12)', cta_recebe: 'Botão para o app por dentro (até 30/12)', cta_escolha: 'Botão para os cartões (até 30/12)', cta_direto: 'Botão para o preço (até 30/12)',
  plano_basico: 'Comprar só o app (até 30/12)', plano_completo: 'Comprar o completo (até 30/12)', teste: 'Mexeu no teste (até 30/12)', par_ver: 'Antes e depois: ver a dose (até 30/12)', video_app: 'Vídeo do app tocou (até 30/12)',
}
const ehCompra = (k) => /^(direto|planos)-(basico|completo)$/.test(k) || /^plano_/.test(k)
const nomeBotao = (k) => PG_BOTOES[k] || k
const mediana = (xs) => { if (!xs.length) return 0; const o = [...xs].sort((a, b) => a - b); const m = o.length >> 1; return o.length % 2 ? o[m] : (o[m - 1] + o[m]) / 2 }
const tempo = (s) => (s >= 60 ? `${Math.floor(s / 60)} min ${String(Math.round(s % 60)).padStart(2, '0')} s` : `${Math.round(s)} s`)

function Visitas({ oferta, dias }) {
  const [linhas, setLinhas] = useState(null)
  const [origem, setOrigem] = useState('anuncio')
  const [internas, setInternas] = useState(false)
  const [anuncio, setAnuncio] = useState('')
  useEffect(() => {
    let vivo = true
    setLinhas(null)
    const desde = dias ? new Date(Date.now() - dias * 86400000).toISOString() : '2000-01-01T00:00:00Z'
    supabase.from('lt_visitas')
      .select('sid,criado_em,utm_source,utm_content,veio_de_anuncio,dispositivo,tempo_s,rolagem,secoes,ultima_secao,cliques,trilha,usou_teste,foi_checkout,interno')
      .eq('oferta', oferta).gte('criado_em', desde).order('criado_em', { ascending: false }).limit(2000)
      .then(({ data, error }) => { if (vivo) setLinhas(error ? [] : data || []) })
    return () => { vivo = false }
  }, [oferta, dias])

  const anuncios = useMemo(() => [...new Set((linhas || []).map((l) => l.utm_content).filter(Boolean))].sort(), [linhas])
  const vis = useMemo(() => (linhas || []).filter((l) => (internas || !l.interno) && (origem === 'todas' || l.veio_de_anuncio || l.utm_source) && (!anuncio || l.utm_content === anuncio)), [linhas, internas, origem, anuncio])
  const r = useMemo(() => {
    const n = vis.length
    const viu = (l, s) => (l.secoes || []).some((x) => x[0] === s)
    const secoes = PG_SECOES.map(([k, nome]) => [k, nome, vis.filter((l) => viu(l, k)).length]).filter((x) => x[2] > 0 || ['topo', 'teste', 'direto', 'escolha'].includes(x[0]))
    const bot = {}
    for (const l of vis) for (const [k, q] of Object.entries(l.cliques || {})) { const b = (bot[k] ||= { k, visitas: 0, cliques: 0 }); b.visitas += 1; b.cliques += Number(q) || 0 }
    const botoes = Object.values(bot).sort((a, b) => b.visitas - a.visitas || b.cliques - a.cliques)
    return {
      n, secoes, botoes,
      tempo: mediana(vis.map((l) => l.tempo_s || 0)), rolagem: mediana(vis.map((l) => l.rolagem || 0)),
      teste: vis.filter((l) => l.usou_teste).length,
      preco: vis.filter((l) => viu(l, 'direto') || viu(l, 'escolha') || viu(l, 'planos')).length,
      compra: vis.filter((l) => l.foi_checkout).length,
    }
  }, [vis])

  if (!linhas) return <p className="p-vazio">Carregando…</p>
  const caminho = (l) => {
    const t = (l.trilha || []).length ? l.trilha : Object.keys(l.cliques || {}).map((k) => [k, null])
    return t.map(([k, s], i) => <span key={i} className={`lt-passo ${ehCompra(k) ? 'lt-passo--compra' : ''}`} title={k}>{nomeBotao(k)}{s != null ? <small>{tempo(s)}</small> : null}</span>)
  }
  return (
    <div className="lt-bloco">
      <div className="lt-bloco-topo">
        <p className="p-sub">Como cada pessoa andou pela página. Sem dado pessoal: só tempo, rolagem, seções vistas e cliques.</p>
        <div className="lt-visitas-filtros">
          <div className="mc-periodo" role="group" aria-label="Origem">
            <button type="button" className={origem === 'anuncio' ? 'on' : ''} aria-pressed={origem === 'anuncio'} onClick={() => setOrigem('anuncio')}>Só de anúncio</button>
            <button type="button" className={origem === 'todas' ? 'on' : ''} aria-pressed={origem === 'todas'} onClick={() => setOrigem('todas')}>Todas</button>
          </div>
          {anuncios.length > 0 && (
            <select className="lt-status" value={anuncio} onChange={(e) => setAnuncio(e.target.value)} aria-label="Anúncio">
              <option value="">Todos os anúncios</option>
              {anuncios.map((a) => <option key={a} value={a}>{a}</option>)}
            </select>
          )}
          <label className="lt-check"><input type="checkbox" checked={internas} onChange={(e) => setInternas(e.target.checked)} />Contar as minhas visitas</label>
        </div>
      </div>
      {r.n === 0 ? <p className="p-vazio">Nenhuma visita nesse filtro. A medição começou em 30/12 às 02h33 e conta uma linha por visita.</p> : (
        <>
          <div className="lt-kpis">
            <Kpi rotulo="Visitas" valor={num(r.n)} nota={origem === 'anuncio' ? 'vindas de anúncio' : 'de qualquer origem'} />
            <Kpi rotulo="Tempo na página" valor={tempo(r.tempo)} nota="mediana, com a aba aberta" />
            <Kpi rotulo="Até onde rolou" valor={`${Math.round(r.rolagem)}%`} nota="mediana da página" />
            <Kpi rotulo="Mexeu no teste grátis" valor={pct(r.teste, r.n)} nota={`${num(r.teste)} de ${num(r.n)}`} />
            <Kpi rotulo="Chegou ao preço" valor={pct(r.preco, r.n)} nota={`${num(r.preco)} de ${num(r.n)}`} />
            <Kpi rotulo="Clicou em comprar" valor={pct(r.compra, r.n)} nota={`${num(r.compra)} de ${num(r.n)}`} tom={r.compra ? 'ok' : null} />
          </div>
          <div className="lt-painel lt-painel--meio">
            <div className="lt-caixa">
              <h3>Até onde chegaram <small>seções na ordem da página</small></h3>
              <ul className="lt-funil">
                {r.secoes.map(([k, nome, q]) => (
                  <li key={k}><span>{nome}</span><span className="lt-trilho"><i style={{ width: `${(q / r.n) * 100}%` }} /></span><b>{num(q)}</b><small>{pct(q, r.n)}</small></li>
                ))}
              </ul>
              <p className="jg-nota">Conta quando a seção passa pelo meio da tela. A ordem da página mudou em 30/12: o teste e o preço subiram para logo depois do topo.</p>
            </div>
            <div className="lt-caixa">
              <h3>Cliques por botão <small>{num(r.botoes.length)} com clique</small></h3>
              {r.botoes.length === 0 ? <p className="jg-nota">Ninguém clicou em nada nesse filtro.</p> : (
                <table className="jg-tabela lt-botoes"><thead><tr><th>Botão</th><th>Visitas</th><th>Do total</th><th>Cliques</th></tr></thead>
                  <tbody>{r.botoes.map((b) => (
                    <tr key={b.k} className={ehCompra(b.k) ? 'lt-linha-compra' : ''}><td>{nomeBotao(b.k)}<small>{b.k}</small></td><td>{num(b.visitas)}</td><td>{pct(b.visitas, r.n)}</td><td>{num(b.cliques)}</td></tr>
                  ))}</tbody></table>
              )}
              <p className="jg-nota">O nome em cinza é o que chega na Kiwify no campo src quando a venda sai por aquele botão.</p>
            </div>
          </div>
          <div className="lt-caixa">
            <h3>Visita por visita <small>as {num(Math.min(40, vis.length))} mais recentes</small></h3>
            <div className="lt-rolar">
              <table className="jg-tabela lt-visitas"><thead><tr><th>Quando</th><th>Anúncio</th><th>Aparelho</th><th>Tempo</th><th>Rolou</th><th>Parou em</th><th>Caminho dos cliques</th></tr></thead>
                <tbody>{vis.slice(0, 40).map((l) => (
                  <tr key={l.sid}>
                    <td>{quando(l.criado_em)}{l.interno ? <small>sua</small> : null}</td>
                    <td>{l.utm_content || (l.veio_de_anuncio ? 'anúncio sem nome' : 'sem anúncio')}</td>
                    <td>{l.dispositivo || ''}</td>
                    <td>{tempo(l.tempo_s || 0)}</td>
                    <td>{l.rolagem || 0}%</td>
                    <td>{(PG_SECOES.find((x) => x[0] === l.ultima_secao) || [])[1] || l.ultima_secao || ''}</td>
                    <td><div className="lt-caminho">{caminho(l)}{!(l.trilha || []).length && !Object.keys(l.cliques || {}).length ? <span className="lt-passo lt-passo--nada">não clicou em nada</span> : null}</div></td>
                  </tr>
                ))}</tbody></table>
            </div>
          </div>
        </>
      )}
    </div>
  )
}

export default function LowTicket() {
  const { avisar } = usePainel() || { avisar: () => {} }
  const [ofertas, setOfertas] = useState(null)
  const [erro, setErro] = useState(false)
  const [sel, setSel] = useState(() => lembrado('lt-oferta', ''))
  const [secao, setSecao] = useState(() => lembrado('lt-secao', 'visao'))
  const [dias, setDias] = useState(28)
  const [d, setD] = useState({ itens: [], custos: [], vendas: [], meta: [] })
  const [st, setSt] = useState(null)
  const [nova, setNova] = useState(null)

  const carregarOfertas = useCallback(async () => {
    const { data, error } = await supabase.from('lt_ofertas').select('*').order('ordem').order('criado_em')
    if (error) { setErro(true); setOfertas([]); return }
    setOfertas(data || [])
  }, [])
  const oferta = useMemo(() => (ofertas || []).find((o) => o.id === sel) || (ofertas || [])[0] || null, [ofertas, sel])

  const carregar = useCallback(async () => {
    if (!oferta) return
    const desde = dias ? diasAtras(dias) : '2000-01-01'
    const [i, c, v, m] = await Promise.all([
      supabase.from('lt_itens').select('*').eq('oferta', oferta.id).order('ordem').order('criado_em'),
      supabase.from('lt_custos').select('*').eq('oferta', oferta.id).gte('data', desde).order('data', { ascending: false }),
      supabase.from('lt_vendas_dia').select('*').eq('oferta', oferta.id).gte('dia', desde).order('dia', { ascending: false }),
      supabase.from('lt_meta_dia').select('*').eq('oferta', oferta.id).gte('dia', desde),
    ])
    setD({ itens: i.data || [], custos: c.data || [], vendas: v.data || [], meta: m.data || [] })
  }, [oferta?.id, dias])

  useEffect(() => { carregarOfertas() }, [carregarOfertas])
  useEffect(() => { carregar() }, [carregar])
  useEffect(() => {
    supabase.functions.invoke('meta-ads', { body: { acao: 'status' } }).then(({ data }) => setSt(data?.ok ? data : { conectado: false })).catch(() => setSt({ conectado: false }))
  }, [])
  const recarregar = useCallback(() => { carregarOfertas(); carregar() }, [carregarOfertas, carregar])

  const escolher = (id) => { setSel(id); lembrar('lt-oferta', id) }
  const irSecao = (s) => { setSecao(s); lembrar('lt-secao', s) }
  async function mudarStatus(status) {
    const { error } = await supabase.from('lt_ofertas').update({ status, atualizado_em: new Date().toISOString() }).eq('id', oferta.id)
    if (error) avisar('Não salvou'); else carregarOfertas()
  }
  async function criar(e) {
    e.preventDefault()
    const id = nova.trim().toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')
    if (!id) return
    const { error } = await supabase.from('lt_ofertas').insert({ id, nome: nova.trim(), status: 'ideia', ordem: (ofertas || []).length })
    if (error) avisar('Não criou (já existe uma com esse nome?)', 5000); else { setNova(null); escolher(id); carregarOfertas() }
  }

  if (!ofertas) return <p className="p-vazio">Carregando…</p>
  if (erro) return <p className="p-vazio">A área de low ticket ainda não foi ligada no banco. Falta aplicar a migração 0026.</p>
  const porTipo = (t) => d.itens.filter((i) => i.tipo === t)
  const emUso = (t) => porTipo(t).filter((i) => !FORA.includes(i.status)).length
  return (
    <section className="lt">
      <div className="p-cab">
        <div><h1>Low ticket</h1><p className="p-sub">{ofertas.length} {ofertas.length === 1 ? 'oferta' : 'ofertas'}. Cada uma com anúncios, páginas, versões, custos e os números do Meta.</p></div>
        <div className="mc-periodo" role="group" aria-label="Período">
          {[7, 14, 28, 0].map((n) => <button key={n} type="button" className={dias === n ? 'on' : ''} aria-pressed={dias === n} onClick={() => setDias(n)}>{n ? `${n} dias` : 'Tudo'}</button>)}
        </div>
      </div>

      <div className="lt-ofertas" role="tablist" aria-label="Ofertas">
        {ofertas.map((o) => (
          <button key={o.id} type="button" role="tab" aria-selected={oferta?.id === o.id} className={`lt-oferta ${oferta?.id === o.id ? 'on' : ''}`} onClick={() => escolher(o.id)}>
            <strong>{o.nome}</strong><span className={`lt-pilula lt-pilula--${o.status === 'no_ar' ? 'ok' : ['pausada', 'encerrada'].includes(o.status) ? 'off' : 'meio'}`}>{ST_OFERTA[o.status]}</span>
          </button>
        ))}
        {nova === null
          ? <button type="button" className="lt-oferta lt-oferta--nova" onClick={() => setNova('')}>Nova oferta</button>
          : <form className="lt-oferta lt-oferta--form" onSubmit={criar}><input value={nova} onChange={(e) => setNova(e.target.value)} placeholder="Nome da oferta" autoFocus required /><button className="p-btn p-btn--mini p-btn--forte">Criar</button><button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => setNova(null)}>Cancelar</button></form>}
      </div>

      {!oferta && <p className="p-vazio">Nenhuma oferta ainda. Crie a primeira.</p>}
      {oferta && (
        <article className="lt-oferta-card">
          <header className="lt-cab">
            <div>
              <h2>{oferta.nome}</h2>
              <div className="lt-planos">
                {(oferta.planos || []).map((p) => <span key={p.nome} className="lt-tag">{p.nome}: {brl(p.preco)}</span>)}
                {oferta.pagina_url && <span className="lt-tag">{host(oferta.pagina_url)}{caminho(oferta.pagina_url)}</span>}
              </div>
            </div>
            <div className="lt-cab-acoes">
              {oferta.pagina_url && <a href={oferta.pagina_url} target="_blank" rel="noreferrer" className="p-btn">Abrir página</a>}
              {(oferta.planos || []).filter((p) => p.checkout).map((p) => <a key={p.nome} href={p.checkout} target="_blank" rel="noreferrer" className="p-btn p-btn--fraco">Checkout {p.nome}</a>)}
              <select className="lt-status" value={oferta.status} onChange={(e) => mudarStatus(e.target.value)} aria-label="Status da oferta">
                {Object.entries(ST_OFERTA).map(([k, v]) => <option key={k} value={k}>{v}</option>)}
              </select>
            </div>
          </header>
          <nav className="lt-secoes" aria-label="Partes da oferta">
            {SECOES.map(([k, nome]) => (
              <button key={k} type="button" className={secao === k ? 'on' : ''} aria-current={secao === k ? 'page' : undefined} onClick={() => irSecao(k)}>
                {nome}{TIPO[k] ? <small>{TIPO[k] === 'versao' ? porTipo('versao').length : emUso(TIPO[k])}</small> : null}
              </button>
            ))}
          </nav>
          {secao === 'visao' && <Visao key={oferta.id} oferta={oferta} itens={d.itens} custos={d.custos} vendas={d.vendas} meta={d.meta} st={st} dias={dias} recarregar={recarregar} avisar={avisar} irSecao={irSecao} />}
          {TIPO[secao] && <Itens key={`${oferta.id}-${secao}`} tipo={TIPO[secao]} itens={porTipo(TIPO[secao])} oferta={oferta.id} meta={d.meta} recarregar={carregar} avisar={avisar} />}
          {secao === 'visitas' && <Visitas key={`${oferta.id}-visitas`} oferta={oferta.id} dias={dias} />}
          {secao === 'custos' && <Custos oferta={oferta.id} custos={d.custos} gastoMeta={somar(d.meta, 'gasto')} recarregar={carregar} avisar={avisar} />}
          {secao === 'meta' && <Meta key={oferta.id} oferta={oferta} meta={d.meta} st={st} setSt={setSt} dias={dias} recarregar={recarregar} avisar={avisar} />}
        </article>
      )}
    </section>
  )
}
