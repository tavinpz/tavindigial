import React from 'react';
import { random } from 'remotion';
import tempos from '../../public/u2/tempos.json';
import { C, L } from '../sr71/lib';

export * from '../sr71/lib';

// Peças do Crosswind #04 (U-2 e o carro de perseguição). Mesmo padrão do #01 a #03.
export const marca = (cena: string, i: number, palavra?: string) => {
  const b = (tempos as any).blocos.find((x: any) => x.cena === cena);
  const f = b.falas[i];
  let t = f.t;
  if (palavra) {
    const k = f.txt.toLowerCase().indexOf(palavra.toLowerCase());
    if (k >= 0) t += (f.d * k) / (f.txt.length + 1);
  }
  return Math.round((t - b.ini) * 30);
};

export const SVG: React.FC<{ children: React.ReactNode }> = ({ children }) => <svg viewBox="0 0 1920 1080" width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>{children}</svg>;
export const Cam: React.FC<{ z: number; cx?: number; cy?: number; dx?: number; dy?: number; children: React.ReactNode }> = ({ z, cx = 960, cy = 540, dx = 0, dy = 0, children }) => <g transform={`translate(${cx + dx},${cy + dy}) scale(${z}) translate(${-cx},${-cy})`}>{children}</g>;
export const lin = (t: number) => t;

export const U = { borda: '#9aa7b4', escuro: '#11151a', amarelo: '#ffd23f' };

const DefsU2: React.FC<{ id: string }> = ({ id }) => (
  <defs>
    <linearGradient id={`${id}-l`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#4d5763" /><stop offset="0.45" stopColor="#2a3038" /><stop offset="1" stopColor="#0f1216" /></linearGradient>
    <linearGradient id={`${id}-t`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1b2027" /><stop offset="0.5" stopColor="#3b444f" /><stop offset="1" stopColor="#171b21" /></linearGradient>
    <linearGradient id={`${id}-a`} x1="0" y1="1" x2="0" y2="0"><stop offset="0" stopColor="#262c34" /><stop offset="1" stopColor="#3a434d" /></linearGradient>
    <radialGradient id={`${id}-v`} cx="0.35" cy="0.3" r="0.9"><stop offset="0" stopColor="#8fc2e6" /><stop offset="1" stopColor="#10202c" /></radialGradient>
  </defs>
);

// U-2 de lado. Nariz para +x, comprimento 300 (≈63 ft). Rodas tocam y = 30.
// pogo: 0..1 (pernas sob a asa) · rodas: gira (graus) · destaque das rodas (0..1)
export const U2Lado: React.FC<{ id: string; pogo?: number; rodas?: number; destaque?: number; trem?: number }> = ({ id, pogo = 0, rodas = 0, destaque = 0, trem = 1 }) => {
  const FUS = 'M150,2 C138,-3 120,-7 100,-9 L84,-15 C78,-17 68,-17 62,-13 L50,-11 L-60,-9 L-120,-6 L-150,-3 L-150,4 L-120,6 L-60,8 L60,9 L112,7 C132,5 144,4 150,2 Z';
  const roda = (x: number, r: number, topo: number) => (
    <g opacity={trem}>
      <line x1={x} y1={topo} x2={x} y2={30 - r} stroke="#aab3bd" strokeWidth={2.2} />
      <g transform={`translate(${x},${30 - r}) rotate(${rodas})`}>
        <circle r={r} fill="#0c0e11" stroke={destaque > 0 ? C.laranja : '#9aa4af'} strokeWidth={1 + destaque * 1.5} />
        <circle r={r * 0.42} fill="#c9d0d7" /><line x1={-r * 0.4} y1={0} x2={r * 0.4} y2={0} stroke="#555" strokeWidth={0.8} />
      </g>
    </g>
  );
  return (
    <g>
      <DefsU2 id={id} />
      {pogo > 0 && <g opacity={pogo}>
        <line x1={14} y1={-2} x2={14} y2={26} stroke="#c9d0d7" strokeWidth={1.8} />
        <circle cx={14} cy={26.5} r={3.5} fill="#0c0e11" stroke="#9aa4af" strokeWidth={0.8} />
      </g>}
      {roda(58, 7.5, 8)}
      {roda(-108, 3.6, 6)}
      {/* asa do outro lado (perspectiva leve, vista de cima) */}
      <path d="M44,-3 L32,-28 L16,-28 L-2,-3 Z" fill="#161a1f" stroke={U.borda} strokeWidth={0.5} strokeLinejoin="round" />
      {/* deriva */}
      <path d="M-108,-7 L-124,-64 L-140,-64 L-146,-4 Z" fill={`url(#${id}-l)`} stroke={U.borda} strokeWidth={0.8} strokeLinejoin="round" />
      <line x1={-130} y1={-60} x2={-137} y2={-8} stroke="#6f7984" strokeWidth={0.4} />
      <path d={FUS} fill={`url(#${id}-l)`} stroke={U.borda} strokeWidth={0.8} strokeLinejoin="round" />
      {/* entrada de ar */}
      <path d="M58,-5 C52,-7 44,-7 40,-4 L40,5 C46,6 54,5 58,3 Z" fill="#0b0d10" stroke={U.borda} strokeWidth={0.5} />
      {/* cabine */}
      <path d="M84,-14.4 C78,-16.6 69,-16.6 64,-13 L64,-9.6 L86,-9.4 Z" fill={`url(#${id}-v)`} stroke="#0b0d10" strokeWidth={0.5} />
      {/* asa de perfil (fina) */}
      <path d="M44,-2 L-24,-3.4 L-26,-0.6 L40,1 Z" fill="#1d2228" stroke={U.borda} strokeWidth={0.5} />
      {/* asa do lado de cá: longa e fina, em perspectiva */}
      <path d="M46,1 L34,22 L14,22.5 L-4,1.5 Z" fill={`url(#${id}-a)`} stroke={U.borda} strokeWidth={0.6} strokeLinejoin="round" />
      <rect x={16} y={21.2} width={16} height={2.4} rx={1} fill="#c9d0d7" />
      {[10, 16].map((y) => <line key={y} x1={46 - (y / 22) * 12} y1={y} x2={-4 + (y / 22) * 18} y2={y} stroke="#7a8590" strokeWidth={0.35} opacity={0.5} />)}
      {/* estabilizador */}
      <path d="M-118,-2 L-150,-3 L-150,0 L-120,1 Z" fill="#1d2228" stroke={U.borda} strokeWidth={0.5} />
      {[30, -20, -70].map((x) => <line key={x} x1={x} y1={-9} x2={x} y2={8} stroke="#6f7984" strokeWidth={0.35} opacity={0.6} />)}
      <path d="M146,2.4 L100,3 L-100,3.4" stroke="#7b8692" strokeWidth={0.45} fill="none" opacity={0.7} />
      {/* escapamento */}
      <rect x={-153} y={-2.6} width={5} height={6} rx={1.5} fill="#0d0f12" stroke="#59626c" strokeWidth={0.5} />
    </g>
  );
};

// U-2 visto de cima. Nariz para +x, fuselagem 300, envergadura ~496 (104 ft).
export const SPAN = 496;
export const U2Topo: React.FC<{ id: string; sombra?: boolean; brilhoAsa?: number }> = ({ id, sombra, brilhoAsa = 0 }) => {
  const ASA = 'M44,-8 L30,-248 L12,-248 L-2,-8 L-2,8 L12,248 L30,248 L44,8 Z';
  const EST = 'M-118,-5 L-128,-62 L-140,-62 L-146,-5 L-146,5 L-140,62 L-128,62 L-118,5 Z';
  const FUS = 'M150,0 C140,5 120,8 100,9 L-60,9 L-140,5 L-152,2 L-152,-2 L-140,-5 L-60,-9 L100,-9 C120,-8 140,-5 150,0 Z';
  if (sombra) return <g fill="#000"><path d={ASA} /><path d={EST} /><path d={FUS} /></g>;
  return (
    <g>
      <DefsU2 id={id} />
      <path d={ASA} fill={`url(#${id}-t)`} stroke={U.borda} strokeWidth={0.9} strokeLinejoin="round" />
      {[-200, -150, -100, -50, 50, 100, 150, 200].map((y) => <line key={y} x1={y > 0 ? 41.5 - (y / 248) * 11.5 : 41.5 + (y / 248) * 11.5} y1={y} x2={y > 0 ? 1.5 + (y / 248) * 9.5 : 1.5 - (y / 248) * 9.5} y2={y} stroke="#7a8590" strokeWidth={0.5} opacity={0.5} />)}
      {brilhoAsa > 0 && <path d={ASA} fill={C.laranja} opacity={brilhoAsa * 0.35} />}
      {/* sapatas nas pontas */}
      {[-1, 1].map((s) => <rect key={s} x={14} y={s * 248 - 2.5} width={14} height={5} rx={2} fill="#c9d0d7" />)}
      <path d={EST} fill={`url(#${id}-t)`} stroke={U.borda} strokeWidth={0.8} />
      <path d={FUS} fill={`url(#${id}-t)`} stroke={U.borda} strokeWidth={0.8} />
      <path d="M86,-4.5 L66,-5.5 L66,5.5 L86,4.5 Z" fill={`url(#${id}-v)`} stroke="#0b0d10" strokeWidth={0.5} />
      <line x1={64} y1={0} x2={-146} y2={0} stroke="#79838e" strokeWidth={0.5} opacity={0.5} />
      {[-1, 1].map((s) => <path key={s} d={`M56,${s * 8} L40,${s * 12} L40,${s * 9} Z`} fill="#0b0d10" />)}
    </g>
  );
};

// U-2 de frente, centrado em (cx, solo). roll em graus (+ = asa direita da tela desce).
// pogos 0..1 · escala esc · pivô na roda principal. Ponta da asa a 248 do centro e 24 acima do chão (toca com roll ≈ 5,5°)
export const ROLL_TOCA = 5.5;
export const U2Frente: React.FC<{ cx: number; solo: number; esc?: number; roll?: number; pogos?: number; alt?: number; skid?: number }> = ({ cx, solo, esc = 1, roll = 0, pogos = 0, alt = 0, skid = 0 }) => {
  const r = 12;
  return (
    <g transform={`translate(${cx},${solo - alt}) scale(${esc}) rotate(${roll})`}>
      <defs><radialGradient id="u2f-fus" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stopColor="#566069" /><stop offset="1" stopColor="#14181c" /></radialGradient></defs>
      <line x1={0} y1={-14} x2={0} y2={-6} stroke="#aab3bd" strokeWidth={2.4} />
      <rect x={-3.5} y={-10} width={7} height={10} rx={3} fill="#0c0e11" stroke="#9aa4af" strokeWidth={0.8} />
      {/* asa (leve caída nas pontas) */}
      <path d={`M-248,-25 L-14,-28 L14,-28 L248,-25 L248,-21.5 L14,-23 L-14,-23 L-248,-21.5 Z`} fill="#2a3038" stroke={U.borda} strokeWidth={0.8} />
      {pogos > 0 && [-1, 1].map((s) => <g key={s} opacity={pogos}>
        <line x1={s * 150} y1={-23} x2={s * 150} y2={-6} stroke="#c9d0d7" strokeWidth={2} />
        <rect x={s * 150 - 2.5} y={-7} width={5} height={7} rx={2} fill="#0c0e11" stroke="#9aa4af" strokeWidth={0.6} />
      </g>)}
      {[-1, 1].map((s) => <rect key={s} x={s * 248 - (s > 0 ? 6 : 0)} y={-26} width={6} height={6} rx={2} fill={skid ? C.laranja : '#c9d0d7'} opacity={0.95} />)}
      <circle cx={0} cy={-26} r={r} fill="url(#u2f-fus)" stroke={U.borda} strokeWidth={0.8} />
      <circle cx={0} cy={-36} r={5.5} fill="#7fb4d8" opacity={0.75} stroke="#0b0d10" strokeWidth={0.6} />
      {[-1, 1].map((s) => <ellipse key={s} cx={s * 11} cy={-26} rx={4} ry={5.5} fill="#0b0d10" />)}
      <path d="M-1.8,-38 L-1.4,-84 L1.4,-84 L1.8,-38 Z" fill="#2a3038" stroke={U.borda} strokeWidth={0.6} />
      <path d="M-58,-40 L58,-40 L58,-37.5 L-58,-37.5 Z" fill="#2a3038" stroke={U.borda} strokeWidth={0.5} />
    </g>
  );
};

// Carro esportivo de lado (frente para +x), comprimento ~200. Rodas tocam y = 0.
export const Carro: React.FC<{ g: number; cor?: string; luz?: boolean; rodas?: number; farol?: number }> = ({ g, cor = '#c8362b', luz = true, rodas = 0, farol = 1 }) => {
  const roda = (x: number) => (
    <g transform={`translate(${x},-17) rotate(${rodas})`}>
      <circle r={17} fill="#0b0d10" stroke="#3a4048" strokeWidth={2} />
      <circle r={10} fill="#8c96a1" />{[0, 72, 144, 216, 288].map((a) => <line key={a} x1={0} y1={0} x2={9 * Math.cos((a * Math.PI) / 180)} y2={9 * Math.sin((a * Math.PI) / 180)} stroke="#2b3036" strokeWidth={2.5} />)}
    </g>
  );
  const pisca = Math.sin(g / 2.2) > 0;
  return (
    <g>
      <defs>
        <linearGradient id="carroL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={cor} /><stop offset="0.6" stopColor={cor} stopOpacity={0.85} /><stop offset="1" stopColor="#3a0e0b" /></linearGradient>
      </defs>
      <ellipse cx={0} cy={2} rx={110} ry={7} fill="#000" opacity={0.45} />
      <path d="M-100,-20 L-102,-40 C-96,-50 -80,-54 -60,-56 L-30,-80 C-10,-90 30,-90 50,-78 L80,-58 C96,-56 104,-50 104,-38 L104,-22 C104,-16 98,-14 90,-14 L-92,-14 C-98,-14 -100,-16 -100,-20 Z" fill="url(#carroL)" stroke="#1a0807" strokeWidth={2} />
      <path d="M-24,-77 C-8,-85 26,-85 42,-75 L64,-58 L-46,-58 Z" fill="#162330" stroke="#0b0d10" strokeWidth={1.5} />
      <line x1={10} y1={-82} x2={10} y2={-58} stroke="#0b0d10" strokeWidth={3} />
      <path d="M-98,-36 L104,-36" stroke="#fff" strokeOpacity={0.25} strokeWidth={2} />
      {/* faixas */}
      <path d="M-60,-56 L80,-56" stroke="#fff" strokeOpacity={0.15} strokeWidth={5} />
      {farol > 0 && <g opacity={farol}><ellipse cx={100} cy={-40} rx={5} ry={4} fill="#fff6d6" /><path d="M104,-40 L260,-62 L260,-14 Z" fill="#fff6d6" opacity={0.12} /></g>}
      <rect x={-102} y={-42} width={6} height={6} fill="#ff2a2a" />
      {luz && <g><rect x={-14} y={-92} width={36} height={7} rx={3} fill="#2a2f36" /><rect x={-12} y={-91} width={14} height={5} rx={2} fill={pisca ? '#ffb020' : '#6a4a10'} /><rect x={6} y={-91} width={14} height={5} rx={2} fill={pisca ? '#6a4a10' : '#ffb020'} />
        {<circle cx={pisca ? -5 : 13} cy={-89} r={16} fill="#ffb020" opacity={0.18} />}</g>}
      {roda(-62)}{roda(66)}
    </g>
  );
};

// pista de lado: céu de entardecer + faixa de asfalto; off = deslocamento (px) das marcações
export const PistaLado: React.FC<{ g: number; off: number; solo?: number; noite?: number }> = ({ g, off, solo = 760 }) => (
  <g>
    <defs>
      <linearGradient id="ceuU2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#081322" /><stop offset="0.6" stopColor="#24405e" /><stop offset="1" stopColor="#b8683a" /></linearGradient>
      <linearGradient id="chaoU2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#3b434c" /><stop offset="1" stopColor="#161a1f" /></linearGradient>
    </defs>
    <rect x={-400} y={-300} width={2720} height={solo + 300} fill="url(#ceuU2)" />
    {/* serra ao fundo (Beale fica no vale) */}
    <path d={`M-400,${solo - 40} ${Array.from({ length: 30 }, (_, i) => `L${-400 + i * 100},${solo - 60 - 50 * random(`m${i}`)}`).join(' ')} L2600,${solo - 40} L2600,${solo} L-400,${solo} Z`} fill="#1a2533" opacity={0.95} />
    {Array.from({ length: 30 }, (_, i) => { const x = ((i * 140 - off * 0.25) % 4200 + 4200) % 4200 - 600; return <rect key={i} x={x} y={solo - 22} width={3} height={22} fill="#0e141b" />; })}
    <rect x={-400} y={solo} width={2720} height={420} fill="url(#chaoU2)" />
    <rect x={-400} y={solo} width={2720} height={70} fill="#2c3239" />
    {Array.from({ length: 16 }, (_, i) => { const x = ((i * 260 - off) % 4160 + 4160) % 4160 - 500; return <rect key={i} x={x} y={solo + 30} width={140} height={8} fill="#e8ecef" opacity={0.85} />; })}
    {Array.from({ length: 40 }, (_, i) => { const x = ((i * 110 - off * 1.6) % 4400 + 4400) % 4400 - 600; return <g key={'l' + i}><rect x={x} y={solo + 74} width={6} height={6} fill="#fff1c4" /><circle cx={x + 3} cy={solo + 77} r={10} fill="#ffd27a" opacity={0.15 + 0.1 * Math.sin(g / 7 + i)} /></g>; })}
    <rect x={-400} y={solo + 90} width={2720} height={330} fill="#11161b" opacity={0.6} />
  </g>
);

// balão de rádio (fala do mobile)
export const Radio: React.FC<{ x: number; y: number; txt: string; op: number; s?: number; cor?: string }> = ({ x, y, txt, op, s = 56, cor = U.amarelo }) => op <= 0 ? null : (
  <g opacity={op} transform={`translate(${x},${y}) scale(${0.85 + 0.15 * op})`}>
    <rect x={-20} y={-s - 6} width={txt.length * s * 0.62 + 70} height={s + 34} rx={16} fill="rgba(10,14,20,.88)" stroke={cor} strokeWidth={3} />
    {[0, 1, 2].map((i) => <path key={i} d={`M${2 + i * 9},${-s / 2 + 2} a${6 + i * 6},${6 + i * 6} 0 0 1 0,${12 + i * 12}`} transform={`translate(0,${-6 - i * 6})`} fill="none" stroke={cor} strokeWidth={3} opacity={0.5 + 0.5 * Math.sin(i)} />)}
    <text x={42} y={-4} fill={cor} fontFamily='"JetBrains Mono", monospace' fontWeight={800} fontSize={s}>{txt}</text>
  </g>
);

export const Velocimetro: React.FC<{ x: number; y: number; v: number; op?: number; max?: number; r?: number }> = ({ x, y, v, op = 1, max = 160, r = 110 }) => {
  const a0 = 150, a1 = 390, a = a0 + (a1 - a0) * Math.min(1, v / max);
  const p = (ang: number, rr: number) => [x + rr * Math.cos((ang * Math.PI) / 180), y + rr * Math.sin((ang * Math.PI) / 180)];
  return (
    <g opacity={op}>
      <circle cx={x} cy={y} r={r + 14} fill="rgba(8,12,18,.9)" stroke="#2c3743" strokeWidth={3} />
      {Array.from({ length: 9 }, (_, i) => { const an = a0 + ((a1 - a0) * i) / 8; const [x1, y1] = p(an, r - 4); const [x2, y2] = p(an, r - 22); return <line key={i} x1={x1} y1={y1} x2={x2} y2={y2} stroke={i >= 6 ? C.vermelho : '#8f99a5'} strokeWidth={4} />; })}
      <line x1={x} y1={y} x2={p(a, r - 18)[0]} y2={p(a, r - 18)[1]} stroke={C.laranja} strokeWidth={6} strokeLinecap="round" />
      <circle cx={x} cy={y} r={9} fill={C.laranja} />
      <text x={x} y={y + 58} textAnchor="middle" fill="#f3f5f7" fontFamily='"JetBrains Mono", monospace' fontWeight={800} fontSize={40}>{Math.round(v)}</text>
      <text x={x} y={y + 84} textAnchor="middle" fill="#8f99a5" fontFamily='"JetBrains Mono", monospace' fontSize={20} letterSpacing={3}>MPH</text>
    </g>
  );
};

// gráfico rápido de altura em pés (régua vertical)
export const Regua: React.FC<{ x: number; y0: number; pxPorPe: number; max: number; op?: number; alvo?: number }> = ({ x, y0, pxPorPe, max, op = 1, alvo }) => (
  <g opacity={op}>
    <line x1={x} y1={y0} x2={x} y2={y0 - max * pxPorPe} stroke="#8f99a5" strokeWidth={3} />
    {Array.from({ length: max + 1 }, (_, i) => <g key={i}><line x1={x - (i % 2 ? 10 : 18)} y1={y0 - i * pxPorPe} x2={x} y2={y0 - i * pxPorPe} stroke="#8f99a5" strokeWidth={3} />{i % 2 === 0 && <text x={x - 28} y={y0 - i * pxPorPe + 9} textAnchor="end" fill="#8f99a5" fontFamily='"JetBrains Mono", monospace' fontSize={26}>{i} FT</text>}</g>)}
    {alvo !== undefined && <rect x={x + 6} y={y0 - (alvo + 0.5) * pxPorPe} width={22} height={pxPorPe} fill={C.verde} opacity={0.8} rx={4} />}
  </g>
);
export const clamp01 = (v: number) => Math.max(0, Math.min(1, v));
export { L };
