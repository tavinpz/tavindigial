// Redes de cada canal (YouTube, TikTok, Instagram): ícone, nome e link da conta. Usado na Central dos canais e na página do canal.
export const REDES_CANAL = [
  { campo: 'youtube', k: 'yt', nome: 'YouTube' },
  { campo: 'tiktok', k: 'tt', nome: 'TikTok' },
  { campo: 'instagram', k: 'ig', nome: 'Instagram' },
]
export const linkRede = {
  instagram: (h) => `https://www.instagram.com/${h.replace(/^@/, '')}/`,
  youtube: (h) => (/^https?:\/\//.test(h) ? h : `https://www.youtube.com/${h.startsWith('@') ? h : `@${h}`}`),
  tiktok: (h) => `https://www.tiktok.com/@${h.replace(/^@/, '')}`,
}
export const ICONE_REDE = {
  instagram: ['Instagram', <><rect x="3" y="3" width="18" height="18" rx="5" /><circle cx="12" cy="12" r="4.2" /><circle cx="17.4" cy="6.6" r="1.1" className="pl-rede-ponto" /></>],
  youtube: ['YouTube', <><rect x="2.5" y="5.5" width="19" height="13" rx="4" /><path d="M10.2 9.2v5.6l4.8-2.8z" className="pl-rede-ponto" /></>],
  tiktok: ['TikTok', <path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5M14 3c.4 2.6 2.2 4.4 5 4.6" />],
}
// @ da conta para mostrar (link do canal vira "canal do YouTube")
export const handleRede = (h) => { const t = String(h || '').trim(); return /^https?:\/\//.test(t) ? 'canal' : t.startsWith('@') ? t : `@${t}` }
export const IconeRede = ({ campo }) => <svg viewBox="0 0 24 24" aria-hidden="true">{ICONE_REDE[campo][1]}</svg>
