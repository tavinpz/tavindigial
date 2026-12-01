import React from 'react';
import { C } from './PickPals';
import { BoBunny } from './Toon2';
import { CoachKiwi } from './Toon';

/* Pick Pals v4: cenas das situações. Mundo de 1560 x 780 (chão em y 700). Bo fica perto de x 560.
   p = progresso da ação (0 antes de começar, 1 no fim). res = 0 antes da resposta; 1 certo; -1 errado. */
export type SceneP = { cena: string; side: 'A' | 'B'; p: number; t: number; res: number; blink: number; mouth?: number };
const INK = '#5E4A6E';
const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const ease = (x: number) => 1 - Math.pow(1 - cl(x), 3);
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
export const FLOOR = 700, BX = 560, BS = 1.08;
export const HEAD = { x: BX, y: FLOOR - 330 * BS };
/* onde está a cabeça do Bo no fim da ação (para o close da vitória) */
export const headOf = (cena: string, side: 'A' | 'B', p: number) => {
  if (cena === 'cookies' && (side === 'B' || p > 0.4)) return { x: 900, y: FLOOR - 120 - 330 * BS * 0.9 };
  if (cena === 'snack' && side === 'A') return { x: BX + 120 * (p > 0 ? 1 : 0) - 160 * (p > 0 ? 0 : 1), y: HEAD.y };
  if (cena === 'line' && side === 'A' && p > 0.6) return { x: 900, y: HEAD.y };
  if (cena === 'line' && side === 'B' && p > 0) return { x: 1130, y: HEAD.y };
  if (cena === 'share' && side === 'B' && p > 0) return { x: BX, y: HEAD.y };
  if (cena === 'trash' && side === 'B' && p > 0.4) return { x: 1060, y: HEAD.y };
  if (cena === 'tap' && side === 'B' && p > 0.3) return { x: 960, y: HEAD.y };
  if (cena === 'lights' && side === 'B' && p > 0.4) return { x: 1240, y: HEAD.y };
  if (cena === 'brush2' && side === 'A' && p > 0.35) return { x: BX + 700, y: HEAD.y };
  if (cena === 'bed' && side === 'A' && p > 0.45) return { x: 900, y: FLOOR - 120 - 330 * BS * 0.9 };
  if (cena === 'bed' && side === 'B' && p > 0.05) return { x: 980, y: FLOOR - 150 - 330 * BS };
  if (cena === 'towel' && side === 'A') return { x: BX + 240 * p, y: HEAD.y };
  if (cena === 'slide' && side === 'A') return { x: BX - 120 + (1010 - BX + 120) * (1 - Math.pow(1 - Math.max(0, Math.min(1, p / 0.4)), 3)), y: HEAD.y };
  if (cena === 'gohome') return { x: 1000 + ((side === 'B' ? 640 : 1450) - 1000) * (1 - Math.pow(1 - Math.max(0, Math.min(1, (p - 0.3) / 0.45)), 3)), y: HEAD.y };
  if (cena === 'raincoat') return { x: BX + (1000 - BX) * (1 - Math.pow(1 - Math.max(0, Math.min(1, side === "A" ? (p - 0.5) / 0.35 : (p - 0.1) / 0.35)), 3)), y: HEAD.y };
  if (cena === 'flower' && side === 'A') return { x: BX + (700 - BX) * (1 - Math.pow(1 - Math.max(0, Math.min(1, (p - 0.1) / 0.3)), 3)), y: HEAD.y };
  if (cena === 'flower' && side === 'B') return { x: 700, y: HEAD.y };
  if (cena === 'dirtyhands' && side === 'B') return { x: BX + (960 - BX) * (1 - Math.pow(1 - Math.max(0, Math.min(1, p / 0.3)), 3)), y: HEAD.y };
  if (cena === 'bump') return { x: BX - 150 + (880 - BX + 150) * (1 - Math.pow(1 - Math.max(0, Math.min(1, p / 0.3)), 3)), y: HEAD.y };
  if (cena === 'helpfriend' && side === 'B') return { x: BX + (830 - BX) * (1 - Math.pow(1 - Math.max(0, Math.min(1, (p - 0.2) / 0.3)), 3)), y: HEAD.y };
  if (cena === 'bedscreen' && (side === 'B' || p > 0.45)) return { x: 900, y: FLOOR - 120 - 330 * BS * 0.9 };
  return HEAD;
};

const Bg: React.FC<{ wall: string; wall2: string; floor: string; tiles?: boolean; night?: boolean }> = ({ wall, wall2, floor, tiles, night }) => (
  <g>
    <defs>
      <linearGradient id={`w${wall}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={wall2} /><stop offset="1" stopColor={wall} /></linearGradient>
    </defs>
    <rect x={-600} y={-900} width={2800} height={FLOOR + 900} fill={`url(#w${wall})`} />
    {tiles && Array.from({ length: 16 }).map((_, i) => <rect key={i} x={-600 + i * 180} y={-900} width={4} height={FLOOR + 900} fill="#fff" opacity={0.5} />)}
    {tiles && Array.from({ length: 9 }).map((_, i) => <rect key={i} x={-600} y={-900 + i * 180} width={2800} height={4} fill="#fff" opacity={0.5} />)}
    {night && Array.from({ length: 30 }).map((_, i) => <circle key={i} cx={-500 + ((i * 263) % 2600)} cy={-800 + ((i * 151) % 1300)} r={4} fill="#fff" opacity={0.5} />)}
    <rect x={-600} y={FLOOR} width={2800} height={900} fill={floor} />
    <rect x={-600} y={FLOOR - 16} width={2800} height={16} fill="#fff" opacity={0.7} />
  </g>
);

const Sparkle: React.FC<{ x: number; y: number; k: number; s?: number }> = ({ x, y, k, s = 1 }) => k <= 0 || k >= 1 ? null : (
  <path transform={`translate(${x} ${y}) scale(${Math.sin(k * Math.PI) * s}) rotate(${k * 90})`} d="M0 -30 L 8 -8 L 30 0 L 8 8 L 0 30 L -8 8 L -30 0 L -8 -8 Z" fill={C.sun} stroke={INK} strokeWidth={2.4} />
);
const Sparkles: React.FC<{ x: number; y: number; t: number; on: boolean; s?: number }> = ({ x, y, t, on, s = 1.2 }) => !on ? null : (
  <g>{[0, 1, 2, 3].map((i) => <Sparkle key={i} x={x + Math.cos(i * 1.7) * 150 * s} y={y + Math.sin(i * 2.3) * 110 * s} k={((t * 1.3 + i * 0.27) % 1)} s={s} />)}</g>
);

/* ---------- objetos ---------- */
const Brush: React.FC<{ paste?: number }> = ({ paste = 0 }) => (
  <g transform="rotate(-12)">
    <rect x={-10} y={-120} width={20} height={130} rx={10} fill={C.mint} stroke={INK} strokeWidth={3.6} />
    <rect x={-16} y={-160} width={32} height={46} rx={8} fill="#fff" stroke={INK} strokeWidth={3.6} />
    {paste > 0 && <ellipse cx={0} cy={-172} rx={14 * paste} ry={11 * paste} fill="#7FD8F5" stroke={INK} strokeWidth={2.4} />}
  </g>
);
const Tube: React.FC<{ x: number; y: number; sq: number }> = ({ x, y, sq }) => (
  <g transform={`translate(${x} ${y}) rotate(-8)`}>
    <path d={`M-70 ${-30 + sq * 18} L 50 -26 L 50 26 L -70 ${30 - sq * 18} Z`} fill="#fff" stroke={INK} strokeWidth={4.2} strokeLinejoin="round" />
    <rect x={-70} y={-8} width={50} height={16} rx={6} fill={C.tomato} />
    <rect x={50} y={-16} width={30} height={32} rx={6} fill={C.grape} stroke={INK} strokeWidth={3.6} />
  </g>
);
const Sink: React.FC<{ x: number }> = ({ x }) => (
  <g transform={`translate(${x} ${FLOOR})`}>
    <rect x={-150} y={-330} width={300} height={330} rx={20} fill="#fff" stroke={INK} strokeWidth={4.8} />
    <rect x={-190} y={-370} width={380} height={56} rx={24} fill="#E8F2FA" stroke={INK} strokeWidth={4.8} />
    <path d="M30 -370 v -60 h 50" stroke="#9AA9BA" strokeWidth={10.8} fill="none" strokeLinecap="round" />
    <rect x={-120} y={-620} width={240} height={200} rx={30} fill="#D5F0FF" stroke={INK} strokeWidth={4.8} />
    <path d="M-70 -590 l 40 -0 M -80 -560 l 60 0" stroke="#fff" strokeWidth={6.0} strokeLinecap="round" />
  </g>
);
const Tub: React.FC<{ x: number; water?: boolean }> = ({ x, water = true }) => (
  <g transform={`translate(${x} ${FLOOR})`}>
    <path d="M-260 -260 L 260 -260 Q 250 -20 160 -10 L -160 -10 Q -250 -20 -260 -260 Z" fill="#fff" stroke={INK} strokeWidth={5.4} strokeLinejoin="round" />
    {water && <path d="M-245 -230 Q -120 -255 0 -230 Q 120 -205 245 -230 L 240 -200 L -240 -200 Z" fill="#9EDCFF" opacity={0.8} />}
    <rect x={-280} y={-284} width={560} height={36} rx={18} fill="#F0F7FC" stroke={INK} strokeWidth={4.8} />
    <rect x={-200} y={-12} width={28} height={22} rx={8} fill={C.sun} stroke={INK} strokeWidth={3.0} /><rect x={172} y={-12} width={28} height={22} rx={8} fill={C.sun} stroke={INK} strokeWidth={3.0} />
  </g>
);
const Duck: React.FC<{ x: number; y: number; s?: number; rot?: number }> = ({ x, y, s = 1, rot = 0 }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <ellipse cx={0} cy={0} rx={46} ry={30} fill={C.sun} stroke={INK} strokeWidth={3.6} />
    <circle cx={30} cy={-34} r={24} fill={C.sun} stroke={INK} strokeWidth={3.6} />
    <path d="M50 -36 l 22 6 l -22 8 Z" fill="#FF8A3D" stroke={INK} strokeWidth={2.4} strokeLinejoin="round" />
    <circle cx={36} cy={-40} r={4} fill={INK} />
  </g>
);
const Boat: React.FC<{ x: number; y: number; s?: number; rot?: number }> = ({ x, y, s = 1, rot = 0 }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <path d="M-50 0 L 50 0 L 36 26 L -36 26 Z" fill={C.tomato} stroke={INK} strokeWidth={3.6} strokeLinejoin="round" />
    <path d="M0 0 V -64 L 40 -12 Z" fill="#fff" stroke={INK} strokeWidth={3.6} strokeLinejoin="round" />
  </g>
);
const Ball: React.FC<{ x: number; y: number; s?: number; rot?: number }> = ({ x, y, s = 1, rot = 0 }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <circle r={30} fill={C.grape} stroke={INK} strokeWidth={3.6} /><path d="M-30 0 Q 0 -18 30 0" stroke="#fff" strokeWidth={4.8} fill="none" />
  </g>
);
const Bed: React.FC<{ x: number; sq?: number }> = ({ x, sq = 0 }) => (
  <g transform={`translate(${x} ${FLOOR})`}>
    <rect x={-330} y={-300} width={40} height={300} rx={14} fill={C.woodDark} stroke={INK} strokeWidth={4.2} />
    <rect x={290} y={-200} width={40} height={200} rx={14} fill={C.woodDark} stroke={INK} strokeWidth={4.2} />
    <rect x={-320} y={-160 + sq * 14} width={640} height={110 - sq * 14} rx={24} fill="#fff" stroke={INK} strokeWidth={4.8} />
    <rect x={-320} y={-120 + sq * 14} width={640} height={80 - sq * 14} rx={20} fill={C.grape} opacity={0.85} />
    <ellipse cx={-220} cy={-170 + sq * 14} rx={80} ry={36} fill="#fff" stroke={INK} strokeWidth={4.2} />
  </g>
);
const Moon: React.FC<{ x: number; y: number; mood: 'sleep' | 'mad' | 'calm'; t: number }> = ({ x, y, mood, t }) => (
  <g transform={`translate(${x} ${y + (mood === 'mad' ? Math.sin(t * 30) * 4 : 0)})`}>
    <rect x={-160} y={-150} width={320} height={300} rx={30} fill="#1E2A5C" stroke={INK} strokeWidth={5.4} />
    <circle r={80} fill="#FFE9A8" stroke={INK} strokeWidth={4.2} />
    {mood === 'sleep' ? <g><path d="M-38 -6 q 14 12 28 0 M10 -6 q 14 12 28 0" stroke={INK} strokeWidth={4.2} fill="none" strokeLinecap="round" />
      <text x={70} y={-70 - (t * 40) % 40} fontFamily="Fredoka" fontWeight={700} fontSize={44} fill="#fff" stroke={INK} strokeWidth={2.4} paintOrder="stroke">z</text></g>
      : mood === 'mad' ? <g><circle cx={-24} cy={-8} r={14} fill="#fff" stroke={INK} strokeWidth={3.0} /><circle cx={24} cy={-8} r={14} fill="#fff" stroke={INK} strokeWidth={3.0} />
        <circle cx={-24} cy={-6} r={6} fill={INK} /><circle cx={24} cy={-6} r={6} fill={INK} /><path d="M-40 -34 l 28 10 M40 -34 l -28 10" stroke={INK} strokeWidth={4.2} strokeLinecap="round" />
        <ellipse cx={0} cy={36} rx={14} ry={10} fill={INK} /></g>
        : <g><circle cx={-24} cy={-8} r={7} fill={INK} /><circle cx={24} cy={-8} r={7} fill={INK} /><path d="M-20 26 q 20 14 40 0" stroke={INK} strokeWidth={3.6} fill="none" strokeLinecap="round" /></g>}
    <path d="M0 -150 v300 M-160 0 h320" stroke="#fff" strokeWidth={6.0} opacity={0.3} />
  </g>
);
const Book: React.FC = () => (
  <g transform="translate(14 -16) rotate(-14)"><rect x={-36} y={-26} width={72} height={52} rx={6} fill={C.tomato} stroke={INK} strokeWidth={3.6} /><path d="M0 -26 v52" stroke={INK} strokeWidth={3.0} /></g>
);
const Plate: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g transform={`translate(${x} ${y})`}>
    <ellipse rx={110} ry={30} fill="#fff" stroke={INK} strokeWidth={4.2} />
    <path d="M-60 -6 q 20 -40 40 -6 q 20 -40 40 -6 q 20 -36 36 0" stroke="#F4C04E" strokeWidth={9.6} fill="none" strokeLinecap="round" />
    <circle cx={-10} cy={-20} r={18} fill="#D9453B" stroke={INK} strokeWidth={3.0} /><circle cx={30} cy={-14} r={12} fill="#D9453B" stroke={INK} strokeWidth={2.4} />
  </g>
);
const KTable: React.FC<{ x: number }> = ({ x }) => (
  <g transform={`translate(${x} ${FLOOR})`}>
    <rect x={-250} y={-300} width={30} height={300} rx={10} fill={C.woodDark} stroke={INK} strokeWidth={4.2} />
    <rect x={220} y={-300} width={30} height={300} rx={10} fill={C.woodDark} stroke={INK} strokeWidth={4.2} />
    <rect x={-290} y={-330} width={580} height={46} rx={18} fill={C.wood} stroke={INK} strokeWidth={4.8} />
    <path d="M-290 -296 h580" stroke="#fff" strokeWidth={3.6} opacity={0.3} />
  </g>
);
const Shelf: React.FC<{ x: number; off: number }> = ({ x, off }) => (
  <g transform={`translate(${x - off} ${FLOOR})`}>
    {[0, 1, 2].map((r) => (
      <g key={r} transform={`translate(0 ${-180 - r * 170})`}>
        <rect x={-1400} y={0} width={4200} height={20} fill="#C0C8D6" stroke={INK} strokeWidth={3.0} />
        {Array.from({ length: 34 }).map((_, i) => <rect key={i} x={-1380 + i * 124} y={-96 + ((i * 7 + r) % 3) * 10} width={92} height={96 - ((i * 7 + r) % 3) * 10} rx={12}
          fill={[C.tomato, C.sun, C.mint, C.grape, C.pink, '#5BB8FF'][(i + r * 2) % 6]} stroke={INK} strokeWidth={3.0} />)}
      </g>
    ))}
  </g>
);
const Cart: React.FC<{ x: number; t: number; moving: boolean }> = ({ x, t, moving }) => (
  <g transform={`translate(${x} ${FLOOR})`}>
    <path d="M-150 -260 L 150 -260 L 120 -70 L -120 -70 Z" fill="#E4EBF5" stroke={INK} strokeWidth={4.8} strokeLinejoin="round" />
    {[-90, -30, 30, 90].map((gx) => <path key={gx} d={`M${gx} -255 L ${gx * 0.85} -75`} stroke={INK} strokeWidth={2.4} opacity={0.5} />)}
    <rect x={-120} y={-300} width={70} height={60} rx={8} fill={C.mint} stroke={INK} strokeWidth={3.0} /><circle cx={40} cy={-280} r={34} fill={C.tomato} stroke={INK} strokeWidth={3.0} />
    <path d="M-150 -260 L -200 -300" stroke={INK} strokeWidth={7.2} strokeLinecap="round" />
    {[-90, 90].map((wx) => <g key={wx} transform={`translate(${wx} -30) rotate(${moving ? t * 400 : 0})`}><circle r={30} fill="#555" stroke={INK} strokeWidth={3.6} /><path d="M-20 0 h40" stroke="#ccc" strokeWidth={3.6} /></g>)}
  </g>
);
const Roll: React.FC<{ x: number; y: number; rot?: number }> = ({ x, y, rot = 0 }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot})`}>
    <rect x={-40} y={-44} width={80} height={88} rx={16} fill="#fff" stroke={INK} strokeWidth={3.6} />
    <ellipse cx={0} cy={-44} rx={40} ry={12} fill="#F2F2F2" stroke={INK} strokeWidth={3.0} /><ellipse cx={0} cy={-44} rx={12} ry={4} fill="#C8B79A" />
  </g>
);
const Basket: React.FC<{ x: number }> = ({ x }) => (
  <g transform={`translate(${x} ${FLOOR})`}>
    <path d="M-110 -150 L 110 -150 L 90 0 L -90 0 Z" fill="#E7B46E" stroke={INK} strokeWidth={4.8} strokeLinejoin="round" />
    {[-100, -60, -20].map((yy) => <path key={yy} d={`M-100 ${yy} h200`} stroke="#B9844A" strokeWidth={4.8} />)}
  </g>
);


/* ---------- objetos do lote 2 ---------- */
const Hourglass: React.FC<{ x: number; y: number; k: number; t: number }> = ({ x, y, k, t }) => (
  <g transform={`translate(${x} ${y})`}>
    <rect x={-70} y={-150} width={140} height={20} rx={8} fill={C.woodDark} stroke={INK} strokeWidth={4} />
    <rect x={-70} y={130} width={140} height={20} rx={8} fill={C.woodDark} stroke={INK} strokeWidth={4} />
    <path d="M-55 -130 L 55 -130 Q 55 -40 8 0 Q 55 40 55 130 L -55 130 Q -55 40 -8 0 Q -55 -40 -55 -130 Z" fill="#E8F6FF" stroke={INK} strokeWidth={4} opacity={0.95} />
    <path d={`M${-45 * (1 - k)} ${-110 + 100 * k} L ${45 * (1 - k)} ${-110 + 100 * k} L 0 -6 Z`} fill={C.sun} />
    <path d={`M-48 120 Q 0 ${120 - 110 * k} 48 120 Z`} fill={C.sun} />
    {k > 0 && k < 1 && <rect x={-3} y={-4} width={6} height={120} fill={C.sun} opacity={0.8 + 0.2 * Math.sin(t * 30)} />}
  </g>
);
const Cookie: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <g transform={`scale(${s})`}><circle r={30} fill="#D9A066" stroke={INK} strokeWidth={4} />
    {[[-10, -8], [10, 4], [-4, 12], [12, -12]].map(([a, b], i) => <circle key={i} cx={a} cy={b} r={5} fill="#5A3A22" />)}</g>
);
const TeddyS: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <g transform={`scale(${s})`}>
    <circle cx={-30} cy={-62} r={16} fill="#B97A47" stroke={INK} strokeWidth={3.5} /><circle cx={30} cy={-62} r={16} fill="#B97A47" stroke={INK} strokeWidth={3.5} />
    <ellipse cy={20} rx={40} ry={44} fill="#B97A47" stroke={INK} strokeWidth={4} />
    <circle cy={-34} r={38} fill="#C98B55" stroke={INK} strokeWidth={4} />
    <ellipse cy={-24} rx={16} ry={11} fill="#F0D2AE" /><circle cy={-28} r={5} fill={INK} />
    <circle cx={-13} cy={-42} r={5} fill={INK} /><circle cx={13} cy={-42} r={5} fill={INK} />
  </g>
);
const ChipBag: React.FC<{ open: number }> = ({ open }) => (
  <g transform="rotate(-8)">
    <path d={`M-40 -70 L 40 -70 L 46 70 L -46 70 Z`} fill={C.tomato} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
    <path d={`M-40 -70 l 10 -12 l 10 12 l 10 -12 l 10 12 l 10 -12 l 10 12 l 10 -12 l 10 12`} fill={open > 0 ? 'none' : C.tomato} stroke={INK} strokeWidth={4} />
    <circle cy={6} r={24} fill={C.sun} stroke={INK} strokeWidth={3} />
  </g>
);
const Register: React.FC<{ x: number; beep: number }> = ({ x, beep }) => (
  <g transform={`translate(${x} ${FLOOR})`}>
    <rect x={-170} y={-260} width={340} height={260} rx={22} fill="#7BC7A8" stroke={INK} strokeWidth={5} />
    <rect x={-190} y={-290} width={380} height={40} rx={14} fill="#E9F3EE" stroke={INK} strokeWidth={5} />
    <rect x={40} y={-420} width={110} height={130} rx={14} fill="#55606E" stroke={INK} strokeWidth={5} />
    <rect x={54} y={-404} width={82} height={50} rx={8} fill={beep > 0 ? '#9BFFB8' : '#2B3440'} />
    {beep > 0 && <text x={95} y={-372} textAnchor="middle" fontFamily="Fredoka" fontWeight={700} fontSize={30} fill="#1E5A35">BEEP</text>}
  </g>
);
const Noodle: React.FC<{ x: number; y: number; r?: number }> = ({ x, y, r = 0 }) => (
  <path transform={`translate(${x} ${y}) rotate(${r})`} d="M-18 0 q 9 -12 18 0 t 18 0" stroke="#F4C04E" strokeWidth={9} fill="none" strokeLinecap="round" />
);


const GiftBox: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <g transform={`scale(${s})`}><rect x={-44} y={-40} width={88} height={80} rx={10} fill={C.grape} stroke={INK} strokeWidth={4} />
    <rect x={-8} y={-40} width={16} height={80} fill={C.sun} /><rect x={-44} y={-8} width={88} height={16} fill={C.sun} />
    <path d="M0 -40 C -30 -70 -40 -40 0 -40 C 40 -40 30 -70 0 -40 Z" fill={C.sun} stroke={INK} strokeWidth={3} /></g>
);
const Bin: React.FC<{ x: number }> = ({ x }) => (
  <g transform={`translate(${x} ${FLOOR})`}><path d="M-70 -200 L 70 -200 L 56 0 L -56 0 Z" fill="#4FBF8F" stroke={INK} strokeWidth={4.5} strokeLinejoin="round" />
    <rect x={-80} y={-220} width={160} height={26} rx={10} fill="#3AA57A" stroke={INK} strokeWidth={4} />
    {[-30, 0, 30].map((xx) => <path key={xx} d={`M${xx} -170 V -30`} stroke="#fff" strokeWidth={6} opacity={0.4} />)}</g>
);
const Wrapper: React.FC = () => (<path d="M-22 -14 L 22 -14 L 26 14 L -26 14 Z" fill={C.pink} stroke={INK} strokeWidth={3} transform="rotate(-12)" />);
const Shoe: React.FC<{ c?: string }> = ({ c = '#FF7B6B' }) => (<g><path d="M-40 10 Q -40 -22 -10 -22 L 10 -6 L 40 0 Q 46 10 40 14 L -40 14 Z" fill={c} stroke={INK} strokeWidth={4} strokeLinejoin="round" /><rect x={-40} y={10} width={84} height={8} rx={4} fill="#fff" stroke={INK} strokeWidth={2.5} /></g>);
const ShoeRack: React.FC<{ x: number }> = ({ x }) => (
  <g transform={`translate(${x} ${FLOOR})`}>{[0, 1].map((r) => <rect key={r} x={-130} y={-60 - r * 90} width={260} height={16} rx={6} fill={C.woodDark} stroke={INK} strokeWidth={4} />)}
    <rect x={-136} y={-200} width={16} height={200} rx={6} fill={C.woodDark} stroke={INK} strokeWidth={4} /><rect x={120} y={-200} width={16} height={200} rx={6} fill={C.woodDark} stroke={INK} strokeWidth={4} /></g>
);
const Grass: React.FC = () => (
  <g><rect x={-600} y={-900} width={2800} height={FLOOR + 900} fill="#BDE9FF" /><circle cx={1300} cy={150} r={70} fill="#FFE07A" />
    <ellipse cx={300} cy={160} rx={120} ry={40} fill="#fff" /><ellipse cx={900} cy={110} rx={90} ry={30} fill="#fff" />
    <path d={`M-600 ${FLOOR - 120} Q 300 ${FLOOR - 220} 1100 ${FLOOR - 130} T 2200 ${FLOOR - 120} V 1600 H -600 Z`} fill="#9EDB7E" />
    <rect x={-600} y={FLOOR} width={2800} height={900} fill="#86CC66" /></g>
);
const Bulb: React.FC<{ x: number; y: number; on: boolean; sad?: boolean }> = ({ x, y, on, sad }) => (
  <g transform={`translate(${x} ${y})`}><path d="M0 -140 V -60" stroke={INK} strokeWidth={4} />
    {on && <circle r={90} fill="#FFF2A8" opacity={0.45} />}
    <circle r={44} fill={on ? '#FFE07A' : '#E9EDF2'} stroke={INK} strokeWidth={4} /><rect x={-18} y={-66} width={36} height={24} rx={6} fill="#9AA5B4" stroke={INK} strokeWidth={3} />
    {sad && <g><circle cx={-14} cy={-4} r={5} fill={INK} /><circle cx={14} cy={-4} r={5} fill={INK} /><path d="M-12 18 q 12 -10 24 0" stroke={INK} strokeWidth={4} fill="none" /></g>}</g>
);
const Switch: React.FC<{ x: number; on: boolean }> = ({ x, on }) => (
  <g transform={`translate(${x} ${FLOOR - 330})`}><rect x={-30} y={-44} width={60} height={88} rx={10} fill="#fff" stroke={INK} strokeWidth={4} /><rect x={-10} y={on ? -30 : 0} width={20} height={30} rx={6} fill={C.grape} /></g>
);

/* ---------- objetos do lote 4 (01/12/2026) ---------- */
const Backpack: React.FC<{ x: number; open: number }> = ({ x, open }) => (
  <g transform={`translate(${x} ${FLOOR})`}>
    <path d="M-110 -40 Q -120 -250 0 -260 Q 120 -250 110 -40 Q 110 0 70 0 L -70 0 Q -110 0 -110 -40 Z" fill={C.tomato} stroke={INK} strokeWidth={4.5} strokeLinejoin="round" />
    <rect x={-70} y={-120} width={140} height={80} rx={20} fill="#FF8A7E" stroke={INK} strokeWidth={4} />
    <path d={`M-90 -200 Q 0 ${-200 - 40 * open} 90 -200`} stroke={INK} strokeWidth={4} fill="none" />
    <path d="M-60 -250 Q 0 -310 60 -250" stroke={INK} strokeWidth={10} fill="none" strokeLinecap="round" />
    <ellipse cx={-50} cy={-200} rx={16} ry={30} fill="#fff" opacity={0.35} />
  </g>
);
const Pencil: React.FC = () => (
  <g transform="rotate(-30)"><rect x={-10} y={-60} width={20} height={100} rx={4} fill={C.sun} stroke={INK} strokeWidth={3.6} /><path d="M-10 40 L 0 64 L 10 40 Z" fill="#F7D9B5" stroke={INK} strokeWidth={3} /><rect x={-10} y={-74} width={20} height={16} rx={4} fill={C.pink} stroke={INK} strokeWidth={3} /></g>
);
const Clock: React.FC<{ x: number; y: number; ring: boolean; t: number }> = ({ x, y, ring, t }) => (
  <g transform={`translate(${x + (ring ? Math.sin(t * 60) * 6 : 0)} ${y}) rotate(${ring ? Math.sin(t * 40) * 8 : 0})`}>
    <circle cx={-46} cy={-62} r={22} fill={C.sun} stroke={INK} strokeWidth={4} /><circle cx={46} cy={-62} r={22} fill={C.sun} stroke={INK} strokeWidth={4} />
    <circle r={78} fill="#fff" stroke={INK} strokeWidth={5} /><circle r={62} fill="#FFF7EC" />
    <path d="M0 0 V -44 M0 0 L 30 14" stroke={INK} strokeWidth={6} strokeLinecap="round" /><circle r={7} fill={INK} />
    {ring && <path d="M-110 -40 l -26 -10 M110 -40 l 26 -10 M-118 0 h -30 M118 0 h 30" stroke={C.tomato} strokeWidth={6} strokeLinecap="round" />}
  </g>
);
const Crayon: React.FC<{ c: string }> = ({ c }) => (
  <g><rect x={-11} y={-50} width={22} height={80} rx={6} fill={c} stroke={INK} strokeWidth={3} /><path d="M-11 -50 L 0 -72 L 11 -50 Z" fill={c} stroke={INK} strokeWidth={3} /><rect x={-11} y={-20} width={22} height={14} fill="#fff" opacity={0.5} /></g>
);
const CrayonBox: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g transform={`translate(${x} ${y})`}><rect x={-80} y={-70} width={160} height={70} rx={10} fill={C.grape} stroke={INK} strokeWidth={4} /><text x={0} y={-24} textAnchor="middle" fontFamily="Fredoka" fontWeight={700} fontSize={30} fill="#fff">ABC</text></g>
);
const Slide: React.FC<{ x: number }> = ({ x }) => (
  <g transform={`translate(${x} ${FLOOR})`}>
    {[0, 1, 2, 3, 4].map((i) => <rect key={i} x={-150} y={-90 - i * 80} width={90} height={12} rx={6} fill="#fff" stroke={INK} strokeWidth={3} />)}
    <rect x={-160} y={-460} width={20} height={460} rx={8} fill={C.bo} stroke={INK} strokeWidth={4} /><rect x={-70} y={-460} width={20} height={460} rx={8} fill={C.bo} stroke={INK} strokeWidth={4} />
    <rect x={-170} y={-480} width={140} height={30} rx={10} fill={C.sun} stroke={INK} strokeWidth={4} />
    <path d="M-40 -470 Q 120 -420 180 -60 Q 200 0 280 0 L 300 -40 Q 230 -40 220 -90 Q 160 -460 -40 -500 Z" fill={C.tomato} stroke={INK} strokeWidth={4.5} strokeLinejoin="round" />
  </g>
);
const SwingSet: React.FC<{ x: number; ang: number; rider: 'bo' | 'none'; t: number }> = ({ x, ang, rider, t }) => (
  <g transform={`translate(${x} ${FLOOR})`}>
    <path d="M-300 0 L -220 -620 L 220 -620 L 300 0" stroke={C.woodDark} strokeWidth={22} fill="none" strokeLinejoin="round" />
    <path d="M-300 0 L -220 -620 L 220 -620 L 300 0" stroke={INK} strokeWidth={4} fill="none" opacity={0.4} />
    <g transform={`translate(0 -610) rotate(${ang * 40})`}>
      <path d="M-70 0 V 470 M70 0 V 470" stroke="#8A7A6A" strokeWidth={6} />
      {rider === 'bo' && <BoBunny x={0} y={545} s={0.95} t={t} viseme="grin" happyEyes armL={0.75} armR={0.75} />}
      <rect x={-90} y={460} width={180} height={26} rx={10} fill={C.sun} stroke={INK} strokeWidth={4} />
    </g>
  </g>
);
const Rain: React.FC<{ t: number }> = ({ t }) => (
  <g opacity={0.8}>{Array.from({ length: 36 }).map((_, i) => { const x = -200 + ((i * 97) % 1900), y = -300 + (((t * 900) + i * 137) % 1100); return <path key={i} d={`M${x} ${y} l -10 40`} stroke="#7CC8F5" strokeWidth={6} strokeLinecap="round" />; })}
    <ellipse cx={400} cy={120} rx={260} ry={70} fill="#C9D6E6" /><ellipse cx={1100} cy={90} rx={300} ry={80} fill="#C9D6E6" /></g>
);
const Puddle: React.FC<{ x: number }> = ({ x }) => (<ellipse cx={x} cy={FLOOR + 14} rx={180} ry={26} fill="#8FD3FF" stroke={INK} strokeWidth={3} opacity={0.9} />);
const Stand: React.FC<{ x: number }> = ({ x }) => (
  <g transform={`translate(${x} ${FLOOR})`}><path d="M-60 0 L -50 -150 L 50 -150 L 60 0 Z" fill={C.grape} stroke={INK} strokeWidth={4} /><rect x={-66} y={-165} width={132} height={22} rx={8} fill="#A98BFF" stroke={INK} strokeWidth={4} /></g>
);
const Rug: React.FC<{ x: number }> = ({ x }) => (<ellipse cx={x} cy={FLOOR + 12} rx={300} ry={30} fill="#FFD6A5" stroke={INK} strokeWidth={3} />);
const Umbrella: React.FC<{ open: number; drip?: boolean; t?: number }> = ({ open, drip, t = 0 }) => (
  <g>
    <path d="M0 0 V -150" stroke={INK} strokeWidth={6} /><path d="M0 0 q 0 26 -20 20" stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />
    {open > 0.3 ? <g transform={`translate(0 -150) scale(${open} 1)`}><path d="M-140 0 Q -140 -110 0 -120 Q 140 -110 140 0 Q 105 -22 70 0 Q 35 -22 0 0 Q -35 -22 -70 0 Q -105 -22 -140 0 Z" fill={C.pink} stroke={INK} strokeWidth={4} strokeLinejoin="round" /></g>
      : <path d="M0 -150 L -22 -40 L 22 -40 Z" fill={C.pink} stroke={INK} strokeWidth={4} strokeLinejoin="round" />}
    {drip && [0, 1, 2].map((i) => <circle key={i} cx={-120 + i * 120} cy={-140 + ((t * 300 + i * 50) % 160)} r={8} fill="#7CC8F5" />)}
  </g>
);
const Mat: React.FC<{ x: number }> = ({ x }) => (<rect x={x - 120} y={FLOOR - 6} width={240} height={22} rx={8} fill="#9CCB7A" stroke={INK} strokeWidth={3} />);
const Boot: React.FC = () => (<g><path d="M-26 -70 L 20 -70 L 22 -6 L 52 0 Q 56 18 40 20 L -26 20 Z" fill="#FFC83A" stroke={INK} strokeWidth={4} strokeLinejoin="round" /><rect x={-26} y={12} width={80} height={10} rx={4} fill="#C47E44" /></g>);
const Plant: React.FC<{ x: number; y: number; droop: number; t: number }> = ({ x, y, droop, t }) => (
  <g transform={`translate(${x} ${y})`}>
    {[-1, 0, 1].map((i) => { const a = i * 30 + droop * i * 50 + Math.sin(t * 2 + i) * 3; return <g key={i} transform={`translate(0 -100) rotate(${a})`}><path d={`M0 0 Q ${10 * i} -80 0 ${-150 + droop * 60}`} stroke="#5BB35B" strokeWidth={9} fill="none" strokeLinecap="round" />
      <ellipse cx={0} cy={-150 + droop * 60} rx={34} ry={20} fill={droop > 0.6 ? '#A9C46A' : '#6DCB6D'} stroke={INK} strokeWidth={3} transform={`rotate(${droop * 60 * (i || 1)} 0 ${-150 + droop * 60})`} /></g>; })}
    <path d="M-80 -110 L 80 -110 L 62 0 L -62 0 Z" fill="#E98A5C" stroke={INK} strokeWidth={4.5} strokeLinejoin="round" /><rect x={-92} y={-126} width={184} height={28} rx={10} fill="#F2A37A" stroke={INK} strokeWidth={4} />
    {droop < 0.4 && <g><circle cx={-24} cy={-60} r={6} fill={INK} /><circle cx={24} cy={-60} r={6} fill={INK} /><path d="M-14 -40 q 14 12 28 0" stroke={INK} strokeWidth={4} fill="none" /></g>}
    {droop >= 0.4 && <g><path d="M-30 -62 h 14 M16 -62 h 14" stroke={INK} strokeWidth={5} strokeLinecap="round" /><path d="M-14 -34 q 14 -12 28 0" stroke={INK} strokeWidth={4} fill="none" /></g>}
  </g>
);
const Can: React.FC<{ tilt: number }> = ({ tilt }) => (
  <g transform={`rotate(${tilt * 40})`}><rect x={-40} y={-60} width={80} height={70} rx={14} fill="#43D6A8" stroke={INK} strokeWidth={4} /><path d="M40 -40 L 100 -80" stroke={INK} strokeWidth={14} strokeLinecap="round" /><path d="M40 -40 L 100 -80" stroke="#43D6A8" strokeWidth={8} strokeLinecap="round" /><path d="M-30 -60 Q 0 -110 30 -60" stroke={INK} strokeWidth={6} fill="none" /></g>
);
const Flower: React.FC<{ x: number; sad: boolean; t: number }> = ({ x, sad, t }) => (
  <g transform={`translate(${x} ${FLOOR}) rotate(${Math.sin(t * 2) * 3})`}>
    <path d="M0 0 Q 14 -120 0 -240" stroke="#5BB35B" strokeWidth={10} fill="none" /><ellipse cx={30} cy={-110} rx={36} ry={16} fill="#6DCB6D" stroke={INK} strokeWidth={3} transform="rotate(-30 30 -110)" />
    <g transform="translate(0 -250)">{[0, 1, 2, 3, 4, 5].map((i) => <ellipse key={i} cx={Math.cos(i * 1.047) * 44} cy={Math.sin(i * 1.047) * 44} rx={30} ry={24} fill={C.pink} stroke={INK} strokeWidth={3} />)}
      <circle r={34} fill={C.sun} stroke={INK} strokeWidth={4} />
      {sad ? <g><path d="M-16 -6 h10 M6 -6 h10" stroke={INK} strokeWidth={4} /><path d="M-10 16 q 10 -8 20 0" stroke={INK} strokeWidth={4} fill="none" /></g>
        : <g><circle cx={-11} cy={-5} r={5} fill={INK} /><circle cx={11} cy={-5} r={5} fill={INK} /><path d="M-10 10 q 10 9 20 0" stroke={INK} strokeWidth={4} fill="none" /></g>}</g>
  </g>
);
const Tablet: React.FC<{ on: boolean; t: number }> = ({ on, t }) => (
  <g transform="rotate(-8)"><rect x={-60} y={-90} width={120} height={160} rx={16} fill="#5E4A6E" stroke={INK} strokeWidth={4} />
    <rect x={-48} y={-76} width={96} height={130} rx={8} fill={on ? '#9EE6FF' : '#3B3350'} />
    {on && <g><circle cx={-14 + Math.sin(t * 6) * 18} cy={-20} r={14} fill={C.sun} /><rect x={-30} y={16} width={60} height={14} rx={7} fill={C.pink} opacity={0.6 + 0.4 * Math.sin(t * 9)} /></g>}</g>
);
const Charger: React.FC<{ x: number }> = ({ x }) => (
  <g transform={`translate(${x} ${FLOOR})`}><rect x={-110} y={-110} width={220} height={110} rx={12} fill={C.wood} stroke={INK} strokeWidth={4} /><path d="M60 -110 Q 90 -60 110 -60" stroke={INK} strokeWidth={5} fill="none" /></g>
);
const ToyCar: React.FC = () => (
  <g><path d="M-60 0 L -60 -30 Q -50 -40 -30 -40 L -10 -64 L 30 -64 L 48 -40 Q 62 -38 62 -20 L 62 0 Z" fill={C.tomato} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
    <rect x={-2} y={-58} width={30} height={20} rx={4} fill="#BDE6FF" /><circle cx={-34} cy={2} r={16} fill="#3B3350" stroke={INK} strokeWidth={3} /><circle cx={38} cy={2} r={16} fill="#3B3350" stroke={INK} strokeWidth={3} /></g>
);
const Blanket: React.FC<{ x: number; mess: number }> = ({ x, mess }) => (
  <g transform={`translate(${x} ${FLOOR})`}>
    <path d={`M-320 -160 Q ${-200} ${-160 - 90 * mess} ${-60} ${-160 + 40 * mess} Q ${80} ${-160 - 110 * mess} ${200} ${-160 + 30 * mess} Q ${300} ${-150 - 60 * mess} 320 -160 L 320 -50 Q ${330} ${-50 + 60 * mess} ${300} ${-40 + 90 * mess} L -320 -50 Z`} fill="#7E63E8" stroke={INK} strokeWidth={4.8} strokeLinejoin="round" />
    {mess < 0.3 && <path d="M-300 -120 h600" stroke="#fff" strokeWidth={6} opacity={0.4} />}
    <ellipse cx={-220 + mess * 520} cy={-170 + mess * 160} rx={80} ry={36} fill="#fff" stroke={INK} strokeWidth={4.2} transform={`rotate(${mess * 30} ${-220 + mess * 520} ${-170 + mess * 160})`} />
  </g>
);
const Drawer: React.FC<{ x: number; open: boolean }> = ({ x, open }) => (
  <g transform={`translate(${x} ${FLOOR})`}><rect x={-160} y={-340} width={320} height={340} rx={18} fill={C.wood} stroke={INK} strokeWidth={4.5} />
    {[0, 1, 2].map((i) => <g key={i} transform={`translate(${i === 0 && open ? -30 : 0} ${-320 + i * 105})`}><rect x={-140} y={0} width={280} height={90} rx={12} fill="#F2BC86" stroke={INK} strokeWidth={4} /><rect x={-30} y={38} width={60} height={14} rx={7} fill={C.woodDark} /></g>)}</g>
);
const Pajama: React.FC<{ fold: number }> = ({ fold }) => (
  <g transform={`scale(${1 - fold * 0.35} ${1 - fold * 0.5})`}><path d="M-60 -60 L -20 -70 Q 0 -56 20 -70 L 60 -60 L 90 -20 L 60 -4 L 56 60 L -56 60 L -60 -4 L -90 -20 Z" fill="#A98BFF" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
    {[-30, 0, 30].map((xx) => <circle key={xx} cx={xx} cy={10 + (xx % 20)} r={8} fill={C.sun} />)}</g>
);

/* ---------- as cenas ---------- */
export const Scene: React.FC<SceneP> = ({ cena, side, p, t, res, blink, mouth = 0 }) => {
  const won = res > 0, lost = res < 0;
  const face = (base: any) => ({ mouth, ...base, ...(won ? { happyEyes: true, viseme: 'grin' } : lost ? { viseme: 'frown', brow: 0.6 } : {}) });
  const bo = (o: any) => <BoBunny x={BX} y={FLOOR} s={BS} t={t} blink={blink} {...face(o)} />;
  const k = ease(p);

  if (cena === 'teeth') {
    if (side === 'A') return (
      <g><Bg wall="#BDE6FF" wall2="#E6F6FF" floor="#9FD3F0" tiles /><Sink x={1180} /><Tube x={1110} y={FLOOR - 400} sq={cl(p * 4) * 0.4} />
        {bo({ armR: 0.3, look: [0.6, -0.4], viseme: p > 0.5 ? 'grin' : 'smile', holdR: <Brush paste={cl((p - 0.15) * 4)} /> })}
        <Sparkles x={BX} y={HEAD.y + 60} t={t} on={p > 0.5} /></g>);
    const foam = cl((p - 0.15) / 0.7);
    return (
      <g><Bg wall="#BDE6FF" wall2="#E6F6FF" floor="#9FD3F0" tiles /><Sink x={1180} /><Tube x={1110} y={FLOOR - 400} sq={1} />
        {bo({ armR: 0.3, viseme: foam > 0.4 ? 'wow' : 'o', look: [0.7, -0.6], holdR: <Brush paste={1} /> })}
        {Array.from({ length: 22 }).map((_, i) => {
          const a = i * 2.4, r = (60 + (i % 5) * 50) * foam;
          return <circle key={i} cx={BX + 150 + Math.cos(a) * r * 1.5} cy={FLOOR - 330 + Math.sin(a) * r - foam * 40 + Math.sin(t * 6 + i) * 6} r={(40 + (i % 4) * 16) * foam} fill="#F4FCFF" stroke="#9CC9E4" strokeWidth={3.0} />;
        })}
        {foam > 0.3 && Array.from({ length: 6 }).map((_, i) => <circle key={i} cx={BX + 260 + Math.sin(i * 3 + t * 2) * 260} cy={FLOOR - 450 - ((t * 120 + i * 90) % 400)} r={14} fill="none" stroke="#9CC9E4" strokeWidth={2.4} />)}
      </g>);
  }
  if (cena === 'towel') {
    if (side === 'A') {
      const walk = cl(p / 0.8);
      const x = lerp(BX, BX + 240, ease(walk));
      return (
        <g><Bg wall="#FFE1EC" wall2="#FFF3F7" floor="#F7B9CC" tiles /><Tub x={1260} />
          <ellipse cx={lerp(BX, x, 0.5)} cy={FLOOR + 10} rx={120 + 260 * k} ry={22 + 26 * k} fill="#8FD3FF" opacity={0.85} stroke="#5AAEE0" strokeWidth={3.0} />
          <Duck x={lerp(BX, x, 0.5) - 120} y={FLOOR - 4} s={0.6 * k} rot={Math.sin(t * 5) * 8} />
          <BoBunny x={x} y={FLOOR} s={BS} t={t} blink={blink} walk={walk > 0 && walk < 1 ? t * 1.6 : 0} {...face({ viseme: 'o', look: [1, 0], armR: 0.1 })} />
          {Array.from({ length: 8 }).map((_, i) => <path key={i} transform={`translate(${x - 120 + i * 34} ${FLOOR - 420 + ((t * 600 + i * 70) % 380)})`} d="M0 -14 Q 10 0 0 8 Q -10 0 0 -14 Z" fill="#7CC8F5" stroke={INK} strokeWidth={1.8} />)}
        </g>);
    }
    const wrap = cl((p - 0.05) / 0.5), fluff = cl((p - 0.6) / 0.3);
    return (
      <g><Bg wall="#FFE1EC" wall2="#FFF3F7" floor="#F7B9CC" tiles /><Tub x={1260} />
        {bo({ viseme: fluff > 0 ? 'grin' : 'smile', happyEyes: fluff > 0.5, armR: 0.2, look: [0.3, -0.2], headTilt: wrap > 0 && fluff < 1 ? Math.sin(t * 22) * 6 : 0 })}
        {wrap > 0 && <g transform={`translate(${BX + Math.sin(t * 22) * 8 * (1 - fluff)} ${FLOOR - 150 * BS})`}>
          <rect x={-130} y={-90 * wrap} width={260} height={180 * wrap} rx={44} fill={C.pink} stroke={INK} strokeWidth={4.8} />
          <path d="M-130 -30 h260 M-130 30 h260" stroke="#fff" strokeWidth={8} opacity={0.6} /></g>}
        {fluff > 0 && Array.from({ length: 10 }).map((_, i) => <circle key={i} cx={BX + Math.cos(i * 0.63) * 185} cy={HEAD.y + Math.sin(i * 0.63) * 175} r={30 * fluff} fill="#FFF8EE" stroke="#E8D9C4" strokeWidth={2.4} />)}
        <Sparkles x={BX} y={HEAD.y} t={t} on={fluff > 0.5} />
      </g>);
  }
  if (cena === 'bed') {
    if (side === 'A') {
      const lie = cl((p - 0.45) / 0.3);
      const bx = lerp(BX, 900, ease(lie)), by = lerp(FLOOR, FLOOR - 120, ease(lie));
      return (
        <g><Bg wall="#3B4A8C" wall2="#26306A" floor="#6C5BA8" night /><Moon x={260} y={260} mood={p > 0.75 ? 'sleep' : 'calm'} t={t} /><Bed x={1100} />
          <BoBunny x={bx} y={by} s={BS * lerp(1, 0.9, lie)} t={t} blink={p > 0.75 ? 0.08 : blink} suit="#8A63FF" walk={lie > 0 && lie < 1 ? t * 1.6 : 0}
            {...face({ viseme: p > 0.3 && p < 0.55 ? 'o' : 'smile', armR: lie > 0 ? 0.1 : 0.55, holdR: lie > 0 ? null : <Book />, look: [0.6, -0.2] })} />
          {lie > 0 && <g opacity={ease(lie)}><rect x={780} y={FLOOR - 268} width={540} height={190} rx={50} fill="#7E63E8" stroke={INK} strokeWidth={4.8} />
            <path d="M800 -0 h500" transform={`translate(0 ${FLOOR - 300})`} stroke="#fff" strokeWidth={6.0} opacity={0.4} /></g>}
          {p > 0.75 && <text x={1050} y={FLOOR - 560 - ((t * 50) % 50)} fontFamily="Fredoka" fontWeight={700} fontSize={70} fill="#fff" stroke={INK} strokeWidth={3.6} paintOrder="stroke">z z</text>}
        </g>);
    }
    const jumping = p > 0.05;
    const hy = jumping ? Math.abs(Math.sin(t * 7.5)) * 190 : 0;
    return (
      <g><Bg wall="#3B4A8C" wall2="#26306A" floor="#6C5BA8" night /><Moon x={260} y={260} mood={jumping ? 'mad' : 'calm'} t={t} />
        <Bed x={980} sq={jumping ? 1 - Math.abs(Math.sin(t * 7.5)) : 0} />
        <BoBunny x={980} y={FLOOR - 150 - hy} s={BS} t={t} blink={blink} bounce={jumping ? 1 : 0} {...face({ viseme: 'grin', armL: jumping ? 0.9 : 0.1, armR: jumping ? 0.9 : 0.1, look: [0, -0.5] })} />
        {jumping && <text x={420} y={520} fontFamily="Fredoka" fontWeight={700} fontSize={90} fill={C.sun} stroke={INK} strokeWidth={6.0} paintOrder="stroke" transform={`rotate(-10 420 520)`}>BOING!</text>}
      </g>);
  }
  if (cena === 'napkin') {
    const sauce = '#D9453B';
    if (side === 'A') {
      const rub = cl(p / 0.7);
      return (
        <g><Bg wall="#FFF0C8" wall2="#FFF8E4" floor="#E9B987" /><KTable x={1180} /><Plate x={1130} y={FLOOR - 340} />
          {bo({ hands: rub < 1 ? sauce : '#FFF3E2', armR: 0.25 + Math.abs(Math.sin(t * 9)) * 0.15 * (rub > 0 && rub < 1 ? 1 : 0), armL: 0.1, viseme: p > 0.6 ? 'o' : 'grin', look: [0, 0.6] })}
          {[[-30, -230], [30, -210], [-10, -190], [40, -250], [-50, -200]].map(([dx, dy], i) => <ellipse key={i} cx={BX + dx * BS} cy={FLOOR + dy * BS} rx={26 * cl(rub * 5 - i)} ry={14 * cl(rub * 5 - i)} fill={sauce} opacity={0.9} transform={`rotate(${i * 30} ${BX + dx * BS} ${FLOOR + dy * BS})`} />)}
        </g>);
    }
    const wipe = cl(p / 0.7);
    return (
      <g><Bg wall="#FFF0C8" wall2="#FFF8E4" floor="#E9B987" /><KTable x={1180} /><Plate x={1130} y={FLOOR - 340} />
        {bo({ hands: wipe < 0.6 ? sauce : '#FFF3E2', armR: 0.45 + Math.sin(t * 14) * 0.08 * (wipe < 1 && wipe > 0 ? 1 : 0), viseme: 'grin', look: [0.4, 0.3],
          holdR: wipe > 0 && wipe < 1 ? <rect x={-34} y={-34} width={68} height={68} rx={8} fill="#fff" stroke={INK} strokeWidth={3.0} transform="rotate(12)" /> : null })}
        <Sparkles x={BX + 80} y={FLOOR - 240} t={t} on={wipe >= 1} s={0.9} />
      </g>);
  }
  if (cena === 'cart') {
    if (side === 'A') {
      const off = p > 0 ? p * 500 : 0;
      return (
        <g><Bg wall="#DFF3E8" wall2="#F2FBF6" floor="#CFE3D8" /><Shelf x={0} off={off} />
          <Cart x={BX + 300} t={t} moving={p > 0 && p < 1} />
          <BoBunny x={BX} y={FLOOR} s={BS} t={t} blink={blink} walk={p > 0 && p < 1 ? t * 1.6 : 0} {...face({ armR: 0.62, look: [1, -0.2], viseme: 'smile' })} />
        </g>);
    }
    const dive = cl(p / 0.35), fall = cl((p - 0.35) / 0.6);
    const px = 1150;
    return (
      <g><Bg wall="#DFF3E8" wall2="#F2FBF6" floor="#CFE3D8" /><Shelf x={0} off={0} /><Cart x={260} t={t} moving={false} />
        {dive < 1 && <BoBunny x={lerp(BX, px, ease(dive))} y={FLOOR - Math.sin(dive * Math.PI) * 160} s={BS} t={t} blink={blink} {...face({ viseme: 'grin', armL: 0.8, armR: 0.8 })} />}
        {[[0, 0], [-90, 0], [90, 0], [-45, -90], [45, -90], [0, -180], [-135, 0], [135, 0], [-90, -90], [90, -90]].map(([dx, dy], i) => {
          const sx = Math.sign(dx || (i % 2 ? 1 : -1));
          const fx = fall * (300 + i * 40) * sx, fy = fall * -dy * 0.9;
          return <Roll key={i} x={px + dx + fx} y={FLOOR - 46 + dy + fy * (fall < 1 ? 1 : 1)} rot={fall * 360 * sx} />;
        })}
        {dive >= 1 && <g transform={`translate(0 ${(1 - ease(fall)) * 200})`}><BoBunny x={px} y={FLOOR + 40} s={BS} t={t} blink={blink} {...face({ viseme: 'wow', look: [-0.5, -0.4] })} /></g>}
        {fall > 0.2 && fall < 1 && <text x={980} y={240} fontFamily="Fredoka" fontWeight={700} fontSize={100} fill={C.tomato} stroke={INK} strokeWidth={6.0} paintOrder="stroke">BOOM!</text>}
      </g>);
  }
  if (cena === 'bathtoys') {
    const toys = (moved: number[]) => (
      <g>
        {[0, 1, 2].map((i) => {
          const m = moved[i];
          const sx = 1180 + (i - 1) * 140, sy = FLOOR - 250;
          const ex = 300 + (i - 1) * 60, ey = FLOOR - 150;
          const x = lerp(sx, ex, m), y = lerp(sy, ey, m) - Math.sin(m * Math.PI) * 300;
          const bob = m === 0 ? Math.sin(t * 4 + i) * 8 : 0;
          return i === 0 ? <Duck key={i} x={x} y={y + bob} rot={m * 360} /> : i === 1 ? <Boat key={i} x={x} y={y + bob} rot={m * 360} /> : <Ball key={i} x={x} y={y + bob} rot={m * 360} />;
        })}
      </g>
    );
    if (side === 'A') {
      const x = lerp(BX, BX - 260, ease(cl(p / 0.8)));
      return (
        <g><Bg wall="#C9F0E2" wall2="#ECFBF5" floor="#A8DCC8" tiles /><Tub x={1180} /><Basket x={300} />{toys([0, 0, 0])}
          <BoBunny x={x} y={FLOOR} s={BS} t={t} blink={blink} flip walk={p > 0 && p < 0.8 ? t * 1.6 : 0} {...face({ viseme: 'smile', armR: p > 0.2 ? 0.9 + Math.sin(t * 12) * 0.1 : 0.1 })} />
          {p > 0.5 && <text x={1080} y={300} fontFamily="Fredoka" fontWeight={700} fontSize={70} fill={C.sun} stroke={INK} strokeWidth={4.8} paintOrder="stroke">SQUEAK!</text>}
        </g>);
    }
    const mv = [0, 1, 2].map((i) => ease(cl((p - i * 0.25) / 0.3)));
    return (
      <g><Bg wall="#C9F0E2" wall2="#ECFBF5" floor="#A8DCC8" tiles /><Tub x={1180} /><Basket x={300} />
        {bo({ viseme: 'grin', armR: 0.8 + Math.sin(t * 10) * 0.15 * (p < 1 && p > 0 ? 1 : 0), look: [-0.8, -0.3], flip: false })}
        {toys(mv)}
        <Sparkles x={300} y={FLOOR - 260} t={t} on={p >= 1} s={0.9} />
      </g>);
  }

  if (cena === 'chew') {
    const mouthY = HEAD.y + 45 * BS;
    if (side === 'A') {
      // fala de boca cheia: pedacinhos voam
      return (
        <g><Bg wall="#FFF0C8" wall2="#FFF8E4" floor="#E9B987" /><KTable x={1180} /><Plate x={1130} y={FLOOR - 340} />
          {bo({ viseme: p > 0 ? 'o' : 'smile', mouth: p > 0 && p < 1 ? Math.abs(Math.sin(t * 14)) : 0, armR: 0.35 + 0.25 * Math.abs(Math.sin(t * 6)) * (p > 0 && p < 1 ? 1 : 0), look: [0.6, 0] })}
          {Array.from({ length: 10 }).map((_, i) => {
            const k = cl(p * 1.6 - i * 0.08); if (k <= 0) return null;
            const x = BX + 70 + k * (260 + i * 40), y = mouthY - Math.sin(k * Math.PI) * (90 + i * 12) + k * 260;
            return i % 2 ? <Noodle key={i} x={x} y={Math.min(y, FLOOR - 8)} r={k * 300} /> : <circle key={i} cx={x} cy={Math.min(y, FLOOR - 8)} r={9} fill="#D9453B" />;
          })}
          {p > 0.3 && p < 1 && <text x={BX + 300} y={HEAD.y - 130} fontFamily="Fredoka" fontWeight={700} fontSize={64} fill="#fff" stroke={INK} strokeWidth={6} paintOrder="stroke">BLAH BLAH!</text>}
        </g>);
    }
    const chew = p > 0 && p < 1 ? Math.abs(Math.sin(t * 9)) : 0;
    return (
      <g><Bg wall="#FFF0C8" wall2="#FFF8E4" floor="#E9B987" /><KTable x={1180} /><Plate x={1130} y={FLOOR - 340} />
        {bo({ viseme: 'smile', armR: 0.2, look: [0.4, -0.2], happyEyes: p > 0.3 })}
        {p > 0 && [-1, 1].map((sd) => <ellipse key={sd} cx={BX + sd * 92 * BS} cy={HEAD.y + 30 * BS} rx={20 + 10 * chew} ry={16 + 8 * chew} fill="#FFE6EC" stroke={INK} strokeWidth={3} />)}
        {p > 0.2 && <text x={BX + 230} y={HEAD.y - 120} fontFamily="Fredoka" fontWeight={700} fontSize={70} fill={C.mint} stroke={INK} strokeWidth={6} paintOrder="stroke">MMM!</text>}
        <Sparkles x={BX} y={HEAD.y} t={t} on={p >= 1} s={1.1} />
      </g>);
  }
  if (cena === 'snack') {
    if (side === 'A') {
      const walk = cl(p / 0.55), x = lerp(BX - 160, BX + 120, ease(walk));
      return (
        <g><Bg wall="#DFF3E8" wall2="#F2FBF6" floor="#CFE3D8" /><Shelf x={0} off={-400} /><Register x={1250} beep={p > 0.65 ? 1 : 0} />
          <Cart x={x + 280} t={t} moving={walk > 0 && walk < 1} />
          {p > 0.6 && <g transform={`translate(${lerp(x + 280, 1250, ease((p - 0.6) / 0.25))} ${FLOOR - 330})`}><ChipBag open={0} /></g>}
          <BoBunny x={x} y={FLOOR} s={BS} t={t} blink={blink} walk={walk > 0 && walk < 1 ? t * 1.6 : 0} {...face({ armR: 0.45, look: [1, -0.2], viseme: 'smile' })} />
          {p > 0.8 && <g transform={`translate(1110 ${FLOOR - 470})`}><circle r={38} fill={C.sun} stroke={INK} strokeWidth={4} /><text y={14} textAnchor="middle" fontFamily="Fredoka" fontWeight={700} fontSize={40} fill={INK}>$</text></g>}
        </g>);
    }
    const rip = cl((p - 0.3) / 0.2);
    return (
      <g><Bg wall="#DFF3E8" wall2="#F2FBF6" floor="#CFE3D8" /><Shelf x={0} off={-400} /><Register x={1250} beep={0} />
        {bo({ armR: 0.5, look: [0.6, -0.3], viseme: rip > 0 ? 'wow' : 'grin', holdR: <ChipBag open={rip} /> })}
        {rip > 0 && Array.from({ length: 14 }).map((_, i) => {
          const k = cl((p - 0.35 - i * 0.02) / 0.35); if (k <= 0) return null;
          const x0 = BX + 175, y0 = FLOOR - 330;
          const x = x0 + (i - 7) * 26 * k * 2, y = lerp(y0, FLOOR - 10 - (i % 3) * 8, k) - Math.sin(k * Math.PI) * 120;
          return <ellipse key={i} cx={x} cy={y} rx={14} ry={9} fill={C.sun} stroke={INK} strokeWidth={2.5} transform={`rotate(${i * 40 + k * 200} ${x} ${y})`} />;
        })}
        {p > 0.7 && <text x={980} y={300} fontFamily="Fredoka" fontWeight={700} fontSize={84} fill={C.tomato} stroke={INK} strokeWidth={6} paintOrder="stroke">OOPS!</text>}
      </g>);
  }
  if (cena === 'brush2') {
    if (side === 'A') {
      const run = cl((p - 0.35) / 0.5), x = lerp(BX, BX + 700, ease(run));
      return (
        <g><Bg wall="#BDE6FF" wall2="#E6F6FF" floor="#9FD3F0" tiles /><Sink x={1180} />
          <BoBunny x={x} y={FLOOR} s={BS} t={t} blink={blink} walk={run > 0 && run < 1 ? t * 2 : 0} {...face({ armR: run > 0 ? 0.1 : 0.3 + 0.3 * Math.abs(Math.sin(t * 20)), viseme: 'grin', look: [1, 0], holdR: run > 0 ? null : <g transform="rotate(-12)"><Brush paste={1} /></g> })} />
          {p > 0.1 && p < 0.45 && <text x={BX - 330} y={300} fontFamily="Fredoka" fontWeight={700} fontSize={84} fill={C.tomato} stroke={INK} strokeWidth={6} paintOrder="stroke">2 SEC!</text>}
          {run > 0.3 && [0, 1, 2].map((i) => <g key={i} transform={`translate(${BX - 60 + i * 120} ${FLOOR - 260 - Math.abs(Math.sin(t * 6 + i)) * 60})`}><circle r={30} fill="#9BE36B" stroke={INK} strokeWidth={3.5} /><circle cx={-9} cy={-6} r={6} fill={INK} /><circle cx={9} cy={-6} r={6} fill={INK} /><path d="M-10 10 q 10 8 20 0" stroke={INK} strokeWidth={3} fill="none" /></g>)}
        </g>);
    }
    const k = cl(p / 0.9);
    return (
      <g><Bg wall="#BDE6FF" wall2="#E6F6FF" floor="#9FD3F0" tiles /><Sink x={1180} /><Hourglass x={BX - 330} y={FLOOR - 160} k={k} t={t} />
        {bo({ armR: 0.3 + 0.12 * Math.sin(t * 16) * (p > 0 && p < 1 ? 1 : 0), viseme: p >= 1 ? 'grin' : 'smile', look: [-0.6, 0], holdR: <g transform="rotate(-12)"><Brush paste={1} /></g> })}
        {p > 0 && p < 1 && Array.from({ length: 5 }).map((_, i) => <circle key={i} cx={BX + 200 + Math.sin(t * 3 + i) * 30} cy={HEAD.y - 40 - ((t * 90 + i * 40) % 200)} r={10 + (i % 3) * 4} fill="#F4FCFF" stroke="#9CC9E4" strokeWidth={3} />)}
        {p >= 1 && <text x={BX - 420} y={300} fontFamily="Fredoka" fontWeight={700} fontSize={84} fill={C.mint} stroke={INK} strokeWidth={6} paintOrder="stroke">2:00</text>}
        <Sparkles x={BX} y={HEAD.y + 20} t={t} on={p >= 1} />
      </g>);
  }
  if (cena === 'cookies') {
    if (side === 'A') {
      const lie = cl((p - 0.4) / 0.3);
      const bx = lerp(BX, 900, ease(lie)), by = lerp(FLOOR, FLOOR - 120, ease(lie));
      const dark = cl((p - 0.75) / 0.15);
      return (
        <g><Bg wall="#3B4A8C" wall2="#26306A" floor="#6C5BA8" night /><Moon x={260} y={260} mood={p > 0.8 ? 'sleep' : 'calm'} t={t} /><Bed x={1100} />
          <BoBunny x={bx} y={by} s={BS * lerp(1, 0.9, lie)} t={t} blink={p > 0.85 ? 0.08 : blink} suit="#8A63FF" walk={lie > 0 && lie < 1 ? t * 1.6 : 0}
            {...face({ viseme: 'smile', armR: 0.55, holdR: <TeddyS s={0.8} />, look: [0.6, -0.2] })} />
          {lie > 0 && <g opacity={ease(lie)}><rect x={780} y={FLOOR - 268} width={540} height={190} rx={50} fill="#7E63E8" stroke={INK} strokeWidth={4.8} /></g>}
          <rect x={-600} y={-900} width={2800} height={2000} fill="#0C1030" opacity={dark * 0.35} />
          {p > 0.85 && <text x={1050} y={FLOOR - 520 - ((t * 50) % 50)} fontFamily="Fredoka" fontWeight={700} fontSize={70} fill="#fff" stroke={INK} strokeWidth={4} paintOrder="stroke">z z</text>}
        </g>);
    }
    const eat = p > 0.15 && p < 1;
    return (
      <g><Bg wall="#3B4A8C" wall2="#26306A" floor="#6C5BA8" night /><Moon x={260} y={260} mood={p > 0.3 ? 'mad' : 'calm'} t={t} /><Bed x={1100} />
        <BoBunny x={900} y={FLOOR - 120} s={BS * 0.9} t={t} blink={blink} suit="#8A63FF" {...face({ viseme: eat ? 'o' : 'grin', mouth: eat ? Math.abs(Math.sin(t * 10)) * 0.6 : 0, armR: 0.5 + 0.2 * Math.abs(Math.sin(t * 8)) * (eat ? 1 : 0), holdR: <Cookie s={1.1} />, look: [0.3, 0.2] })} />
        <rect x={780} y={FLOOR - 268} width={540} height={190} rx={50} fill="#7E63E8" stroke={INK} strokeWidth={4.8} />
        {Array.from({ length: 16 }).map((_, i) => { const k = cl(p * 1.5 - i * 0.05); return k > 0 && <circle key={i} cx={820 + ((i * 97) % 460)} cy={FLOOR - 250 + ((i * 53) % 150) - (1 - k) * 160} r={8} fill="#D9A066" stroke={INK} strokeWidth={2} />; })}
        {p > 0.5 && <text x={420} y={560} fontFamily="Fredoka" fontWeight={700} fontSize={76} fill={C.sun} stroke={INK} strokeWidth={6} paintOrder="stroke">CRUMBS!</text>}
      </g>);
  }
  if (cena === 'settable') {
    const spots = [960, 1180, 1400];
    if (side === 'A') {
      const bang = p > 0 && p < 1 ? Math.abs(Math.sin(t * 12)) : 0;
      return (
        <g><Bg wall="#FFF0C8" wall2="#FFF8E4" floor="#E9B987" /><KTable x={1180} />
          {bo({ viseme: p > 0 ? 'o' : 'smile', mouth: p > 0 && p < 1 ? 0.8 : 0, armR: 0.35 + 0.35 * bang, look: [0.5, -0.4], holdR: <rect x={-6} y={-80} width={12} height={90} rx={6} fill="#C8D2DE" stroke={INK} strokeWidth={3} /> })}
          {p > 0.1 && p < 1 && <text x={820 + Math.sin(t * 40) * 6} y={250} fontFamily="Fredoka" fontWeight={700} fontSize={110} fill={C.tomato} stroke={INK} strokeWidth={8} paintOrder="stroke">FOOD!</text>}
        </g>);
    }
    return (
      <g><Bg wall="#FFF0C8" wall2="#FFF8E4" floor="#E9B987" /><KTable x={1180} />
        {bo({ viseme: 'grin', armR: 0.55 + 0.2 * Math.sin(t * 8) * (p > 0 && p < 1 ? 1 : 0), look: [0.8, -0.1] })}
        {spots.map((sx, i) => {
          const k = ease(cl((p - i * 0.25) / 0.3));
          const x = lerp(BX + 150, sx, k), y = lerp(FLOOR - 380, FLOOR - 350, k) - Math.sin(k * Math.PI) * 200;
          return k > 0 && <g key={i} transform={`translate(${x} ${y})`}><ellipse rx={70} ry={18} fill="#fff" stroke={INK} strokeWidth={4} /><rect x={50} y={-70} width={30} height={60} rx={8} fill="#9EDCFF" stroke={INK} strokeWidth={3} /></g>;
        })}
        <Sparkles x={1180} y={FLOOR - 420} t={t} on={p >= 1} s={0.9} />
      </g>);
  }
  if (cena === 'line') {
    const kiwi = (x: number, mad: boolean) => <CoachKiwi x={x} y={FLOOR} s={0.75} t={t} flip={false} viseme={mad ? 'frown' : 'smile'} brow={mad ? 0.8 : 0} blink={blink} wing={0.2} point={0} bounce={0} mouth={0} />;
    if (side === 'A') {
      const kx = lerp(1000, 1600, ease(cl((p - 0.45) / 0.4))), bx = lerp(BX, 900, ease(cl((p - 0.6) / 0.35)));
      return (
        <g><Bg wall="#DFF3E8" wall2="#F2FBF6" floor="#CFE3D8" /><Shelf x={0} off={-400} /><Register x={1350} beep={p > 0.9 ? 1 : 0} />
          {kiwi(kx, false)}
          <BoBunny x={bx} y={FLOOR} s={BS} t={t} blink={blink} walk={bx > BX + 2 && bx < 898 ? t * 1.6 : 0} {...face({ viseme: 'smile', armR: 0.15, look: [1, 0] })} />
          {p > 0.9 && <text x={BX - 380} y={300} fontFamily="Fredoka" fontWeight={700} fontSize={76} fill={C.mint} stroke={INK} strokeWidth={6} paintOrder="stroke">MY TURN!</text>}
        </g>);
    }
    const bx = lerp(BX - 200, 1130, ease(cl(p / 0.45)));
    return (
      <g><Bg wall="#DFF3E8" wall2="#F2FBF6" floor="#CFE3D8" /><Shelf x={0} off={-400} /><Register x={1350} beep={0} />
        {kiwi(900, p > 0.45)}
        <BoBunny x={bx} y={FLOOR} s={BS} t={t} blink={blink} walk={p > 0 && p < 0.45 ? t * 2 : 0} {...face({ viseme: 'grin', armR: 0.3, look: [1, 0] })} />
        {p > 0.5 && <text x={560} y={330} fontFamily="Fredoka" fontWeight={700} fontSize={90} fill={C.tomato} stroke={INK} strokeWidth={6} paintOrder="stroke">HEY!</text>}
      </g>);
  }

  const kiwiAt = (x: number, mood: 'smile' | 'frown' | 'grin', o: any = {}) => <CoachKiwi x={x} y={FLOOR} s={0.75} t={t} flip={false} viseme={mood === 'grin' ? 'smile' : mood} brow={mood === 'frown' ? 0.8 : 0} happyEyes={mood === 'grin'} blink={blink} wing={0.3} point={0} bounce={0} mouth={0} {...o} />;
  if (cena === 'share') {
    if (side === 'A') {
      const k = ease(cl((p - 0.15) / 0.5));
      return (
        <g><Bg wall="#E3F1FF" wall2="#F4F9FF" floor="#C9DDF0" />{kiwiAt(1200, p > 0.65 ? 'grin' : 'smile')}
          {bo({ armR: p > 0.1 && p < 0.3 ? 0.4 : 0.15, viseme: 'grin', look: [1, 0] })}
          <Ball x={lerp(BX + 150, 1080, k)} y={FLOOR - 32} s={1.6} rot={k * 720} />
          {p > 0.7 && [0, 1, 2].map((i) => <path key={i} transform={`translate(${1100 + i * 60} ${FLOOR - 560 - ((t * 100 + i * 40) % 120)}) scale(1.4)`} d="M0 8 C -20 -8 -12 -24 0 -14 C 12 -24 20 -8 0 8 Z" fill={C.pink} stroke={INK} strokeWidth={2.4} />)}
        </g>);
    }
    const k = ease(cl((p - 0.2) / 0.35));
    return (
      <g><Bg wall="#E3F1FF" wall2="#F4F9FF" floor="#C9DDF0" />{kiwiAt(1200, p > 0.5 ? 'frown' : 'grin')}
        <BoBunny x={lerp(BX, 900, ease(cl(p / 0.2)) - ease(cl((p - 0.5) / 0.3)))} y={FLOOR} s={BS} t={t} blink={blink} walk={p > 0 && p < 0.8 ? t * 1.8 : 0} {...face({ viseme: 'grin', armR: 0.4, look: [1, 0] })} />
        <Ball x={lerp(1080, lerp(900, BX, ease(cl((p - 0.5) / 0.3))) + 150, k)} y={FLOOR - 32} s={1.6} rot={k * 360} />
        {p > 0.55 && <text x={1060} y={300} fontFamily="Fredoka" fontWeight={700} fontSize={80} fill={C.tomato} stroke={INK} strokeWidth={6} paintOrder="stroke">MINE!</text>}
      </g>);
  }
  if (cena === 'trash') {
    if (side === 'A') {
      const k = ease(cl((p - 0.2) / 0.4));
      return (
        <g><Grass /><Bin x={1250} />
          {bo({ armR: p > 0.15 && p < 0.35 ? 0.3 : 0.15, viseme: p > 0.5 ? 'o' : 'smile', look: [0, 0.6] })}
          {p > 0.15 && <g transform={`translate(${BX + 120 + k * 60} ${lerp(FLOOR - 230, FLOOR - 10, k)}) rotate(${k * 200})`}><Wrapper /></g>}
          {p > 0.6 && <g transform={`translate(1000 ${FLOOR - 420})`}><circle r={44} fill="#8FD3FF" stroke={INK} strokeWidth={4} /><circle cx={-12} cy={-6} r={6} fill={INK} /><circle cx={12} cy={-6} r={6} fill={INK} /><path d="M-12 16 q 12 -10 24 0" stroke={INK} strokeWidth={4} fill="none" /><path d="M34 -4 l 26 6 l -26 8 Z" fill={C.sun} stroke={INK} strokeWidth={3} /></g>}
        </g>);
    }
    const walk = cl(p / 0.4), x = lerp(BX, 1060, ease(walk)), k = ease(cl((p - 0.45) / 0.3));
    return (
      <g><Grass /><Bin x={1250} />
        <BoBunny x={x} y={FLOOR} s={BS} t={t} blink={blink} walk={walk > 0 && walk < 1 ? t * 1.6 : 0} {...face({ viseme: 'grin', armR: p > 0.4 ? 0.7 : 0.35, look: [1, -0.3], holdR: p < 0.45 ? <Wrapper /> : null })} />
        {p >= 0.45 && <g transform={`translate(${lerp(1200, 1250, k)} ${lerp(FLOOR - 300, FLOOR - 230, k) - Math.sin(k * Math.PI) * 120}) rotate(${k * 300})`} opacity={1 - cl((p - 0.75) / 0.1)}><Wrapper /></g>}
        <Sparkles x={1250} y={FLOOR - 300} t={t} on={p >= 0.8} s={0.8} />
      </g>);
  }
  if (cena === 'shoes') {
    if (side === 'A') {
      const ks = [0, 1].map((i) => ease(cl((p - 0.2 - i * 0.2) / 0.3)));
      return (
        <g><Bg wall="#FFE9D6" wall2="#FFF6EE" floor="#E9C29A" /><ShoeRack x={1180} />
          {bo({ viseme: 'grin', armR: 0.2, look: [0.8, 0.3] })}
          {ks.map((k, i) => <g key={i} transform={`translate(${lerp(BX + (i ? 40 : -40), 1180, k)} ${lerp(FLOOR - 10, FLOOR - 76 - i * 90, k) - Math.sin(k * Math.PI) * 160})`}><Shoe /></g>)}
          <Sparkles x={1180} y={FLOOR - 220} t={t} on={p >= 0.75} s={0.8} />
        </g>);
    }
    const ks = [0, 1].map((i) => ease(cl((p - 0.15 - i * 0.2) / 0.3)));
    return (
      <g><Bg wall="#FFE9D6" wall2="#FFF6EE" floor="#E9C29A" /><ShoeRack x={1180} />
        {bo({ viseme: 'grin', armR: 0.5, armL: 0.5, bounce: p > 0 && p < 0.6 ? 1 : 0, look: [0, -0.4] })}
        {ks.map((k, i) => <g key={i} transform={`translate(${lerp(BX + (i ? 40 : -40), i ? 1350 : 120, k)} ${lerp(FLOOR - 10, i ? 260 : FLOOR - 14, k) - Math.sin(k * Math.PI) * 380}) rotate(${k * (i ? 400 : -300)})`}><Shoe /></g>)}
        {p > 0.5 && <text x={760} y={260} fontFamily="Fredoka" fontWeight={700} fontSize={84} fill={C.tomato} stroke={INK} strokeWidth={6} paintOrder="stroke">BOINK!</text>}
      </g>);
  }
  if (cena === 'tap') {
    const tapX = 1180, spout = { x: tapX + 80, y: FLOOR - 430 };
    if (side === 'A') {
      const over = cl((p - 0.3) / 0.6);
      return (
        <g><Bg wall="#BDE6FF" wall2="#E6F6FF" floor="#9FD3F0" tiles /><Sink x={tapX} />
          <rect x={spout.x - 8} y={spout.y} width={16} height={60} fill="#7CC8F5" opacity={0.9} />
          {over > 0 && <path d={`M${tapX - 190} ${FLOOR - 370} q 20 ${60 * over} 0 ${120 * over} M${tapX + 190} ${FLOOR - 370} q -20 ${60 * over} 0 ${120 * over}`} stroke="#7CC8F5" strokeWidth={14} fill="none" strokeLinecap="round" />}
          <ellipse cx={tapX} cy={FLOOR + 6} rx={120 + 420 * over} ry={18 + 16 * over} fill="#8FD3FF" opacity={0.85} />
          <BoBunny x={lerp(BX, BX - 300, ease(cl(p / 0.5)))} y={FLOOR} s={BS} t={t} blink={blink} flip walk={p > 0 && p < 0.5 ? t * 1.6 : 0} {...face({ viseme: 'smile', armR: 0.15 })} />
          {p > 0.6 && <text x={900} y={300} fontFamily="Fredoka" fontWeight={700} fontSize={84} fill="#3E9BFF" stroke={INK} strokeWidth={6} paintOrder="stroke">SPLASH!</text>}
        </g>);
    }
    const off = p > 0.35;
    return (
      <g><Bg wall="#BDE6FF" wall2="#E6F6FF" floor="#9FD3F0" tiles /><Sink x={tapX} />
        {!off && <rect x={spout.x - 8} y={spout.y} width={16} height={60} fill="#7CC8F5" opacity={0.9} />}
        {off && p < 0.6 && <circle cx={spout.x} cy={spout.y + 20 + (p - 0.35) * 300} r={8} fill="#7CC8F5" />}
        <BoBunny x={lerp(BX, 960, ease(cl(p / 0.3)))} y={FLOOR} s={BS} t={t} blink={blink} walk={p > 0 && p < 0.3 ? t * 1.6 : 0} {...face({ viseme: 'grin', armR: p > 0.25 && p < 0.45 ? 0.75 : 0.2, look: [1, -0.4] })} />
        <Sparkles x={tapX} y={FLOOR - 460} t={t} on={p >= 0.6} s={0.8} />
      </g>);
  }
  if (cena === 'thanks') {
    const giveK = ease(cl((p - 0.05) / 0.25));
    if (side === 'A') {
      return (
        <g><Bg wall="#FFE1EC" wall2="#FFF3F7" floor="#F7B9CC" />{kiwiAt(1150, 'grin')}
          {bo({ viseme: p > 0.35 ? 'grin' : 'o', happyEyes: p > 0.5, armR: giveK > 0.9 ? 0.55 : 0.2, look: [1, -0.3], holdR: giveK >= 1 ? <GiftBox s={0.8} /> : null })}
          {giveK < 1 && <g transform={`translate(${lerp(1040, BX + 190, giveK)} ${FLOOR - 330})`}><GiftBox /></g>}
          {p > 0.4 && <text x={BX - 300} y={300} fontFamily="Fredoka" fontWeight={700} fontSize={80} fill={C.mint} stroke={INK} strokeWidth={6} paintOrder="stroke">THANK YOU!</text>}
          {p > 0.5 && [0, 1, 2].map((i) => <path key={i} transform={`translate(${1060 + i * 60} ${FLOOR - 560 - ((t * 100 + i * 40) % 120)}) scale(1.4)`} d="M0 8 C -20 -8 -12 -24 0 -14 C 12 -24 20 -8 0 8 Z" fill={C.pink} stroke={INK} strokeWidth={2.4} />)}
        </g>);
    }
    const run = ease(cl((p - 0.35) / 0.45));
    return (
      <g><Bg wall="#FFE1EC" wall2="#FFF3F7" floor="#F7B9CC" />{kiwiAt(1150, p > 0.4 ? 'frown' : 'grin')}
        <BoBunny x={lerp(BX, BX - 420, run)} y={FLOOR} s={BS} t={t} blink={blink} flip={run > 0} walk={run > 0 && run < 1 ? t * 2 : 0} {...face({ viseme: 'grin', armR: 0.55, holdR: giveK >= 1 ? <GiftBox s={0.8} /> : null })} />
        {giveK < 1 && <g transform={`translate(${lerp(1040, BX + 190, giveK)} ${FLOOR - 330})`}><GiftBox /></g>}
        {p > 0.45 && <text x={900} y={300} fontFamily="Fredoka" fontWeight={700} fontSize={80} fill={C.tomato} stroke={INK} strokeWidth={6} paintOrder="stroke">HEY!</text>}
      </g>);
  }
  if (cena === 'lights') {
    if (side === 'A') {
      const walk = ease(cl(p / 0.6));
      return (
        <g><Bg wall="#FFF3C9" wall2="#FFFBEA" floor="#E9C29A" /><Bulb x={500} y={170} on sad={p > 0.6} /><Bulb x={1000} y={170} on sad={p > 0.6} /><Switch x={1350} on />
          <BoBunny x={lerp(BX, 1700, walk)} y={FLOOR} s={BS} t={t} blink={blink} walk={walk > 0 && walk < 1 ? t * 1.6 : 0} {...face({ viseme: 'smile', armR: 0.15, look: [1, 0] })} />
          {p > 0.65 && <text x={560} y={430} fontFamily="Fredoka" fontWeight={700} fontSize={72} fill={C.tomato} stroke={INK} strokeWidth={6} paintOrder="stroke">STILL ON!</text>}
        </g>);
    }
    const off = p > 0.45, walk = ease(cl(p / 0.4));
    return (
      <g><Bg wall={off ? '#B9B4D6' : '#FFF3C9'} wall2={off ? '#CFCBE6' : '#FFFBEA'} floor={off ? '#B79C82' : '#E9C29A'} /><Bulb x={500} y={170} on={!off} /><Bulb x={1000} y={170} on={!off} /><Switch x={1350} on={!off} />
        <BoBunny x={lerp(BX, 1240, walk)} y={FLOOR} s={BS} t={t} blink={blink} walk={walk > 0 && walk < 1 ? t * 1.6 : 0} {...face({ viseme: 'grin', armR: p > 0.38 && p < 0.55 ? 0.8 : 0.2, look: [1, -0.4] })} />
        {off && <text x={420} y={430} fontFamily="Fredoka" fontWeight={700} fontSize={80} fill={C.mint} stroke={INK} strokeWidth={6} paintOrder="stroke">CLICK!</text>}
      </g>);
  }
  /* ===== lote 4 (01/12/2026): escola, parquinho, chuva, plantas, tela, desculpa, manhã ===== */
  const T = (x: number, y: number, txt: string, fill: string, size = 80) => <text x={x} y={y} fontFamily="Fredoka" fontWeight={700} fontSize={size} fill={fill} stroke={INK} strokeWidth={6} paintOrder="stroke">{txt}</text>;
  const hearts = (x: number, y: number) => [0, 1, 2].map((i) => <path key={i} transform={`translate(${x + i * 60} ${y - ((t * 100 + i * 40) % 120)}) scale(1.4)`} d="M0 8 C -20 -8 -12 -24 0 -14 C 12 -24 20 -8 0 8 Z" fill={C.pink} stroke={INK} strokeWidth={2.4} />);
  const walkTo = (x0: number, x1: number, k: number) => ({ x: lerp(x0, x1, ease(k)), walk: k > 0 && k < 1 ? t * 1.7 : 0 });

  /* ---------- #7 escola ---------- */
  if (cena === 'backpack') {
    const room = <g><Bg wall={side === 'A' ? '#3B4A8C' : '#FFF0C8'} wall2={side === 'A' ? '#26306A' : '#FFF8E4'} floor={side === 'A' ? '#6C5BA8' : '#E9B987'} night={side === 'A'} /></g>;
    if (side === 'A') {
      const items = [0, 1, 2].map((i) => ease(cl((p - 0.1 - i * 0.2) / 0.25)));
      return (
        <g>{room}<Moon x={260} y={230} mood="calm" t={t} /><Backpack x={1150} open={p < 0.8 ? 1 : 0} />
          {bo({ viseme: 'grin', armR: 0.35 + 0.3 * Math.sin(t * 7) * (p > 0 && p < 0.75 ? 1 : 0), look: [1, 0.2], suit: '#8A63FF' })}
          {items.map((k, i) => k > 0 && k < 1 && <g key={i} transform={`translate(${lerp(BX + 150, 1150, k)} ${lerp(FLOOR - 330, FLOOR - 200, k) - Math.sin(k * Math.PI) * 180}) rotate(${k * 200})`}>{i === 1 ? <Pencil /> : <Book />}</g>)}
          {p > 0.8 && T(840, 300, 'READY!', C.mint)}
          <Sparkles x={1150} y={FLOOR - 260} t={t} on={p >= 0.8} s={0.8} />
        </g>);
    }
    const spin = p > 0.1 && p < 0.95;
    return (
      <g>{room}<Clock x={1300} y={230} ring={spin} t={t} /><Backpack x={1150} open={1} />
        {bo({ viseme: 'o', armL: spin ? 0.6 + 0.3 * Math.sin(t * 11) : 0.2, armR: spin ? 0.6 + 0.3 * Math.cos(t * 11) : 0.2, bounce: spin ? 1 : 0, look: [Math.sin(t * 6), -0.3] })}
        {spin && [0, 1, 2, 3].map((i) => <g key={i} transform={`translate(${BX + Math.cos(t * 3 + i * 1.6) * 330} ${FLOOR - 300 + Math.sin(t * 3 + i * 1.6) * 160}) rotate(${t * 200 + i * 90})`}>{i % 2 ? <Pencil /> : <Book />}</g>)}
        {p > 0.3 && T(860, 330, 'WHERE?!', C.tomato, 86)}
      </g>);
  }
  if (cena === 'raisehand') {
    const board = <g><Bg wall="#E3F6EC" wall2="#F4FBF7" floor="#CDE3D4" /><rect x={800} y={110} width={460} height={280} rx={20} fill="#3E7D62" stroke={INK} strokeWidth={4.5} /><text x={1030} y={280} textAnchor="middle" fontFamily="Fredoka" fontWeight={700} fontSize={110} fill="#fff" opacity={0.9}>2 + 2 = ?</text>{kiwiAt(1380, 'smile', { s: 0.7 })}</g>;
    if (side === 'B') {
      const up = ease(cl((p - 0.1) / 0.3));
      return (
        <g>{board}
          {bo({ viseme: p > 0.6 ? 'grin' : 'smile', armR: 0.2 + 0.8 * up, look: [1, -0.4], mouth: p > 0.6 && p < 0.9 ? 0.6 : 0 })}
          {p > 0.55 && T(160, 300, 'FOUR!', C.mint)}
          {p > 0.6 && <g transform="translate(1240 120)"><circle r={50} fill={C.sun} stroke={INK} strokeWidth={4} /><path d="M-20 0 l 14 16 l 28 -30" stroke={INK} strokeWidth={8} fill="none" strokeLinecap="round" /></g>}
        </g>);
    }
    const jump = p > 0.05 && p < 0.95;
    return (
      <g>{board}
        <BoBunny x={BX} y={FLOOR - (jump ? Math.abs(Math.sin(t * 9)) * 70 : 0)} s={BS} t={t} blink={blink} bounce={jump ? 1 : 0} {...face({ viseme: 'grin', mouth: jump ? 0.9 : 0, armL: jump ? 0.9 : 0.2, armR: jump ? 0.9 : 0.2, look: [1, -0.5] })} />
        {jump && T(140, 280 + Math.sin(t * 30) * 6, 'ME! ME!', C.tomato, 90)}
        {p > 0.6 && T(860, 560, 'SHH!', C.grape, 70)}
      </g>);
  }
  if (cena === 'crayons') {
    const desk = <g><Bg wall="#FFE9D6" wall2="#FFF6EE" floor="#E9C29A" /><KTable x={1180} /><CrayonBox x={1180} y={FLOOR - 360} /></g>;
    const cols = [C.tomato, C.sun, C.mint, C.grape];
    if (side === 'A') {
      return (
        <g>{desk}
          {bo({ viseme: 'grin', armR: 0.45 + 0.25 * Math.sin(t * 8) * (p > 0 && p < 0.8 ? 1 : 0), look: [1, 0] })}
          {cols.map((c, i) => { const k = ease(cl((p - 0.05 - i * 0.17) / 0.22)); return <g key={i} transform={`translate(${lerp(980 + i * 70, 1150 + i * 22, k)} ${lerp(FLOOR - 345, FLOOR - 400, k)}) rotate(${lerp(80, 0, k)})`}><Crayon c={c} /></g>; })}
          <Sparkles x={1180} y={FLOOR - 450} t={t} on={p >= 0.8} s={0.8} />
          {p > 0.8 && T(160, 300, 'ALL BACK!', C.mint, 76)}
        </g>);
    }
    const k = ease(cl((p - 0.1) / 0.5));
    return (
      <g>{desk}
        {bo({ viseme: 'grin', armR: 0.2, look: [-0.5, 0] })}
        {cols.map((c, i) => <g key={i} transform={`translate(${lerp(980 + i * 70, 760 + i * 190, k)} ${lerp(FLOOR - 345, FLOOR - 10, k) - Math.sin(k * Math.PI) * 120}) rotate(${80 + k * 300})`}><Crayon c={c} /></g>)}
        {p > 0.55 && T(820, 300, 'OOPS!', C.tomato, 86)}
      </g>);
  }

  /* ---------- #8 parquinho ---------- */
  if (cena === 'slide') {
    const park = <g><Grass /><Slide x={1170} /></g>;
    if (side === 'B') {
      const go = ease(cl((p - 0.45) / 0.35));
      return (
        <g>{park}{kiwiAt(lerp(1020, 1460, go), go > 0.9 ? 'grin' : 'smile')}
          {bo({ viseme: 'smile', armR: 0.15, look: [1, -0.2] })}
          {p > 0.1 && p < 0.45 && T(150, 300, 'WAIT...', C.grape, 76)}
          {p > 0.75 && T(160, 300, 'MY TURN!', C.mint, 76)}
        </g>);
    }
    const run = walkTo(BX - 120, 1010, cl(p / 0.4));
    return (
      <g>{park}{kiwiAt(860, p > 0.4 ? 'frown' : 'smile')}
        <BoBunny x={run.x} y={FLOOR} s={BS} t={t} blink={blink} walk={run.walk} {...face({ viseme: 'grin', armR: 0.4, look: [1, 0] })} />
        {p > 0.45 && T(420, 300, 'HEY!', C.tomato, 90)}
      </g>);
  }
  if (cena === 'swing') {
    if (side === 'A') {
      const sw = p < 0.45 ? Math.sin(t * 4) * 0.5 : 0, give = ease(cl((p - 0.5) / 0.3));
      return (
        <g><Grass /><SwingSet x={900} ang={sw} rider={give < 0.5 ? 'bo' : 'none'} t={t} />
          {give >= 0.5 ? <BoBunny x={lerp(900, 560, give)} y={FLOOR} s={BS} t={t} blink={blink} walk={give < 1 ? t * 1.6 : 0} {...face({ viseme: 'grin', armR: 0.5, look: [1, -0.2] })} /> : null}
          {give >= 0.5 && kiwiAt(900, 'grin')}
          {p > 0.1 && p < 0.45 && T(1080, 280, '...8, 9, 10!', C.grape, 64)}
          {p > 0.7 && T(1020, 280, 'YOUR TURN!', C.mint, 70)}
          {p > 0.75 && hearts(1100, FLOOR - 560)}
        </g>);
    }
    return (
      <g><Grass /><SwingSet x={900} ang={Math.sin(t * 4) * 0.6} rider="bo" t={t} />{kiwiAt(1330, p > 0.4 ? 'frown' : 'smile')}
        {p > 0.35 && T(190, 300, 'MINE!', C.tomato, 86)}
        {p > 0.65 && T(1180, 200, 'SIGH...', C.grape, 56)}
      </g>);
  }
  if (cena === 'gohome') {
    const call = <g><Grass /><Slide x={1250} />{kiwiAt(240, 'smile', { wing: 0.8 })}{p > 0.05 && p < 0.4 && T(170, 260, 'TIME TO GO!', C.grape, 62)}</g>;
    if (side === 'B') {
      const w = walkTo(1000, 640, cl((p - 0.3) / 0.45));
      return (
        <g>{call}
          <BoBunny x={w.x} y={FLOOR} s={BS} t={t} blink={blink} flip walk={w.walk} {...face({ viseme: 'grin', armL: 0.5, look: [-1, 0] })} />
          {p > 0.8 && T(760, 300, 'COMING!', C.mint, 80)}
          {p > 0.8 && hearts(300, FLOOR - 520)}
        </g>);
    }
    const run = walkTo(1000, 1450, cl((p - 0.3) / 0.45));
    return (
      <g>{call}
        <BoBunny x={run.x} y={FLOOR} s={BS} t={t} blink={blink} walk={run.walk} {...face({ viseme: 'grin', armR: 0.6, look: [1, 0] })} />
        {p > 0.45 && T(780, 300, 'NO WAY!', C.tomato, 86)}
      </g>);
  }

  /* ---------- #9 chuva ---------- */
  if (cena === 'raincoat') {
    if (side === 'A') {
      const dress = ease(cl((p - 0.1) / 0.35)), out = walkTo(BX, 1000, cl((p - 0.5) / 0.35));
      return (
        <g><Grass /><Rain t={t} /><Puddle x={1050} />
          <BoBunny x={out.x} y={FLOOR} s={BS} t={t} blink={blink} walk={out.walk} suit={dress > 0.5 ? '#FFC83A' : undefined} {...face({ viseme: 'grin', armR: 0.3, look: [1, -0.4] })} />
          {dress > 0.5 && <g transform={`translate(${out.x} ${FLOOR}) scale(${BS})`}><path d="M-92 -486 Q 0 -560 92 -486 L 104 -420 Q 0 -470 -104 -420 Z" fill="#FFC83A" stroke="#6E4A66" strokeWidth={4.5} /></g>}
          {p > 0.85 && T(160, 300, 'SPLASH!', '#3E9BFF', 84)}
          <Sparkles x={out.x} y={FLOOR - 520} t={t} on={p >= 0.85} s={0.7} />
        </g>);
    }
    const out = walkTo(BX, 1000, cl((p - 0.1) / 0.35)), wet = p > 0.5;
    return (
      <g><Grass /><Rain t={t} /><Puddle x={1050} />
        <BoBunny x={out.x} y={FLOOR} s={BS} t={t} blink={blink} walk={out.walk} suit={wet ? '#7C9CC8' : undefined} {...face({ viseme: wet ? 'frown' : 'grin', brow: wet ? 0.6 : 0, armR: 0.2 })} />
        {wet && [0, 1, 2, 3, 4].map((i) => <path key={i} transform={`translate(${out.x - 130 + i * 65} ${FLOOR - 560 + ((t * 300 + i * 70) % 400)})`} d="M0 -14 Q 10 4 0 14 Q -10 4 0 -14 Z" fill="#7CC8F5" stroke={INK} strokeWidth={2} />)}
        {wet && T(140, 300, 'SO WET!', C.grape, 84)}
        {p > 0.7 && T(1180, 330, 'ACHOO!', C.tomato, 66)}
      </g>);
  }
  if (cena === 'umbrella') {
    const hall = <g><Bg wall="#E3F1FF" wall2="#F4F9FF" floor="#C9DDF0" /><Stand x={1300} /><Rug x={900} /></g>;
    if (side === 'B') {
      const close = ease(cl((p - 0.1) / 0.3)), put = ease(cl((p - 0.45) / 0.3));
      return (
        <g>{hall}
          {bo({ viseme: 'grin', armR: put > 0.5 ? 0.2 : 0.6, look: [1, -0.2], holdR: put < 0.5 ? <Umbrella open={1 - close} /> : null })}
          {put >= 0.5 && <g transform={`translate(1300 ${FLOOR - 170})`}><Umbrella open={0} /></g>}
          <Sparkles x={1300} y={FLOOR - 300} t={t} on={p >= 0.8} s={0.7} />
          {p > 0.8 && T(160, 300, 'DRY!', C.mint, 90)}
        </g>);
    }
    const run = walkTo(BX, 1100, cl((p - 0.15) / 0.5));
    return (
      <g>{hall}
        {[0, 1, 2, 3, 4, 5].map((i) => p > 0.2 + i * 0.1 && <ellipse key={i} cx={BX + 80 + i * 110} cy={FLOOR + 10} rx={50} ry={10} fill="#8FD3FF" opacity={0.8} />)}
        <BoBunny x={run.x} y={FLOOR} s={BS} t={t} blink={blink} walk={run.walk} {...face({ viseme: 'grin', armR: 0.75, look: [1, -0.3], holdR: <Umbrella open={1} drip t={t} /> })} />
        {p > 0.6 && T(160, 300, 'DRIP DRIP!', '#3E9BFF', 76)}
      </g>);
  }
  if (cena === 'wetboots') {
    const door = <g><Bg wall="#FFF3C9" wall2="#FFFBEA" floor="#E9C29A" /><rect x={160} y={FLOOR - 470} width={230} height={470} rx={16} fill={C.woodDark} stroke={INK} strokeWidth={4.5} /><Mat x={420} /></g>;
    if (side === 'A') {
      const off = [0, 1].map((i) => ease(cl((p - 0.15 - i * 0.2) / 0.25)));
      return (
        <g>{door}
          {bo({ viseme: 'grin', armR: 0.3, look: [0, 0.6], suit: '#FFC83A' })}
          {off.map((k, i) => <g key={i} transform={`translate(${lerp(BX + (i ? 30 : -30), 380 + i * 90, k)} ${FLOOR - 26 - Math.sin(k * Math.PI) * 140})`}><Boot /></g>)}
          <Sparkles x={430} y={FLOOR - 150} t={t} on={p >= 0.75} s={0.7} />
          {p > 0.75 && T(840, 300, 'CLEAN!', C.mint, 86)}
        </g>);
    }
    const w = walkTo(BX, 1300, cl((p - 0.1) / 0.6));
    return (
      <g>{door}
        {[0, 1, 2, 3, 4, 5, 6].map((i) => { const x = BX + 40 + i * 110; return x < w.x - 20 && <ellipse key={i} cx={x} cy={FLOOR + 14 + (i % 2) * 14} rx={36} ry={14} fill="#8A6A4A" opacity={0.85} />; })}
        <BoBunny x={w.x} y={FLOOR} s={BS} t={t} blink={blink} walk={w.walk} suit="#FFC83A" hands="#C9A57C" {...face({ viseme: 'grin', armR: 0.3, look: [1, 0] })} />
        {p > 0.6 && T(160, 300, 'MUDDY!', '#8A6A4A', 86)}
      </g>);
  }

  /* ---------- #10 plantas ---------- */
  if (cena === 'water') {
    const sill = <g><Bg wall="#E8F7E3" wall2="#F5FCF2" floor="#CFE6C4" /><rect x={880} y={FLOOR - 300} width={560} height={40} rx={14} fill={C.wood} stroke={INK} strokeWidth={4} /></g>;
    if (side === 'B') {
      const pour = p > 0.2 && p < 0.65, perk = ease(cl((p - 0.3) / 0.4));
      return (
        <g>{sill}<Plant x={1160} y={FLOOR - 300} droop={1 - perk} t={t} />
          {bo({ viseme: 'grin', armR: pour ? 0.85 : 0.4, look: [1, -0.3], holdR: <Can tilt={pour ? 1 : 0} /> })}
          {pour && [0, 1, 2].map((i) => <circle key={i} cx={1010 + i * 22} cy={FLOOR - 560 + ((t * 400 + i * 40) % 140)} r={9} fill="#7CC8F5" />)}
          {p > 0.75 && T(160, 300, 'GULP!', C.mint, 90)}
          <Sparkles x={1160} y={FLOOR - 520} t={t} on={p >= 0.75} s={0.7} />
        </g>);
    }
    const w = walkTo(BX, 330, cl((p - 0.1) / 0.5));
    return (
      <g>{sill}<Plant x={1160} y={FLOOR - 300} droop={ease(cl((p - 0.4) / 0.4))} t={t} />
        <BoBunny x={w.x} y={FLOOR} s={BS} t={t} blink={blink} flip walk={w.walk} {...face({ viseme: 'smile', armR: 0.2 })} />
        {p > 0.75 && T(800, 580, 'SO THIRSTY...', C.grape, 62)}
      </g>);
  }
  if (cena === 'flower') {
    if (side === 'A') {
      const sniff = ease(cl((p - 0.1) / 0.3));
      return (
        <g><Grass /><Flower x={900} sad={false} t={t} />
          <BoBunny x={lerp(BX, 700, sniff)} y={FLOOR} s={BS} t={t} blink={p > 0.4 ? 0.08 : blink} {...face({ viseme: 'smile', happyEyes: p > 0.4, armR: 0.15, look: [1, 0] })} />
          {p > 0.45 && T(900, 300, 'SNIFF... AHH!', C.mint, 64)}
          {p > 0.5 && hearts(1000, FLOOR - 470)}
        </g>);
    }
    const pull = ease(cl((p - 0.2) / 0.3));
    return (
      <g><Grass />{pull < 1 ? <Flower x={900} sad={false} t={t} /> : <g><ellipse cx={900} cy={FLOOR + 4} rx={60} ry={14} fill="#8A6A4A" /></g>}
        <BoBunny x={700} y={FLOOR} s={BS} t={t} blink={blink} {...face({ viseme: 'grin', armR: pull >= 1 ? 0.8 : 0.3, look: [1, 0], holdR: pull >= 1 ? <g transform="scale(0.55) translate(0 160)"><Flower x={0} sad t={t} /></g> : null })} />
        {p > 0.55 && T(940, 300, 'OH NO!', C.tomato, 86)}
      </g>);
  }
  if (cena === 'dirtyhands') {
    const k = <g><Bg wall="#BDE6FF" wall2="#E6F6FF" floor="#9FD3F0" tiles /><Sink x={1180} /></g>;
    if (side === 'B') {
      const w = walkTo(BX, 960, cl(p / 0.3)), wash = p > 0.3 && p < 0.7;
      return (
        <g>{k}
          {wash && <rect x={1252} y={FLOOR - 430} width={16} height={60} fill="#7CC8F5" opacity={0.9} />}
          <BoBunny x={w.x} y={FLOOR} s={BS} t={t} blink={blink} walk={w.walk} hands={p > 0.6 ? undefined : '#9B7652'} {...face({ viseme: 'grin', armR: wash ? 0.6 + 0.15 * Math.sin(t * 16) : 0.25, look: [1, -0.3] })} />
          {wash && [0, 1, 2, 3].map((i) => <circle key={i} cx={1120 + i * 40} cy={FLOOR - 470 - ((t * 120 + i * 30) % 100)} r={14} fill="#fff" stroke="#9EDCFF" strokeWidth={3} />)}
          {p > 0.75 && T(160, 300, 'SQUEAKY!', C.mint, 80)}
        </g>);
    }
    return (
      <g>{k}
        <BoBunny x={BX} y={FLOOR} s={BS} t={t} blink={blink} hands="#9B7652" {...face({ viseme: p > 0.3 ? 'o' : 'grin', mouth: p > 0.3 && p < 0.7 ? 0.7 : 0, armR: lerp(0.2, 0.7, ease(cl((p - 0.1) / 0.2))), look: [0.5, -0.2], holdR: p < 0.6 ? <Cookie s={0.8} /> : null })} />
        {p > 0.4 && <g>{[0, 1, 2].map((i) => <circle key={i} cx={BX + 220 + Math.cos(t * 5 + i * 2) * 50} cy={FLOOR - 520 + Math.sin(t * 5 + i * 2) * 40} r={16} fill={C.sick} stroke={INK} strokeWidth={3} />)}</g>}
        {p > 0.55 && T(900, 300, 'YUCK!', C.sick, 90)}
      </g>);
  }

  /* ---------- #11 tela ---------- */
  if (cena === 'timer') {
    const couch = <g><Bg wall="#FFE1EC" wall2="#FFF3F7" floor="#F7B9CC" /><Clock x={1300} y={220} ring={p > 0.1 && p < 0.4} t={t} /></g>;
    if (side === 'A') {
      const off = p > 0.4;
      return (
        <g>{couch}
          {bo({ viseme: off ? 'grin' : 'o', armR: off ? 0.2 : 0.55, look: [1, -0.3], holdR: <Tablet on={!off} t={t} /> })}
          {p > 0.1 && p < 0.4 && T(760, 210, 'RING RING!', C.tomato, 64)}
          {off && T(800, 560, 'ALL DONE!', C.mint, 80)}
          {p > 0.6 && <g transform={`translate(1100 ${FLOOR - 40})`}><Ball x={0} y={0} s={1.4} rot={t * 120} /></g>}
        </g>);
    }
    const daze = p > 0.4;
    return (
      <g>{couch}
        {bo({ viseme: daze ? 'o' : 'grin', blink: daze ? 0.4 : blink, armR: 0.55, look: [1, -0.3], holdR: <Tablet on t={t} /> })}
        {p > 0.1 && T(760, 210, 'RING RING!', C.tomato, 64)}
        {daze && [0, 1].map((i) => <path key={i} transform={`translate(${BX - 42 + i * 84} ${HEAD.y - 10}) rotate(${t * 400})`} d="M0 0 m -16 0 a 16 16 0 1 0 32 0 a 10 10 0 1 0 -20 0 a 5 5 0 1 0 10 0" stroke="#fff" strokeWidth={4} fill="none" />)}
        {daze && T(780, 560, 'JUST ONE MORE...', C.grape, 58)}
      </g>);
  }
  if (cena === 'tabletable') {
    const dinner = <g><Bg wall="#FFF0C8" wall2="#FFF8E4" floor="#E9B987" /><KTable x={1100} /><Plate x={980} y={FLOOR - 360} />{kiwiAt(1330, side === 'A' && p > 0.4 ? 'frown' : 'grin')}</g>;
    if (side === 'B') {
      const away = ease(cl((p - 0.1) / 0.3));
      return (
        <g>{dinner}
          {bo({ viseme: p > 0.5 ? 'grin' : 'smile', mouth: p > 0.5 && p < 0.9 ? 0.6 : 0, armR: away < 1 ? 0.5 : 0.2, look: [1, -0.2], holdR: away < 1 ? <Tablet on={false} t={t} /> : null })}
          {away >= 1 && <g transform="translate(250 610)"><Tablet on={false} t={t} /></g>}
          {p > 0.5 && T(740, 210, 'HOW WAS YOUR DAY?', C.mint, 50)}
          {p > 0.6 && hearts(1220, FLOOR - 520)}
        </g>);
    }
    return (
      <g>{dinner}
        {bo({ viseme: 'o', armR: 0.6, look: [0.3, 0.6], holdR: <Tablet on t={t} /> })}
        {p > 0.3 && <g transform={`translate(${980 + 60} ${lerp(FLOOR - 380, FLOOR - 10, ease(cl((p - 0.3) / 0.3)))})`}><circle r={18} fill="#D9453B" stroke={INK} strokeWidth={3} /></g>}
        {p > 0.55 && T(760, 210, 'HELLO?', C.tomato, 86)}
      </g>);
  }
  if (cena === 'bedscreen') {
    const night = <g><Bg wall="#3B4A8C" wall2="#26306A" floor="#6C5BA8" night /><Bed x={1050} /></g>;
    if (side === 'A') {
      const put = ease(cl((p - 0.1) / 0.3)), lie = ease(cl((p - 0.45) / 0.3));
      return (
        <g>{night}<Moon x={300} y={230} mood={p > 0.75 ? 'sleep' : 'calm'} t={t} /><Charger x={1440} />
          {put >= 1 && <g transform={`translate(1440 ${FLOOR - 120})`}><Tablet on={false} t={t} /></g>}
          <BoBunny x={lerp(BX, 900, lie)} y={lerp(FLOOR, FLOOR - 120, lie)} s={BS * lerp(1, 0.9, lie)} t={t} blink={p > 0.75 ? 0.08 : blink} suit="#8A63FF" {...face({ viseme: 'smile', armR: put < 1 ? 0.55 : 0.1, look: [1, 0], holdR: put < 1 ? <Tablet on={false} t={t} /> : null })} />
          {lie > 0 && <rect x={730} y={FLOOR - 268} width={540} height={190} rx={50} fill="#7E63E8" stroke={INK} strokeWidth={4.8} opacity={lie} />}
          {p > 0.75 && T(980, FLOOR - 560 - ((t * 50) % 50), 'z z', '#fff', 70)}
        </g>);
    }
    return (
      <g>{night}<Moon x={300} y={230} mood={p > 0.3 ? 'mad' : 'calm'} t={t} />
        <BoBunny x={900} y={FLOOR - 120} s={BS * 0.9} t={t} blink={p > 0.5 ? 0.45 : blink} suit="#8A63FF" {...face({ viseme: p > 0.5 ? 'o' : 'grin', armR: 0.5, look: [1, 0.3], holdR: <Tablet on t={t} /> })} />
        <rect x={730} y={FLOOR - 268} width={540} height={190} rx={50} fill="#7E63E8" stroke={INK} strokeWidth={4.8} />
        <ellipse cx={1050} cy={FLOOR - 470} rx={240} ry={150} fill="#9EE6FF" opacity={0.25 + 0.1 * Math.sin(t * 9)} />
        {p > 0.5 && T(150, 520, 'YAWN!', C.sun, 76)}
      </g>);
  }

  /* ---------- #12 desculpa ---------- */
  if (cena === 'bump') {
    const fall = ease(cl((p - 0.25) / 0.2));
    const kiwiDown = <g transform={`rotate(${fall * -70} 1060 ${FLOOR})`}>{kiwiAt(1060, 'frown')}</g>;
    const blocks = [0, 1, 2].map((i) => <rect key={i} x={1180 + i * 70 + fall * i * 40} y={FLOOR - 80 - (2 - i) * 0 + fall * 10} width={64} height={64} rx={10} fill={[C.tomato, C.sun, C.mint][i]} stroke={INK} strokeWidth={4} transform={`rotate(${fall * (i - 1) * 40} ${1212 + i * 70} ${FLOOR - 48})`} />);
    if (side === 'B') {
      const w = walkTo(BX - 150, 880, cl(p / 0.3)), help = ease(cl((p - 0.55) / 0.3));
      return (
        <g><Bg wall="#E3F1FF" wall2="#F4F9FF" floor="#C9DDF0" />{blocks}
          {help < 1 ? <g transform={`rotate(${(1 - help) * fall * -70} 1060 ${FLOOR})`}>{kiwiAt(1060, help > 0.5 ? 'grin' : 'frown')}</g> : kiwiAt(1060, 'grin')}
          <BoBunny x={w.x} y={FLOOR} s={BS} t={t} blink={blink} walk={w.walk} {...face({ viseme: p > 0.4 ? 'o' : 'grin', armR: p > 0.5 ? 0.6 : 0.2, look: [1, 0.2] })} />
          {p > 0.4 && T(150, 300, "I'M SORRY!", C.mint, 78)}
          {p > 0.85 && hearts(1120, FLOOR - 520)}
        </g>);
    }
    const w = walkTo(BX - 150, 880, cl(p / 0.3)), away = walkTo(880, 1700, cl((p - 0.5) / 0.4));
    return (
      <g><Bg wall="#E3F1FF" wall2="#F4F9FF" floor="#C9DDF0" />{blocks}{kiwiDown}
        <BoBunny x={p < 0.5 ? w.x : away.x} y={FLOOR} s={BS} t={t} blink={blink} walk={p < 0.5 ? w.walk : away.walk} {...face({ viseme: 'grin', armR: 0.3, look: [1, 0] })} />
        {p > 0.5 && T(160, 300, 'OUCH!', C.tomato, 90)}
      </g>);
  }
  if (cena === 'returntoy') {
    const room = <g><Bg wall="#FFE9D6" wall2="#FFF6EE" floor="#E9C29A" />{kiwiAt(1200, side === 'A' ? (p > 0.5 ? 'grin' : 'smile') : (p > 0.5 ? 'frown' : 'smile'))}</g>;
    if (side === 'A') {
      const give = ease(cl((p - 0.15) / 0.35));
      return (
        <g>{room}
          {bo({ viseme: 'grin', armR: give < 1 ? 0.6 : 0.2, look: [1, -0.2], holdR: give < 0.5 ? <ToyCar /> : null })}
          {give >= 0.5 && <g transform={`translate(${lerp(BX + 190, 1080, give)} ${FLOOR - 300 + Math.sin(give * Math.PI) * -40})`}><ToyCar /></g>}
          {p > 0.4 && T(740, 200, 'HERE YOU GO!', C.mint, 70)}
          {p > 0.6 && hearts(1150, FLOOR - 520)}
        </g>);
    }
    const hide = ease(cl((p - 0.15) / 0.3));
    return (
      <g>{room}
        <BoBunny x={BX} y={FLOOR} s={BS} t={t} blink={blink} flip={hide > 0.5} {...face({ viseme: 'grin', armR: 0.25, look: [-1, 0], holdR: <ToyCar /> })} />
        {p > 0.5 && T(950, 300, 'MY CAR?', C.tomato, 80)}
        {p > 0.5 && T(240, 300, 'SHH!', C.grape, 70)}
      </g>);
  }
  if (cena === 'helpfriend') {
    const fall = ease(cl((p - 0.05) / 0.2));
    const park = <g><Grass /></g>;
    if (side === 'B') {
      const w = walkTo(BX, 830, cl((p - 0.2) / 0.3)), up = ease(cl((p - 0.55) / 0.3));
      return (
        <g>{park}<g transform={`rotate(${fall * (1 - up) * -80} 1080 ${FLOOR})`}>{kiwiAt(1080, up > 0.5 ? 'grin' : 'frown')}</g>
          <BoBunny x={w.x} y={FLOOR} s={BS} t={t} blink={blink} walk={w.walk} {...face({ viseme: up > 0.5 ? 'grin' : 'o', armR: p > 0.5 ? 0.55 : 0.2, look: [1, 0.3] })} />
          {p > 0.45 && T(150, 300, 'ARE YOU OK?', C.mint, 72)}
          {up > 0.8 && hearts(1100, FLOOR - 520)}
        </g>);
    }
    const laugh = p > 0.3;
    return (
      <g>{park}<g transform={`rotate(${fall * -80} 1080 ${FLOOR})`}>{kiwiAt(1080, 'frown')}</g>
        <BoBunny x={BX} y={FLOOR - (laugh ? Math.abs(Math.sin(t * 10)) * 18 : 0)} s={BS} t={t} blink={laugh ? 0.08 : blink} {...face({ viseme: laugh ? 'grin' : 'o', happyEyes: laugh, mouth: laugh ? 0.8 : 0, armL: laugh ? 0.4 : 0.1, armR: laugh ? 0.4 : 0.1 })} />
        {laugh && T(760, 220, 'HA HA HA!', C.tomato, 80)}
      </g>);
  }

  /* ---------- #13 manhã ---------- */
  if (cena === 'makebed') {
    const room = <g><Bg wall="#FFF3C9" wall2="#FFFBEA" floor="#E9C29A" /><Bed x={1100} /></g>;
    if (side === 'A') {
      const tidy = ease(cl((p - 0.15) / 0.45));
      return (
        <g>{room}
          <Blanket x={1100} mess={1 - tidy} />
          {bo({ viseme: 'grin', armR: 0.4 + 0.3 * Math.sin(t * 9) * (p > 0.1 && p < 0.65 ? 1 : 0), armL: 0.3, look: [1, 0] })}
          <Sparkles x={1100} y={FLOOR - 260} t={t} on={p >= 0.7} s={0.9} />
          {p > 0.7 && T(760, 220, 'ALL NEAT!', C.mint, 80)}
        </g>);
    }
    const w = walkTo(BX, 330, cl((p - 0.1) / 0.5));
    return (
      <g>{room}<Blanket x={1100} mess={1} />
        <BoBunny x={w.x} y={FLOOR} s={BS} t={t} blink={blink} flip walk={w.walk} {...face({ viseme: 'grin', armR: 0.2 })} />
        {p > 0.55 && T(820, 300, 'WHAT A MESS!', C.tomato, 68)}
      </g>);
  }
  if (cena === 'pajamas') {
    const room = <g><Bg wall="#E3F1FF" wall2="#F4F9FF" floor="#C9DDF0" /><Drawer x={1200} open={side === 'B' && p > 0.2 && p < 0.85} /></g>;
    if (side === 'B') {
      const fold = ease(cl((p - 0.15) / 0.3)), put = ease(cl((p - 0.45) / 0.3));
      return (
        <g>{room}
          {bo({ viseme: 'grin', armR: put < 1 ? 0.5 : 0.2, look: [1, -0.1], holdR: put < 0.3 ? <Pajama fold={fold} /> : null })}
          {put >= 0.3 && put < 1 && <g transform={`translate(${lerp(BX + 200, 1200, put)} ${lerp(FLOOR - 300, FLOOR - 250, put) - Math.sin(put * Math.PI) * 100})`}><Pajama fold={1} /></g>}
          <Sparkles x={1200} y={FLOOR - 350} t={t} on={p >= 0.8} s={0.8} />
          {p > 0.8 && T(760, 220, 'FOLDED!', C.mint, 84)}
        </g>);
    }
    const k = ease(cl((p - 0.15) / 0.4));
    return (
      <g>{room}
        {bo({ viseme: 'grin', armR: k < 0.2 ? 0.7 : 0.3, look: [-1, -0.2], holdR: k < 0.2 ? <Pajama fold={0} /> : null })}
        {k >= 0.2 && <g transform={`translate(${lerp(BX + 200, 260, k)} ${lerp(FLOOR - 300, FLOOR - 30, k) - Math.sin(k * Math.PI) * 220}) rotate(${k * 260})`}><Pajama fold={0} /></g>}
        {p > 0.6 && T(840, 300, 'FLOP!', C.tomato, 90)}
      </g>);
  }
  if (cena === 'goodmorning') {
    const kitchen = <g><Bg wall="#FFF0C8" wall2="#FFF8E4" floor="#E9B987" /><circle cx={1350} cy={150} r={70} fill="#FFE07A" stroke={INK} strokeWidth={4} /></g>;
    if (side === 'A') {
      const wave = p > 0.1 && p < 0.8;
      return (
        <g>{kitchen}{kiwiAt(1150, p > 0.4 ? 'grin' : 'smile', { wing: p > 0.4 ? 0.8 : 0.3 })}
          {bo({ viseme: 'grin', mouth: p > 0.15 && p < 0.45 ? 0.7 : 0, armR: wave ? 0.85 + 0.12 * Math.sin(t * 14) : 0.2, look: [1, -0.2] })}
          {p > 0.15 && T(700, 230, 'GOOD MORNING!', C.mint, 62)}
          {p > 0.5 && hearts(1100, FLOOR - 520)}
        </g>);
    }
    return (
      <g>{kitchen}{kiwiAt(1150, p > 0.5 ? 'frown' : 'smile', { wing: p < 0.4 ? 0.8 : 0.2 })}
        <BoBunny x={BX} y={FLOOR} s={BS} t={t} blink={0.35} flip {...face({ viseme: 'frown', brow: 0.7, armR: 0.1, look: [-1, 0.4] })} />
        {p > 0.1 && T(980, 300, 'MORNING!', C.sun, 66)}
        {p > 0.35 && T(160, 520, 'HMPF!', C.grape, 80)}
      </g>);
  }
  return <Bg wall="#ddd" wall2="#eee" floor="#ccc" />;
};
