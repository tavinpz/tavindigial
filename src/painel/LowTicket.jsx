import { useCallback, useEffect, useMemo, useState } from 'react'
import { supabase } from '../lib/supabase'
import { usePainel } from './Painel'

// Low ticket: uma oferta por vez, com tudo dela no mesmo lugar.
// Visão (dinheiro e o que falta) · Anúncios · Páginas · Entregáveis · Versões · Custos · Meta.
// Os números de anúncio vêm do Meta (função meta-ads); as vendas você lança a partir da Kiwify.
const ST_OFERTA = { ideia: 'Ideia', montando: 'Montando', pronta: 'Pronta para subir', no_ar: 'No ar', pausada: 'Pausada', encerrada: 'Encerrada' }
const SECOES = [['visao', 'Visão'], ['anuncios', 'Anúncios'], ['paginas', 'Páginas'], ['entregaveis', 'Entregáveis'], ['versoes', 'Versões'], ['custos', 'Custos'], ['meta', 'Meta']]
const TIPO = { anuncios: 'anuncio', paginas: 'pagina', entregaveis: 'entregavel', versoes: 'versao' }
const ST_ITEM = {
  anuncio: { rascunho: 'Rascunho', producao: 'Em produção', pronto: 'Pronto', no_ar: 'No ar', pausado: 'Pausado', reprovado: 'Reprovado' },
  pagina: { producao: 'Em produção', no_ar: 'No ar', fora: 'Fora do ar' },
  entregavel: { falta: 'Falta fazer', producao: 'Em produção', pronto: 'Pronto' },
  versao: { feito: 'Publicada' },
}
const PADRAO = { anuncio: 'producao', pagina: 'no_ar', entregavel: 'pronto', versao: 'feito' }
const VAZIO = { anuncio: 'Nenhum anúncio cadastrado.', pagina: 'Nenhuma página cadastrada.', entregavel: 'Nenhum entregável cadastrado.', versao: 'Nenhuma versão registrada.' }
const CATS = { ferramenta: 'Ferramenta', producao: 'Produção', taxa: 'Taxa', trafego: 'Tráfego fora do Meta', outro: 'Outro' }

const brl = (n) => Number(n || 0).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })
const num = (n) => Number(n || 0).toLocaleString('pt-BR')
const pct = (a, b) => (b ? `${((a / b) * 100).toLocaleString('pt-BR', { maximumFractionDigits: 1 })}%` : 'sem dado')
const hoje = () => new Date().toLocaleDateString('en-CA', { timeZone: 'America/Sao_Paulo' })
const diasAtras = (d) => new Date(Date.now() - (d - 1) * 86400000).toLocaleDateString('en-CA', { timeZone: 'America/Sao_Paulo' })
const dataBR = (iso) => (iso ? iso.split('-').reverse().join('/') : '')
const quando = (iso) => (iso ? new Date(iso).toLocaleString('pt-BR', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' }) : 'nunca')
const lembrar = (k, v) => { try { localStorage.setItem(k, v) } catch { /* sem storage */ } }
const lembrado = (k, padrao) => { try { return localStorage.getItem(k) || padrao } catch { return padrao } }
const somar = (linhas, campo) => linhas.reduce((a, l) => a + Number(l[campo] || 0), 0)

const FORA = ['reprovado', 'pausado', 'fora']
// O que foi descartado fica guardado, mas recolhido, para a lista mostrar primeiro o que está valendo
function Recolher({ fechado, titulo, children }) {
  if (!fechado) return children
  return <details className="lt-fora"><summary>{titulo}</summary>{children}</details>
}

function Kpi({ rotulo, valor, nota }) {
  return <div><b>{valor}</b><span>{rotulo}</span>{nota && <small>{nota}</small>}</div>
}

// Lista de anúncios, páginas, entregáveis ou versões: mudar status, abrir o link, incluir e apagar
function Itens({ tipo, itens, oferta, meta, recarregar, avisar }) {
  const estados = ST_ITEM[tipo]
  const [novo, setNovo] = useState(null)
  const [apagar, setApagar] = useState(null)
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
  async function incluir(e) {
    e.preventDefault()
    const { error } = await supabase.from('lt_itens').insert({
      oferta, tipo, titulo: novo.titulo.trim(), link: novo.link?.trim() || null, detalhe: novo.detalhe?.trim() || null,
      status: novo.status || PADRAO[tipo], data: tipo === 'versao' ? hoje() : null,
      dados: tipo === 'anuncio' ? { formato: novo.formato || '', meta_nome: novo.meta_nome || '' } : {},
    })
    if (error) avisar('Não salvou'); else { avisar('Incluído'); setNovo(null); recarregar() }
  }
  async function remover(id) {
    const { error } = await supabase.from('lt_itens').delete().eq('id', id)
    if (error) avisar('Não apagou'); else { setApagar(null); recarregar() }
  }
  return (
    <div className="lt-bloco">
      {itens.length === 0 && <p className="p-vazio">{VAZIO[tipo]}</p>}
      {[ativos, fora].map((grupo, g) => grupo.length > 0 && (
        <Recolher key={g} fechado={g === 1} titulo={`Descartados e pausados (${fora.length})`}>
        <ul className="lt-lista">
          {grupo.map((i) => {
            const n = tipo === 'anuncio' ? numeros(i) : null
            return (
              <li key={i.id} className={`lt-item lt-item--${i.status}`}>
                <div className="lt-item-txt">
                  <strong>{i.link ? <a href={i.link} target="_blank" rel="noreferrer">{i.titulo}</a> : i.titulo}</strong>
                  {(i.dados?.formato || i.data) && <span className="lt-tag">{i.dados?.formato || dataBR(i.data)}</span>}
                  {i.dados?.commit && <span className="lt-tag">{i.dados.commit}</span>}
                  {i.detalhe && <p>{i.detalhe}</p>}
                  {n && <p className="lt-nums">{brl(n.gasto)} gastos, {num(n.cliques)} cliques ({pct(n.cliques, n.imp)}), {num(n.compras)} {n.compras === 1 ? 'compra' : 'compras'}{n.compras ? `, ${brl(n.gasto / n.compras)} por compra` : ''}</p>}
                </div>
                <div className="lt-item-acoes">
                  {Object.keys(estados).length > 1 && (
                    <select value={i.status} onChange={(e) => mudar(i.id, e.target.value)} aria-label={`Status de ${i.titulo}`}>
                      {Object.entries(estados).map(([k, v]) => <option key={k} value={k}>{v}</option>)}
                    </select>
                  )}
                  {apagar === i.id
                    ? <button type="button" className="p-btn p-btn--mini p-btn--perigo" onClick={() => remover(i.id)}>Confirmar</button>
                    : <button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => setApagar(i.id)}>Apagar</button>}
                </div>
              </li>
            )
          })}
        </ul>
        </Recolher>
      ))}
      {novo ? (
        <form className="lt-form" onSubmit={incluir}>
          <label className="p-campo">Nome<input value={novo.titulo} onChange={(e) => setNovo({ ...novo, titulo: e.target.value })} required autoFocus /></label>
          <label className="p-campo">Link<input value={novo.link || ''} onChange={(e) => setNovo({ ...novo, link: e.target.value })} placeholder="https://" /></label>
          {tipo === 'anuncio' && <label className="p-campo">Formato<input value={novo.formato || ''} onChange={(e) => setNovo({ ...novo, formato: e.target.value })} placeholder="Vídeo 9x16, 30 s" /></label>}
          {tipo === 'anuncio' && <label className="p-campo">Nome do anúncio no Meta<input value={novo.meta_nome || ''} onChange={(e) => setNovo({ ...novo, meta_nome: e.target.value })} placeholder="igual ao do Gerenciador" /></label>}
          <label className="p-campo lt-form-largo">Observação<input value={novo.detalhe || ''} onChange={(e) => setNovo({ ...novo, detalhe: e.target.value })} /></label>
          <div className="lt-form-botoes"><button className="p-btn p-btn--forte">Salvar</button><button type="button" className="p-btn p-btn--fraco" onClick={() => setNovo(null)}>Cancelar</button></div>
        </form>
      ) : <button type="button" className="p-btn" onClick={() => setNovo({ titulo: '' })}>Incluir</button>}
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
  return (
    <div className="lt-bloco">
      <div className="jg-nums">
        <Kpi rotulo="anúncio no Meta (automático)" valor={brl(gastoMeta)} />
        <Kpi rotulo="outros custos lançados" valor={brl(somar(custos, 'valor'))} />
        <Kpi rotulo="custo total no período" valor={brl(gastoMeta + somar(custos, 'valor'))} />
      </div>
      <form className="lt-form" onSubmit={incluir}>
        <label className="p-campo">Data<input type="date" value={f.data} onChange={(e) => setF({ ...f, data: e.target.value })} required /></label>
        <label className="p-campo">Tipo<select value={f.categoria} onChange={(e) => setF({ ...f, categoria: e.target.value })}>{Object.entries(CATS).map(([k, v]) => <option key={k} value={k}>{v}</option>)}</select></label>
        <label className="p-campo">O que foi<input value={f.descricao} onChange={(e) => setF({ ...f, descricao: e.target.value })} placeholder="Ex.: gerador de vídeo" /></label>
        <label className="p-campo">Valor (R$)<input type="number" step="0.01" min="0" value={f.valor} onChange={(e) => setF({ ...f, valor: e.target.value })} required /></label>
        <div className="lt-form-botoes"><button className="p-btn p-btn--forte">Lançar custo</button></div>
      </form>
      {custos.length > 0 && (
        <table className="jg-tabela">
          <thead><tr><th>O que foi</th><th>Tipo</th><th>Data</th><th>Valor</th><th /></tr></thead>
          <tbody>{custos.map((c) => (
            <tr key={c.id}><td>{c.descricao || 'Sem descrição'}</td><td>{CATS[c.categoria]}</td><td>{dataBR(c.data)}</td><td>{brl(c.valor)}</td>
              <td><button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => remover(c.id)}>Apagar</button></td></tr>
          ))}</tbody>
        </table>
      )}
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
    <div className="lt-bloco">
      <div className="lt-conexao">
        <span className={`jg-status ${st?.conectado ? 'jg-status--publicado' : 'jg-status--teste'}`}>{st?.conectado ? 'Conectado' : 'Não conectado'}</span>
        {st?.conectado
          ? <p>Conta {st.conta_nome || st.conta}{st.moeda ? ` (${st.moeda})` : ''}. Última leitura: {quando(st.ultima_leitura)}.</p>
          : <p>Cole aqui o ID da conta de anúncios e um token de leitura. O token fica guardado no banco, fora do código, e esta tela nunca mostra ele de novo.</p>}
        {st?.conectado && <div className="lt-form-botoes">
          <button type="button" className="p-btn p-btn--forte" onClick={sincronizar} disabled={ocupado}>{ocupado ? 'Lendo…' : 'Ler números do Meta agora'}</button>
          <button type="button" className="p-btn p-btn--fraco" onClick={desconectar} disabled={ocupado}>Desconectar</button>
        </div>}
      </div>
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
      <form className="lt-form" onSubmit={salvarOferta}>
        <label className="p-campo">Trecho do nome da campanha<input value={filtro} onChange={(e) => setFiltro(e.target.value)} placeholder="Ex.: PISCINA" /></label>
        <label className="p-campo">Pixel da página<input value={pixel} onChange={(e) => setPixel(e.target.value)} inputMode="numeric" /></label>
        <label className="p-campo">Verba por dia (R$)<input type="number" step="0.01" min="0" value={verba} onChange={(e) => setVerba(e.target.value)} /></label>
        <div className="lt-form-botoes"><button className="p-btn">Salvar</button></div>
        <p className="jg-nota lt-form-largo">Toda campanha que tiver esse trecho no nome entra nesta oferta. Use o mesmo trecho em todas as campanhas dela.</p>
      </form>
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
  )
}

function Visao({ oferta, itens, custos, vendas, meta, st, recarregar, avisar }) {
  const [v, setV] = useState({ dia: hoje(), vendas: '', receita: '' })
  const [notas, setNotas] = useState(oferta.notas || '')
  const gastoMeta = somar(meta, 'gasto'), outros = somar(custos, 'valor'), custo = gastoMeta + outros
  const nVendas = somar(vendas, 'vendas'), receita = somar(vendas, 'receita')
  const imp = somar(meta, 'impressoes'), cliques = somar(meta, 'cliques'), lp = somar(meta, 'lp_views'), ck = somar(meta, 'checkouts'), comprasMeta = somar(meta, 'compras')
  const tem = (tipo, estados) => itens.some((i) => i.tipo === tipo && estados.includes(i.status))
  const falta = [
    ['Página de vendas no ar', tem('pagina', ['no_ar'])],
    ['Checkout ligado', (oferta.planos || []).some((p) => p.checkout)],
    ['Pixel na página', !!oferta.pixel_id],
    ['Pelo menos um anúncio pronto', tem('anuncio', ['pronto', 'no_ar'])],
    ['Conta do Meta conectada', !!st?.conectado],
    ['Campanha ligada à oferta', !!oferta.meta_filtro],
    ['Campanha no ar', oferta.status === 'no_ar'],
    ['Primeira venda lançada', nVendas > 0],
  ]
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
      <div className="jg-nums">
        <Kpi rotulo="receita" valor={brl(receita)} nota={`${num(nVendas)} ${nVendas === 1 ? 'venda' : 'vendas'}`} />
        <Kpi rotulo="custo total" valor={brl(custo)} nota={`${brl(gastoMeta)} em anúncio`} />
        <Kpi rotulo="resultado" valor={brl(receita - custo)} nota={custo ? `retorno de ${(receita / custo).toLocaleString('pt-BR', { maximumFractionDigits: 2 })}x` : 'sem custo lançado'} />
        <Kpi rotulo="custo por venda" valor={nVendas ? brl(custo / nVendas) : 'sem venda'} nota={nVendas ? `ticket médio ${brl(receita / nVendas)}` : ''} />
      </div>
      <div className="lt-duas">
        <div className="lt-caixa">
          <h3>Do anúncio até a compra</h3>
          {imp ? (
            <ul className="lt-funil">
              <li><span>Viram o anúncio</span><b>{num(imp)}</b></li>
              <li><span>Clicaram</span><b>{num(cliques)}</b><small>{pct(cliques, imp)}</small></li>
              <li><span>Viram a página</span><b>{num(lp)}</b><small>{pct(lp, cliques)}</small></li>
              <li><span>Abriram o checkout</span><b>{num(ck)}</b><small>{pct(ck, lp)}</small></li>
              <li><span>Compraram (pixel)</span><b>{num(comprasMeta)}</b><small>{pct(comprasMeta, ck)}</small></li>
            </ul>
          ) : <p className="jg-nota">Os números aparecem depois da primeira leitura do Meta (aba Meta).</p>}
        </div>
        <div className="lt-caixa">
          <h3>O que falta para rodar</h3>
          <ul className="lt-falta">{falta.map(([t, ok]) => <li key={t} className={ok ? 'ok' : ''}><i aria-hidden="true">{ok ? '✓' : ''}</i>{t}</li>)}</ul>
        </div>
      </div>
      <form className="lt-form" onSubmit={lancar}>
        <label className="p-campo">Dia<input type="date" value={v.dia} onChange={(e) => setV({ ...v, dia: e.target.value })} required /></label>
        <label className="p-campo">Vendas no dia<input type="number" min="0" step="1" value={v.vendas} onChange={(e) => setV({ ...v, vendas: e.target.value })} required /></label>
        <label className="p-campo">Receita líquida (R$)<input type="number" min="0" step="0.01" value={v.receita} onChange={(e) => setV({ ...v, receita: e.target.value })} required /></label>
        <div className="lt-form-botoes"><button className="p-btn p-btn--forte">Lançar vendas do dia</button></div>
        <p className="jg-nota lt-form-largo">Copie da Kiwify o total do dia já sem a taxa. Lançar o mesmo dia de novo substitui o valor.</p>
      </form>
      <label className="p-campo">Anotações da oferta<textarea rows={3} value={notas} onChange={(e) => setNotas(e.target.value)} onBlur={salvarNotas} /></label>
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
            <strong>{o.nome}</strong><span className={`jg-status ${o.status === 'no_ar' ? 'jg-status--publicado' : o.status === 'pronta' ? 'jg-status--teste' : ''}`}>{ST_OFERTA[o.status]}</span>
          </button>
        ))}
        {nova === null
          ? <button type="button" className="lt-oferta lt-oferta--nova" onClick={() => setNova('')}>Nova oferta</button>
          : <form className="lt-oferta lt-oferta--form" onSubmit={criar}><input value={nova} onChange={(e) => setNova(e.target.value)} placeholder="Nome da oferta" autoFocus required /><button className="p-btn p-btn--mini p-btn--forte">Criar</button><button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => setNova(null)}>Cancelar</button></form>}
      </div>

      {!oferta && <p className="p-vazio">Nenhuma oferta ainda. Crie a primeira.</p>}
      {oferta && (
        <article className="jg-card">
          <header className="jg-cab">
            <div>
              <h2>{oferta.nome}</h2>
              <div className="lt-planos">
                {(oferta.planos || []).map((p) => <span key={p.nome} className="lt-tag">{p.nome}: {brl(p.preco)}</span>)}
                {oferta.verba_dia != null && <span className="lt-tag">verba {brl(oferta.verba_dia)} por dia</span>}
              </div>
            </div>
            <div className="jg-links">
              {oferta.pagina_url && <a href={oferta.pagina_url} target="_blank" rel="noreferrer" className="p-btn p-btn--mini">Abrir página</a>}
              {(oferta.planos || []).filter((p) => p.checkout).map((p) => <a key={p.nome} href={p.checkout} target="_blank" rel="noreferrer" className="p-btn p-btn--mini p-btn--fraco">Checkout {p.nome}</a>)}
              <select className="lt-status" value={oferta.status} onChange={(e) => mudarStatus(e.target.value)} aria-label="Status da oferta">
                {Object.entries(ST_OFERTA).map(([k, v]) => <option key={k} value={k}>{v}</option>)}
              </select>
            </div>
          </header>
          <nav className="lt-secoes" aria-label="Partes da oferta">
            {SECOES.map(([k, nome]) => (
              <button key={k} type="button" className={secao === k ? 'on' : ''} aria-current={secao === k ? 'page' : undefined} onClick={() => irSecao(k)}>
                {nome}{TIPO[k] ? <small>{porTipo(TIPO[k]).length}</small> : null}
              </button>
            ))}
          </nav>
          {secao === 'visao' && <Visao key={oferta.id} oferta={oferta} itens={d.itens} custos={d.custos} vendas={d.vendas} meta={d.meta} st={st} recarregar={recarregar} avisar={avisar} />}
          {TIPO[secao] && <Itens key={`${oferta.id}-${secao}`} tipo={TIPO[secao]} itens={porTipo(TIPO[secao])} oferta={oferta.id} meta={d.meta} recarregar={carregar} avisar={avisar} />}
          {secao === 'custos' && <Custos oferta={oferta.id} custos={d.custos} gastoMeta={somar(d.meta, 'gasto')} recarregar={carregar} avisar={avisar} />}
          {secao === 'meta' && <Meta key={oferta.id} oferta={oferta} meta={d.meta} st={st} setSt={setSt} dias={dias} recarregar={recarregar} avisar={avisar} />}
        </article>
      )}
    </section>
  )
}
