import { useCallback, useEffect, useMemo, useState } from 'react'
import { supabase } from '../lib/supabase'
import { usePainel } from './Painel'
import { CANAIS } from './canais'
import { ehPost, nomeArquivo, deitado } from './Videos'

// Postagens: o que falta postar em cada conta, de todos os canais, numa tela só.
// Filtra por rede e agrupa por marca (cada canal com as contas dele) ou por rede (todas as contas de TikTok juntas, etc.).
// O TikTok e o Instagram manual se marcam como postados aqui; o YouTube abre o canal (lá ele sobe e programa sozinho).
const FUSO = 'America/Sao_Paulo'
const REDES = [
  { k: 'yt', nome: 'YouTube', campo: 'youtube' },
  { k: 'tt', nome: 'TikTok', campo: 'tiktok' },
  { k: 'ig', nome: 'Instagram', campo: 'instagram' },
]
const COLS = 'id,canal,numero,titulo,yt_titulo,video_url,capa_url,formato,duracao,publicar_em,yt_status,yt_programado_para,tt_status,tt_programado_para,tt_legenda,ig_status,ig_agendado_para,ig_legenda'

const hora = (iso) => new Date(iso).toLocaleString('pt-BR', { timeZone: FUSO, weekday: 'short', day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' })
const fimDeHoje = () => { const d = new Date(Date.now() - 3 * 3600000); d.setUTCHours(23, 59, 59, 999); return d.getTime() + 3 * 3600000 }
const num = (v) => `#${String(v.numero ?? (v.id.match(/v(\d+)/)?.[1] || '')).padStart(3, '0')}`
const arquivo = (v) => (ehPost(v) ? v.capa_url : v.video_url)
const baixar = (v) => (arquivo(v) ? `${arquivo(v)}?download=${encodeURIComponent(nomeArquivo(v))}` : null)

// Situação numa rede: falta | programado | postado
function situacao(v, k) {
  if (k === 'ig') {
    const s = v.ig_status
    return { s: s === 'publicado' ? 'postado' : ['programado', 'agendado', 'processando'].includes(s) ? 'programado' : 'falta', quando: v.ig_agendado_para }
  }
  if (k === 'yt') {
    const s = v.yt_status
    return { s: s === 'postado' ? 'postado' : ['programado', 'agendado'].includes(s) ? 'programado' : 'falta', quando: v.yt_programado_para }
  }
  const s = v.tt_status
  return { s: s === 'postado' ? 'postado' : s === 'programado' ? 'programado' : 'falta', quando: v.tt_programado_para }
}
// Redes em que o vídeo vai, conforme as contas que o canal tem
const redesDoVideo = (v, canal) => REDES.filter((r) => canal?.[r.campo] && (r.k !== 'ig' || !deitado(v)) && (!ehPost(v) || r.k === 'ig'))
const legenda = (v, k) => (k === 'tt' ? v.tt_legenda : k === 'ig' ? v.ig_legenda : v.yt_titulo || v.titulo) || ''
const handle = (canal, r) => { const h = String(canal?.[r.campo] || '').trim(); return h.startsWith('@') ? h : `@${h}` }

function Copiar({ texto }) {
  const { avisar } = usePainel()
  const [ok, setOk] = useState(false)
  async function copiar() {
    try { await navigator.clipboard.writeText(texto); setOk(true); setTimeout(() => setOk(false), 1500) } catch { avisar('Não consegui copiar') }
  }
  return <button type="button" className="p-btn p-btn--mini" onClick={copiar} disabled={!texto}>{ok ? 'Copiado ✓' : 'Copiar legenda'}</button>
}

function Item({ v, r, canal, marcar, ocupado, irCanal }) {
  const st = situacao(v, r.k)
  const url = baixar(v)
  const atrasado = st.s === 'falta' && v.publicar_em && new Date(v.publicar_em).getTime() < Date.now()
  return (
    <li className={`pg-item pg-${st.s}`}>
      <div className="pg-item-txt">
        <strong>{num(v)} {v.yt_titulo || v.titulo || v.id}</strong>
        <small>
          {st.s === 'programado' && st.quando ? `Programado ${hora(st.quando)}`
            : st.s === 'postado' ? 'Postado'
            : v.publicar_em ? `${atrasado ? 'Era para ' : 'Planejado '}${hora(v.publicar_em)}` : 'Sem data'}
        </small>
      </div>
      {st.s === 'falta' && (
        <div className="pg-acoes">
          {url && <a className="p-btn p-btn--mini" href={url}>Baixar</a>}
          {r.k !== 'yt' && <Copiar texto={legenda(v, r.k)} />}
          {r.k === 'yt'
            ? <button type="button" className="p-btn p-btn--mini" onClick={() => irCanal(canal.id)}>Abrir no canal</button>
            : <button type="button" className="p-btn p-btn--mini p-btn--forte" disabled={ocupado === `${v.id}:${r.k}`} onClick={() => marcar(v, r.k)}>Postei</button>}
        </div>
      )}
    </li>
  )
}

// Coluna de uma conta: o que falta (hoje primeiro), depois o que já está programado
function Conta({ canal, r, videos, ...resto }) {
  const lista = videos.filter((v) => redesDoVideo(v, canal).some((x) => x.k === r.k))
  const falta = lista.filter((v) => situacao(v, r.k).s === 'falta')
  const prog = lista.filter((v) => situacao(v, r.k).s === 'programado')
  return (
    <section className="pg-conta">
      <header>
        <span className={`pg-rede pg-rede--${r.k}`}>{r.nome}</span>
        <b>{handle(canal, r)}</b>
        <small>{falta.length ? `${falta.length} para postar` : 'Em dia'}{prog.length ? ` · ${prog.length} programado${prog.length > 1 ? 's' : ''}` : ''}</small>
      </header>
      {falta.length + prog.length === 0
        ? <p className="pg-vazio">Nada pendente nessa conta.</p>
        : <ul>{[...falta, ...prog].slice(0, 12).map((v) => <Item key={v.id} v={v} r={r} canal={canal} {...resto} />)}</ul>}
    </section>
  )
}

export default function Postagens() {
  const { avisar, irPara } = usePainel()
  const [videos, setVideos] = useState(null)
  const [rede, setRede] = useState(() => { try { return localStorage.getItem('pg-rede') || 'todas' } catch { return 'todas' } })
  const [modo, setModo] = useState(() => { try { return localStorage.getItem('pg-modo') || 'marca' } catch { return 'marca' } })
  const [soHoje, setSoHoje] = useState(false)
  const [ocupado, setOcupado] = useState('')

  useEffect(() => { try { localStorage.setItem('pg-rede', rede); localStorage.setItem('pg-modo', modo) } catch { /* sem storage */ } }, [rede, modo])

  const carregar = useCallback(async () => {
    const ids = CANAIS.filter((c) => c.tipo !== 'marca').map((c) => c.id)
    const { data, error } = await supabase.from('videos').select(COLS).in('canal', ids)
      .not('video_url', 'is', null).order('publicar_em', { ascending: true, nullsFirst: false }).limit(800)
    if (error) { avisar('Não carregou as postagens'); setVideos([]); return }
    setVideos(data || [])
  }, [avisar])
  useEffect(() => { carregar() }, [carregar])

  async function marcar(v, k) {
    setOcupado(`${v.id}:${k}`)
    const agora = new Date().toISOString()
    const dados = k === 'ig' ? { ig_status: 'publicado', ig_postado_em: agora, ig_erro: null } : { [`${k}_status`]: 'postado', [`${k}_postado_em`]: agora }
    const { error } = await supabase.from('videos').update(dados).eq('id', v.id)
    setOcupado('')
    if (error) { avisar('Não salvou'); return }
    setVideos((vs) => vs.map((x) => (x.id === v.id ? { ...x, ...dados } : x)))
    avisar('Marcado como postado')
  }
  const irCanal = (id) => irPara?.(`canal:${id}`)

  // só o que ainda falta ou está programado; "só hoje" corta o que está planejado para depois de hoje
  const visiveis = useMemo(() => {
    if (!videos) return []
    const fim = fimDeHoje()
    return videos.filter((v) => !soHoje || !v.publicar_em || new Date(v.publicar_em).getTime() <= fim)
  }, [videos, soHoje])

  const redesFiltro = REDES.filter((r) => rede === 'todas' || r.k === rede)
  const porCanal = useMemo(() => {
    const m = {}
    for (const v of visiveis) (m[v.canal] ||= []).push(v)
    return m
  }, [visiveis])
  const faltaNa = (c, r) => (porCanal[c.id] || []).filter((v) => redesDoVideo(v, c).some((x) => x.k === r.k) && situacao(v, r.k).s === 'falta').length
  const faltaDo = (c) => redesFiltro.filter((r) => c[r.campo]).reduce((m, r) => m + faltaNa(c, r), 0)
  // só canais ativos; quem tem mais coisa para postar vem primeiro
  const canais = CANAIS.filter((c) => c.tipo !== 'marca' && c.ativo !== false && redesFiltro.some((r) => c[r.campo]))
    .map((c) => [c, faltaDo(c)]).sort((a, b) => b[1] - a[1]).map(([c]) => c)

  const totalFalta = canais.reduce((n, c) => n + faltaDo(c), 0)

  const props = { marcar, ocupado, irCanal }

  return (
    <section className="pg">
      <header className="p-cab">
        <div>
          <h1>Postagens</h1>
          <p className="p-sub">O que falta postar em cada conta, de todos os canais. Você posta pelo celular e marca aqui.</p>
        </div>
        <div className="pg-total"><strong>{videos ? totalFalta : '…'}</strong><small>para postar</small></div>
      </header>

      <div className="pg-barra">
        <div className="p-filtros pg-filtros">
          {[['todas', 'Todas as redes'], ...REDES.map((r) => [r.k, r.nome])].map(([k, n]) => (
            <button key={k} type="button" className={rede === k ? 'ativa' : ''} onClick={() => setRede(k)}>{n}</button>
          ))}
        </div>
        <div className="p-filtros pg-filtros">
          <button type="button" className={modo === 'marca' ? 'ativa' : ''} onClick={() => setModo('marca')}>Por marca</button>
          <button type="button" className={modo === 'rede' ? 'ativa' : ''} onClick={() => setModo('rede')}>Por rede</button>
          <button type="button" className={soHoje ? 'ativa' : ''} onClick={() => setSoHoje((x) => !x)}>Só hoje</button>
        </div>
      </div>

      {!videos ? <p className="p-vazio">Carregando as postagens…</p>
        : canais.length === 0 ? <p className="p-vazio">Nenhum canal com conta nessa rede.</p>
        : modo === 'marca' ? (
          <div className="pg-marcas">
            {canais.map((c) => (
              <article key={c.id} className="pg-marca" style={{ '--c': c.cor }}>
                <header>
                  {c.logo ? <img className="pg-logo" src={c.logo} alt="" /> : <span className="pg-logo">{c.sigla}</span>}
                  <b>{c.nome}</b>
                  <button type="button" className="p-btn p-btn--mini p-btn--fraco" onClick={() => irCanal(c.id)}>Abrir canal</button>
                </header>
                <div className="pg-contas">
                  {redesFiltro.filter((r) => c[r.campo]).map((r) => <Conta key={r.k} canal={c} r={r} videos={porCanal[c.id] || []} {...props} />)}
                </div>
              </article>
            ))}
          </div>
        ) : (
          <div className="pg-marcas">
            {redesFiltro.map((r) => {
              const comConta = canais.filter((c) => c[r.campo]).sort((a, b) => faltaNa(b, r) - faltaNa(a, r))
              if (!comConta.length) return null
              return (
                <article key={r.k} className="pg-marca">
                  <header><span className={`pg-rede pg-rede--${r.k}`}>{r.nome}</span><b>{comConta.length} conta{comConta.length > 1 ? 's' : ''}</b></header>
                  <div className="pg-contas">
                    {comConta.map((c) => <Conta key={c.id} canal={c} r={r} videos={porCanal[c.id] || []} {...props} />)}
                  </div>
                </article>
              )
            })}
          </div>
        )}
    </section>
  )
}
