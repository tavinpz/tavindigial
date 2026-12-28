import { useEffect, useMemo, useRef, useState } from 'react'
import { createPortal } from 'react-dom'
import { supabase } from '../lib/supabase'
import Logo from '../site/Logo'
import { REDES_CANAL, IconeRede } from './redes'

// Menu lateral organizado por frente de renda: itens fixos no topo e grupos que abrem, fecham e sobem ou descem (setas no título).
// Para uma frente nova, é só mandar mais um grupo em `grupos` (Painel.jsx).
// Canais: arrastar para mudar a ordem (ou "Organizar" → setas) e buscar quando tiver muitos.
// "Recolher menu" deixa só os ícones. Ordem, grupos abertos e menu recolhido ficam no banco (painel_prefs).
const Ico = ({ d, t = 17 }) => (
  <svg viewBox="0 0 24 24" width={t} height={t} fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={d} /></svg>
)
const ler = (k, padrao) => { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : padrao } catch { return padrao } }
const guardar = (k, v) => {
  try { localStorage.setItem(k, JSON.stringify(v)) } catch { /* sem storage */ }
  supabase.from('painel_prefs').upsert({ chave: k, valor: v, atualizado_em: new Date().toISOString() }, { onConflict: 'chave' }).then(() => {}, () => {})
}

function LogoCanal({ c }) {
  return c.logo ? <img className="m-canal-logo" src={c.logo} alt="" aria-hidden="true" /> : <span className="m-canal-sigla" style={{ '--c': c.cor }} aria-hidden="true">{c.sigla}</span>
}

const compacto = (n) => Intl.NumberFormat('pt-BR', { notation: 'compact', maximumFractionDigits: 1 }).format(n)
const n = (x) => Number(x || 0).toLocaleString('pt-BR')
const OLHO = 'M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z'

// Janela medida de verdade: 24 h quando já há histórico; antes disso, desde a primeira medição (sem estimar)
const janela = (desde) => {
  if (!desde) return 'views em 24 h'
  const h = (Date.now() - new Date(desde).getTime()) / 3600000
  if (h >= 23.5) return 'views em 24 h'
  return `views desde ${new Date(desde).toLocaleTimeString('pt-BR', { timeZone: 'America/Sao_Paulo', hour: '2-digit', minute: '2-digit' })} (24 h completas amanhã)`
}
// Cartão ao passar o mouse no canal: views das últimas 24 h rede por rede
function CartaoViews({ v, pos }) {
  const r = v.por_rede || {}
  const redes = [['IG', '#D62F8C', r.instagram], ['YT', '#E02424', r.youtube]].filter((x) => x[2] != null)
  return createPortal(
    <div className="m-cartao" role="tooltip" style={{ left: pos.x, top: pos.y }}>
      <span><b>{n(v.views)}</b> {janela(v.desde)}</span>
      {redes.length > 0 && <span className="m-cartao-redes">{redes.map(([k, cor, x]) => <span key={k}><i style={{ background: cor }} />{k} {n(x)}</span>)}{v.curtidas ? <span><i style={{ background: '#25F4EE' }} />TT +{n(v.curtidas)} curt.</span> : null}</span>}
    </div>, document.body)
}

function Item({ id, nome, ico, canal, aba, ir, recolhido, v, redes = false }) {
  const [pos, setPos] = useState(null)
  // quando as views sobem desde a última leitura, o número pisca e mostra quanto entrou
  const antes = useRef(v?.views ?? null)
  const [subiu, setSubiu] = useState(0)
  useEffect(() => {
    const atual = v?.views ?? null
    const ant = antes.current
    antes.current = atual
    if (ant == null || atual == null || atual <= ant) return undefined
    setSubiu(atual - ant)
    const t = setTimeout(() => setSubiu(0), 8000)
    return () => clearTimeout(t)
  }, [v?.views])
  const mostrar = (e) => { if (!canal || !v) return; const r = e.currentTarget.getBoundingClientRect(); setPos({ x: r.right + 10, y: r.top + r.height / 2 }) }
  return (
    <>
      <button className={`m-item ${canal ? 'm-canal' : ''} ${id === aba ? 'ativa' : ''}`} onClick={() => ir(id)} aria-current={id === aba ? 'page' : undefined}
        onMouseEnter={mostrar} onMouseLeave={() => setPos(null)} onFocus={mostrar} onBlur={() => setPos(null)}
        title={recolhido && !v ? nome : undefined} aria-label={v ? `${nome}, ${n(v.views)} views nas últimas 24 h` : undefined}>
        {canal ? <LogoCanal c={canal} /> : <Ico d={ico} />}<span className="m-txt">{nome}</span>
        {canal && redes && !recolhido && (
          <span className="m-redes" aria-hidden="true">
            {REDES_CANAL.filter((r) => String(canal[r.campo] || '').trim()).map((r) => <i key={r.k} className={`m-redes--${r.k}`}><IconeRede campo={r.campo} /></i>)}
          </span>
        )}
        {canal && v && !recolhido && (
          <span className={`m-views ${subiu ? 'm-views--subiu' : ''} ${v.views ? '' : 'm-views--zero'}`} aria-hidden="true">
            <Ico d={OLHO} t={11} />{subiu ? `+${compacto(subiu)}` : compacto(v.views)}
          </span>
        )}
      </button>
      {pos && <CartaoViews v={v} pos={pos} />}
    </>
  )
}

// Lista de canais: arrastar/setas para reordenar e busca
function Canais({ itens, aba, ir, recolhido, organizar, views = {} }) {
  const [ordem, setOrdem] = useState(() => ler('menu-ordem', []))
  const [busca, setBusca] = useState('')
  // Rede do menu: Todas | YouTube | TikTok | Instagram. Com uma rede escolhida, só aparecem as contas daquela rede
  // e o canal abre já com aquela conta selecionada; em Todas, abre com todas as contas.
  const [rede, setRedeEstado] = useState(() => ler('menu-rede', 'todas'))
  const setRede = (r) => { setRedeEstado(r); try { localStorage.setItem('menu-rede', JSON.stringify(r)) } catch { /* sem storage */ } }
  const temRede = (c, campo) => !!String(c?.[campo] || '').trim()
  const redeSel = REDES_CANAL.find((r) => r.campo === rede)
  const abrir = (id) => {
    const cid = id.startsWith('canal:') ? id.slice(6) : null
    if (cid) {
      try { if (redeSel) localStorage.setItem(`vd-rede-${cid}`, redeSel.k); else localStorage.removeItem(`vd-rede-${cid}`) } catch { /* sem storage */ }
      window.dispatchEvent(new CustomEvent('canal-rede', { detail: { canal: cid, rede: redeSel?.k || null } }))
    }
    ir(id)
  }
  const [arrastando, setArrastando] = useState(null)
  const [sobre, setSobre] = useState(null)
  // submenu de cortes: fechado por padrão, abre ao clicar na seta (ou sozinho quando um corte está aberto)
  const [abertosF, setAbertosF] = useState(() => ler('menu-cortes', {}))
  const abrirF = (id) => { const v = { ...abertosF, [id]: !abertosF[id] }; setAbertosF(v); guardar('menu-cortes', v) }
  useEffect(() => {
    supabase.from('painel_prefs').select('valor').eq('chave', 'menu-ordem').maybeSingle().then(({ data }) => { if (Array.isArray(data?.valor)) setOrdem(data.valor) })
  }, [])
  const ordenados = useMemo(() => {
    const pos = (id) => { const i = ordem.indexOf(id); return i < 0 ? 1e6 + itens.findIndex((c) => c[4].id === id) : i }
    // quem tem mais views hoje fica em cima; empate (ex.: de manhã, tudo zerado) segue a ordem que você arrumou
    const vw = (id) => views[id]?.views || 0
    return [...itens].sort((a, b) => vw(b[4].id) - vw(a[4].id) || pos(a[4].id) - pos(b[4].id))
  }, [itens, ordem, views])
  const t = busca.trim().toLowerCase()
  // contas de cortes ficam embaixo do perfil central (na busca, aparecem soltas)
  const ids0 = new Set(itens.map((x) => x[4].id))
  const ehFilho = (c) => c.pai && ids0.has(c.pai)
  const filhosDe = (id) => ordenados.filter((x) => x[4].pai === id)
  const plano = !!t || !!redeSel // busca ou rede escolhida: lista solta, sem agrupar cortes
  const visiveis = ordenados
    .filter((x) => !redeSel || temRede(x[4], redeSel.campo))
    .filter(([, nome, , , c]) => (t ? nome.toLowerCase().includes(t) : redeSel || !ehFilho(c)))
  const contRede = Object.fromEntries(REDES_CANAL.map((r) => [r.campo, itens.filter((x) => temRede(x[4], r.campo)).length]))
  const salvar = (ids) => { setOrdem(ids); guardar('menu-ordem', ids) }
  const ids = () => ordenados.filter((x) => !ehFilho(x[4])).map((x) => x[4].id)
  function mover(id, d) {
    const l = ids(), i = l.indexOf(id), j = i + d
    if (j < 0 || j >= l.length) return
    ;[l[i], l[j]] = [l[j], l[i]]; salvar(l)
  }
  function soltar(alvo) {
    if (!arrastando || arrastando === alvo) return
    const l = ids().filter((x) => x !== arrastando)
    l.splice(l.indexOf(alvo), 0, arrastando); salvar(l)
  }
  return (
    <>
      {!recolhido && (
        <div className="m-rede-filtro" role="group" aria-label="Contas por rede">
          <button type="button" className={!redeSel ? 'on' : ''} onClick={() => setRede('todas')} title="Todas as contas">Todas</button>
          {REDES_CANAL.map((r) => (
            <button key={r.campo} type="button" className={`m-rede-filtro--${r.k} ${rede === r.campo ? 'on' : ''}`} onClick={() => setRede(rede === r.campo ? 'todas' : r.campo)} disabled={!contRede[r.campo]} title={`Só ${r.nome}`} aria-label={`${r.nome}: ${contRede[r.campo]} contas`}>
              <IconeRede campo={r.campo} /><b>{contRede[r.campo]}</b>
            </button>
          ))}
        </div>
      )}
      {!recolhido && itens.length > 8 && <input className="m-busca" type="search" value={busca} onChange={(e) => setBusca(e.target.value)} placeholder="Buscar canal" aria-label="Buscar canal" />}
      <ul className="m-lista">
        {visiveis.map(([id, nome, , , c], i) => (
          <li key={id} className={`${arrastando === c.id ? 'm-arrastando' : ''} ${sobre === c.id && arrastando && arrastando !== c.id ? 'm-sobre' : ''}`}
            draggable={!recolhido && !plano}
            onDragStart={(e) => { e.dataTransfer.effectAllowed = 'move'; e.dataTransfer.setData('text/plain', c.id); setArrastando(c.id) }}
            onDragEnd={() => { setArrastando(null); setSobre(null) }}
            onDragOver={(e) => { if (arrastando) { e.preventDefault(); if (sobre !== c.id) setSobre(c.id) } }}
            onDrop={(e) => { e.preventDefault(); soltar(c.id); setArrastando(null); setSobre(null) }}>
            <Item id={id} nome={nome} canal={c} aba={aba} ir={abrir} recolhido={recolhido} v={views[c.id]} redes={!redeSel} />
            {!plano && !recolhido && filhosDe(c.id).length > 0 && (() => {
              const aberto = abertosF[c.id] || filhosDe(c.id).some(([fid]) => fid === aba)
              return (
                <button type="button" className={`m-cortes-btn ${aberto ? 'on' : ''}`} onClick={() => abrirF(c.id)} aria-expanded={aberto}>
                  <Ico d={aberto ? 'm6 15 6-6 6 6' : 'm9 6 6 6-6 6'} t={11} />
                  {filhosDe(c.id).length} {filhosDe(c.id).length === 1 ? 'conta de cortes' : 'contas de cortes'}
                </button>
              )
            })()}
            {!plano && filhosDe(c.id).length > 0 && (recolhido || abertosF[c.id] || filhosDe(c.id).some(([fid]) => fid === aba)) && (
              <ul className="m-filhos" aria-label={`Contas de cortes de ${nome}`}>
                {filhosDe(c.id).map(([fid, fnome, , , fc]) => (
                  <li key={fid}><Item id={fid} nome={fnome} canal={fc} aba={aba} ir={abrir} recolhido={recolhido} v={views[fc.id]} redes /></li>
                ))}
              </ul>
            )}
            {organizar && !recolhido && (
              <span className="m-setas">
                <button type="button" onClick={() => mover(c.id, -1)} disabled={i === 0} aria-label={`Subir ${nome}`}><Ico d="m6 15 6-6 6 6" t={13} /></button>
                <button type="button" onClick={() => mover(c.id, 1)} disabled={i === visiveis.length - 1} aria-label={`Descer ${nome}`}><Ico d="m6 9 6 6 6-6" t={13} /></button>
              </span>
            )}
          </li>
        ))}
        {t && visiveis.length === 0 && <li className="m-nada">Nenhum canal com "{busca}"</li>}
        {!t && redeSel && visiveis.length === 0 && <li className="m-nada">Nenhuma conta de {redeSel.nome} ainda</li>}
      </ul>
      {organizar && !recolhido && <p className="m-dica">Quem tem mais views nas últimas 24 h sobe sozinho. A sua ordem vale para os empates.</p>}
    </>
  )
}

export default function MenuLateral({ topo, grupos, aba, ir, aoVivo, recolhido, setRecolhido, sair, views }) {
  // Grupos começam fechados (o grupo da página aberta mostra só ela). O que você abrir fica aberto.
  const [abertos, setAbertos] = useState(() => ler('menu-grupos-v2', {}))
  const [ordemG, setOrdemG] = useState(() => ler('menu-grupos-ordem', []))
  const [organizar, setOrganizar] = useState(false)

  useEffect(() => {
    supabase.from('painel_prefs').select('chave,valor').in('chave', ['menu-grupos-v2', 'menu-grupos-ordem', 'menu-recolhido']).then(({ data }) => {
      for (const r of data || []) {
        if (r.chave === 'menu-grupos-v2' && r.valor && typeof r.valor === 'object') setAbertos(r.valor)
        if (r.chave === 'menu-grupos-ordem' && Array.isArray(r.valor)) setOrdemG(r.valor)
        if (r.chave === 'menu-recolhido') setRecolhido(!!r.valor)
      }
    })
  }, [])

  const aberto = (g) => abertos[g.id] === true
  const alternar = (g) => { const v = { ...abertos, [g.id]: !aberto(g) }; setAbertos(v); guardar('menu-grupos-v2', v); if (g.canais) setOrganizar(false) }
  // ordem dos grupos: a sua (setas) vale; grupo novo entra no fim
  const pos = (id) => { const i = ordemG.indexOf(id); return i < 0 ? 1000 + grupos.findIndex((g) => g.id === id) : i }
  const ordenados = [...grupos].sort((a, b) => pos(a.id) - pos(b.id))
  const moverGrupo = (id, d) => {
    const l = ordenados.map((g) => g.id), i = l.indexOf(id), j = i + d
    if (j < 0 || j >= l.length) return
    ;[l[i], l[j]] = [l[j], l[i]]; setOrdemG(l); guardar('menu-grupos-ordem', l)
  }
  const alternarMenu = () => { const v = !recolhido; setRecolhido(v); guardar('menu-recolhido', v); setOrganizar(false) }

  return (
    <aside className={`p-lateral m ${recolhido ? 'm--mini' : ''}`}>
      <div className="m-topo">
        {!recolhido && <strong className="p-logo"><Logo /></strong>}
        <button type="button" className="m-recolher" onClick={alternarMenu} aria-label={recolhido ? 'Abrir menu' : 'Recolher menu'} title={recolhido ? 'Abrir menu' : 'Recolher menu'}>
          <Ico d={recolhido ? 'm9 6 6 6-6 6' : 'm15 6-6 6 6 6'} t={15} />
        </button>
      </div>

      <nav className="m-nav" aria-label="Seções do painel">
        {topo.map(([id, nome, , ico]) => <Item key={id} id={id} nome={nome} ico={ico} aba={aba} ir={ir} recolhido={recolhido} />)}

        {ordenados.map((g, gi) => {
          const ab = aberto(g)
          const todos = [...(g.fixos || []), ...g.itens]
          const temAtivo = todos.some(([id]) => id === aba)
          return (
            <section key={g.id} className={`m-grupo ${ab ? 'on' : ''}`}>
              <div className="m-grupo-cab">
                <button type="button" className="m-grupo-btn" onClick={() => alternar(g)} aria-expanded={ab} title={recolhido ? g.nome : undefined}>
                  <span className="m-txt">{g.nome}</span>
                  {!recolhido && <small>{g.itens.length}</small>}
                  {!recolhido && <span className="m-seta"><Ico d={ab ? 'm6 15 6-6 6 6' : 'm6 9 6 6 6-6'} t={13} /></span>}
                </button>
                {g.canais && ab && !recolhido && (
                  <button type="button" className={`m-organizar ${organizar ? 'on' : ''}`} onClick={() => setOrganizar(!organizar)}>{organizar ? 'Pronto' : 'Organizar'}</button>
                )}
                {!recolhido && ordenados.length > 1 && (
                  <span className="m-setas m-setas--grupo">
                    <button type="button" onClick={() => moverGrupo(g.id, -1)} disabled={gi === 0} aria-label={`Subir ${g.nome}`} title="Subir"><Ico d="m6 15 6-6 6 6" t={12} /></button>
                    <button type="button" onClick={() => moverGrupo(g.id, 1)} disabled={gi === ordenados.length - 1} aria-label={`Descer ${g.nome}`} title="Descer"><Ico d="m6 9 6 6 6-6" t={12} /></button>
                  </span>
                )}
              </div>
              {(ab || recolhido)
                ? (g.canais
                  ? <>{g.fixos?.length > 0 && <div className="m-lista">{g.fixos.map(([id, nome, , ico]) => <Item key={id} id={id} nome={nome} ico={ico} aba={aba} ir={ir} recolhido={recolhido} />)}</div>}<Canais itens={g.itens} aba={aba} ir={ir} recolhido={recolhido} organizar={organizar} views={views} /></>
                  : <div className="m-lista">{g.itens.map(([id, nome, , ico, canal]) => <Item key={id} id={id} nome={nome} ico={ico} canal={canal} aba={aba} ir={ir} recolhido={recolhido} />)}</div>)
                : temAtivo && (() => { const x = todos.find(([id]) => id === aba); return <div className="m-lista"><Item id={x[0]} nome={x[1]} ico={x[3]} canal={x[4]} aba={aba} ir={ir} recolhido={recolhido} /></div> })()}
            </section>
          )
        })}
      </nav>

      <div className="m-pe">
        <span className={`p-vivo m-vivo ${aoVivo ? 'on' : ''}`} title={aoVivo ? 'Atualizando sozinho' : 'Reconectando…'}><span className="m-txt">{aoVivo ? 'Ao vivo' : 'Reconectando…'}</span></span>
        {!recolhido && (
          <span className="m-pe-links">
            <a href="/" target="_blank" rel="noreferrer">Ver o site</a>
            <button type="button" onClick={sair}>Sair</button>
          </span>
        )}
      </div>
    </aside>
  )
}
