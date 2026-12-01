import React from 'react';
import { AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, Fonts } from './PickPals';
import { CoachKiwi, RoomBG } from './Toon';
import { BoBunny } from './Toon2';
import { Txt, Confetti, Sparkle, cam, sp, cl, ease, eio, lerp, CX } from './ToonEp';

/* "Don't Leave Your Toys on the Floor!" — canção falada no ritmo (104 bpm, 14 compassos).
   Molde Milo/Peekaboo: erro em close -> vilão fofo -> STOP! -> conserto no ritmo -> final feliz -> loop. */
type Beat = { t0: number; t1: number; txt: string; who: string };
type Dados = { dur: number; quadros: number; beats: Record<string, Beat>; boca: number[]; quem: string; ep: { bpm: number; bars: number; titulo: string } };
const INK = '#5E4A6E';
const FY = 1250;
const BASKET = { x: 860, y: FY + 150 };

/* ---------- brinquedos ---------- */
const Block: React.FC<{ c: string; l: string }> = ({ c, l }) => (
  <g><rect x={-38} y={-38} width={76} height={76} rx={12} fill={c} stroke={INK} strokeWidth={3.6} />
    <text textAnchor="middle" y={16} fontFamily="Fredoka" fontWeight={700} fontSize={46} fill="#fff" stroke={INK} strokeWidth={2.4} paintOrder="stroke">{l}</text></g>
);
const Car: React.FC = () => (
  <g><path d="M-60 0 L -50 -30 L -10 -50 L 30 -50 L 50 -26 L 64 -20 L 64 0 Z" fill={C.tomato} stroke={INK} strokeWidth={3.6} strokeLinejoin="round" />
    <rect x={-20} y={-44} width={36} height={18} rx={4} fill="#CFF0FF" stroke={INK} strokeWidth={2.4} />
    <circle cx={-34} cy={4} r={16} fill="#444" stroke={INK} strokeWidth={3.0} /><circle cx={40} cy={4} r={16} fill="#444" stroke={INK} strokeWidth={3.0} /></g>
);
const BallT: React.FC = () => (<g><circle r={36} fill={C.grape} stroke={INK} strokeWidth={3.6} /><path d="M-36 0 Q 0 -22 36 0" stroke="#fff" strokeWidth={5.4} fill="none" /><path d="M0 -36 Q 14 0 0 36" stroke={C.sun} strokeWidth={4.8} fill="none" /></g>);
const Ducky: React.FC = () => (<g><ellipse rx={40} ry={26} fill={C.sun} stroke={INK} strokeWidth={3.6} /><circle cx={26} cy={-30} r={20} fill={C.sun} stroke={INK} strokeWidth={3.6} /><path d="M42 -32 l 18 5 l -18 7 Z" fill="#FF8A3D" stroke={INK} strokeWidth={2.4} /><circle cx={30} cy={-35} r={4} fill={INK} /></g>);
const Star: React.FC = () => (<path d="M0 -40 L 11 -13 L 40 -12 L 18 7 L 25 36 L 0 20 L -25 36 L -18 7 L -40 -12 L -11 -13 Z" fill={C.mint} stroke={INK} strokeWidth={3.6} strokeLinejoin="round" />);
export const Teddy: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <g transform={`scale(${s})`}>
    <circle cx={-30} cy={-62} r={16} fill="#B97A47" stroke={INK} strokeWidth={3.0} /><circle cx={30} cy={-62} r={16} fill="#B97A47" stroke={INK} strokeWidth={3.0} />
    <ellipse cy={20} rx={40} ry={44} fill="#B97A47" stroke={INK} strokeWidth={3.6} />
    <circle cy={-34} r={38} fill="#C98B55" stroke={INK} strokeWidth={3.6} />
    <ellipse cy={-24} rx={16} ry={11} fill="#F0D2AE" /><circle cy={-28} r={5} fill={INK} />
    <circle cx={-13} cy={-42} r={5} fill={INK} /><circle cx={13} cy={-42} r={5} fill={INK} />
    <path d="M-8 -16 q 8 6 16 0" stroke={INK} strokeWidth={1.8} fill="none" />
  </g>
);
const Basket: React.FC<{ fill: number }> = ({ fill }) => (
  <g transform={`translate(${BASKET.x} ${BASKET.y})`}>
    <path d="M-130 -120 L 130 -120 L 108 40 L -108 40 Z" fill="#E7B46E" stroke={INK} strokeWidth={4.8} strokeLinejoin="round" />
    {[-80, -40, 0].map((yy) => <path key={yy} d={`M-122 ${yy} h244`} stroke="#B9844A" strokeWidth={4.8} />)}
    <rect x={-60} y={-200} width={120} height={70} rx={35} fill="#fff" stroke={INK} strokeWidth={3.6} opacity={fill > 0.9 ? 1 : 0} />
    <text textAnchor="middle" y={-152} fontFamily="Fredoka" fontWeight={700} fontSize={40} fill={C.mint} opacity={fill > 0.9 ? 1 : 0}>FULL!</text>
  </g>
);
/* Tripsy: bloquinho travesso com olhos */
const Tripsy: React.FC<{ x: number; y: number; t: number; s?: number }> = ({ x, y, t, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(t * 9) * 8})`}>
    <ellipse cy={70} rx={70} ry={14} fill="#000" opacity={0.12} />
    <path d="M-40 40 l -10 30 M40 40 l 10 30" stroke={INK} strokeWidth={7.2} strokeLinecap="round" />
    <rect x={-70} y={-70} width={140} height={120} rx={22} fill={C.grape} stroke={INK} strokeWidth={4.8} />
    <rect x={-56} y={-60} width={112} height={26} rx={12} fill="#fff" opacity={0.25} />
    <circle cx={-26} cy={-14} r={18} fill="#fff" stroke={INK} strokeWidth={3.0} /><circle cx={26} cy={-14} r={18} fill="#fff" stroke={INK} strokeWidth={3.0} />
    <circle cx={-22} cy={-12} r={8} fill={INK} /><circle cx={30} cy={-12} r={8} fill={INK} />
    <path d="M-44 -40 l 26 8 M44 -40 l -26 8" stroke={INK} strokeWidth={4.2} strokeLinecap="round" />
    <path d="M-24 20 Q 0 40 24 20" stroke={INK} strokeWidth={4.2} fill="#7A1E3A" strokeLinejoin="round" />
  </g>
);

/* posições da bagunça (x, y no chão, rotação) e tipo */
const TOYS: [number, number, number, string][] = [
  [180, FY + 120, -12, 'car'], [330, FY + 210, 8, 'A'], [700, FY + 90, -6, 'ball'], [560, FY + 230, 14, 'B'], [120, FY + 260, 20, 'duck'],
  [420, FY + 110, -18, 'C'], [760, FY + 240, 10, 'star'], [260, FY + 60, 6, 'ball2'], [620, FY + 160, -10, 'D'], [470, FY + 280, 0, 'car2'],
  [900, FY + 60, 12, 'E'], [80, FY + 150, -4, 'star2'], [350, FY + 300, -20, 'F'], [800, FY + 150, 6, 'duck2'], [540, FY + 50, 18, 'G'], [200, FY + 200, -8, 'H'],
];
const Toy: React.FC<{ k: string }> = ({ k }) => {
  if (k.startsWith('car')) return <Car />;
  if (k.startsWith('ball')) return <BallT />;
  if (k.startsWith('duck')) return <Ducky />;
  if (k.startsWith('star')) return <Star />;
  const cols = [C.tomato, C.sun, C.mint, '#3E9BFF', C.pink, C.grape, '#FF8A3D', '#5BC8C0'];
  return <Block c={cols[k.charCodeAt(0) % 8]} l={k} />;
};

export const DontSong: React.FC<{ id: string; dados: Dados; semAudio?: boolean }> = ({ id, dados, semAudio }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = f / fps;
  const B = dados.beats;
  const bar = (4 * 60) / dados.ep.bpm, beat = bar / 4;
  const b = (t - 0.04) / bar;                 // compasso atual (float)
  const onBeat = 1 - cl(((t - 0.04) % beat) / 0.18); // pulso a cada tempo
  const at = (k: string, d = 0) => B[k].t0 + d;
  const T = (x: number) => 0.04 + x * bar;
  const q = Math.min(f, dados.boca.length - 1);
  const mouth = (who: string) => (dados.quem[q] === who ? dados.boca[q] : 0);
  const blink = (o = 0) => { const x = (t + o) % 2.1; return t > dados.dur - 0.5 ? 1 : x > 1.8 && x < 1.93 ? 0.1 : 1; };

  // brinquedos: aparecem (0-2 já no chão; Tripsy espalha mais no compasso 2), vão para o cesto no refrão (1 por tempo, compassos 6-9), voltam no fim (13)
  const spawn = (j: number) => (j < 8 ? -1 : T(2) + (j - 8) * beat * 0.5);
  const clean = (j: number) => T(6) + j * beat;
  const respill = T(13.35);
  const toyState = (j: number) => {
    const [x, y, r, k] = TOYS[j];
    if (t >= respill) { const kk = ease((t - respill - j * 0.02) / 0.35); return { x: lerp(BASKET.x, x, kk), y: lerp(BASKET.y - 60, y, kk) - Math.sin(kk * Math.PI) * 300, r: r + (1 - kk) * 200, s: 1, k }; }
    const tc = clean(j);
    if (t >= tc) { const kk = ease((t - tc) / 0.32); return { x: lerp(x, BASKET.x + ((j % 4) - 1.5) * 40, kk), y: lerp(y, BASKET.y - 70 - (j % 3) * 14, kk) - Math.sin(kk * Math.PI) * 340, r: r + kk * 360, s: lerp(1, 0.8, kk), k }; }
    const ts = spawn(j);
    if (ts > 0) { const kk = ease((t - ts) / 0.3); if (t < ts) return null; return { x: lerp(TRIPX(ts), x, kk), y: lerp(FY + 100, y, kk) - Math.sin(kk * Math.PI) * 220, r: r * kk, s: kk, k }; }
    return { x, y, r, s: 1, k };
  };
  const TRIPX = (tt: number) => lerp(-150, 760, cl((tt - T(2)) / (bar * 0.95)));
  const tripVisible = (t >= T(2) && t < T(3.2)) || t >= T(13);
  const tripX = t < T(13) ? TRIPX(t) : lerp(-150, 420, ease((t - T(13)) / (bar * 0.4)));
  const tripY = FY + 120 - Math.abs(Math.sin((t - 0.04) / beat * Math.PI)) * 90;
  const teddyFound = t >= T(10);

  // Bo: posição e pose por trecho
  let boX = 470, boY = FY + 140, boFlip = false, boWalk = 0, boVis = 'grin' as any, armR = 0.15, armL = 0.05, bounce = 0, look: [number, number] = [0, 0], happy = false, holdR: React.ReactNode = null;
  if (b < 1) { armR = 0.6 + 0.1 * Math.sin(t * 6); holdR = <g transform="scale(0.8) rotate(-20)"><Car /></g>; look = [0.6, -0.2]; }
  else if (b < 2) { const k = ease((b - 1.35) / 0.6); boX = lerp(470, 1250, k); boWalk = k > 0 && k < 1 ? t * 1.8 : 0; boVis = 'smile'; look = [1, 0]; }
  else if (b < 3) { boX = 1300; }
  else if (b < 4) { const k = ease((b - 3) / 0.35); boX = lerp(1250, 560, k); boWalk = k < 1 ? t * 1.8 : 0; boVis = 'frown'; look = [Math.sin(t * 3), 0.4]; boFlip = true; }
  else if (b < 6) { boX = 560; boVis = 'wow'; look = [-0.4, 0.3]; }
  else if (b < 10) { boX = 520; boVis = 'grin'; bounce = onBeat; armR = 0.4 + 0.5 * onBeat; armL = 0.4 + 0.5 * (1 - onBeat); look = [0.6, -0.2]; }
  else if (b < 13) { boX = 520; boVis = 'grin'; happy = true; armR = 0.55; holdR = teddyFound ? <g transform="translate(10 -30)"><Teddy s={0.9} /></g> : null; bounce = b > 11 ? onBeat * 0.6 : 0; }
  else { boX = 470; boVis = t > dados.dur - 0.6 ? 'grin' : 'wow'; look = [-0.6, 0.2]; armR = 0.15; }

  // câmera
  const head = { x: boX, y: boY - 300 * 1.3 };
  let cx = 540, cy = 1150, z = 1.05;
  if (b < 1) { cx = head.x + 40; cy = head.y + 50; z = lerp(2.4, 2.2, eio(b / 0.9)); }
  else if (b < 2) { cx = lerp(head.x, 600, eio((b - 1) / 0.3)); cy = lerp(head.y + 60, 1380, eio((b - 1) / 0.3)); z = lerp(3.0, 1.15, eio((b - 1) / 0.3)); }
  else if (b < 3) { cx = lerp(300, 700, (b - 2)); cy = 1300; z = 1.5; }
  else if (b < 4) { cx = lerp(800, head.x, eio((b - 3) / 0.5)); cy = lerp(1250, head.y + 60, eio((b - 3.3) / 0.5)); z = lerp(1.3, 2.8, eio((b - 3.3) / 0.5)); }
  else if (b < 5) { cx = 540; cy = 1300; z = 1.0 + 0.05 * eio(b - 4); }
  else if (b < 6) { cx = 640; cy = 1300; z = 1.25 + 0.04 * eio(b - 5); }
  else if (b < 10) { cx = 560 + Math.sin(t * 1.2) * 30; cy = 1380; z = 1.12 + 0.03 * onBeat; }
  else if (b < 11) { cx = head.x; cy = head.y + 80; z = lerp(1.6, 2.9, eio((b - 10) / 0.4)); }
  else if (b < 12) { cx = 560; cy = 1300; z = 1.0 + 0.03 * onBeat; }
  else if (b < 13) { cx = head.x; cy = head.y + 70; z = lerp(2.2, 2.9, eio(b - 12)); }
  else { const k = eio((b - 13.2) / 0.7); cx = lerp(560, 510, k); cy = lerp(1380, FY + 140 - 300 * 1.3 + 50, k); z = lerp(1.15, 2.4, k); }
  const frozen = b >= 4 && b < 4.45;
  const shake = b >= 4 && b < 4.15 ? Math.sin(t * 90) * 14 * (1 - (b - 4) / 0.15) : 0;
  const tF = frozen ? T(4) : t;

  // texto da letra (palavra atual em amarelo) e chips
  const cur = Object.values(B).find((x) => t >= x.t0 - 0.05 && t <= x.t1 + 0.35);
  let lyric: React.ReactNode = null;
  if (cur && cur.txt !== 'STOP!' && t > 0.15 && t < dados.dur - 0.3) {
    const ws = cur.txt.split(' '); const tot = ws.reduce((a, w) => a + w.length + 1, 0);
    let acc = 0; let wi = ws.findIndex((w) => { acc += w.length + 1; return t < cur.t0 + ((cur.t1 - cur.t0) * acc) / tot; });
    if (wi < 0) wi = ws.length - 1;
    lyric = <Txt x={CX} y={1190} size={92} fill={C.sun} sw={20} s={1 + 0.08 * onBeat}>{ws[wi].toUpperCase()}</Txt>;
  }
  const isTitle = b < 1 || b >= 13.85 || (b >= 4.35 && b < 5) || (b >= 11 && b < 12);
  const tt0 = b < 1 ? -1 : b >= 13.85 ? T(13.85) : b < 6 ? T(4.35) : T(11);

  return (
    <AbsoluteFill style={{ background: '#BEE4FF' }}>
      <Fonts />
      {!semAudio && <Audio src={staticFile(`pp/${id}/audio.wav`)} />}
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <defs><filter id="grey"><feColorMatrix type="saturate" values="0.2" /></filter></defs>
        <g transform={cam(cx, cy, z, shake)} filter={frozen ? 'url(#grey)' : undefined}>
          <RoomBG wall="#FFE3EE" wall2="#FFF4F8" px={Math.sin(t * 0.5) * 20} />
          <Basket fill={t >= clean(15) + 0.3 && t < respill ? 1 : 0} />
          {/* Teddy escondido sob o último brinquedo */}
          {!teddyFound && t > T(2.9) && t < T(10) && <g transform={`translate(${TOYS[15][0]} ${TOYS[15][1] + 10}) rotate(-30)`} opacity={t >= clean(15) ? 1 : 0.0}><Teddy s={0.9} /></g>}
          {TOYS.map((_, j) => { const s = toyState(j); return s && <g key={j} transform={`translate(${s.x} ${s.y}) rotate(${s.r}) scale(${s.s})`}><Toy k={s.k} /></g>; })}
          {b >= 5 && b < 10 && <CoachKiwi x={lerp(1400, 880, ease((b - 5) / 0.4))} y={FY + 60} s={0.9} t={tF} flip mouth={mouth('k')} viseme="smile" wing={b >= 6 ? 0.5 + 0.4 * onBeat : 0.2} point={b < 6 ? 0.7 : 0} blink={blink(0.6)} bounce={0} />}
          <BoBunny x={boX} y={boY - bounce * 30} s={1.3} t={tF} flip={boFlip} walk={boWalk} mouth={mouth('b')} viseme={boVis} happyEyes={happy} look={look} blink={blink()} armR={armR} armL={armL} bounce={bounce} holdR={holdR} />
          {tripVisible && <Tripsy x={tripX} y={tripY} t={t} s={1.1} />}
          {b >= 3.4 && b < 4 && <g transform={`translate(${boX + 150} ${boY - 620}) scale(${sp(f, fps, T(3.4), 8)})`}><circle r={60} fill="#fff" stroke={INK} strokeWidth={4.2} /><Txt x={0} y={6} size={80} fill={C.tomato} sw={0}>?</Txt></g>}
          {teddyFound && t < T(11) && [0, 1, 2, 3].map((i) => <Sparkle key={i} x={boX - 120 + i * 80} y={boY - 640 - i * 20} t={((t - T(10)) * 1.2 + i * 0.25) % 1} s={1.4} />)}
          {teddyFound && t < T(11) && [0, 1, 2].map((i) => <path key={i} transform={`translate(${boX - 100 + i * 100} ${boY - 760 - ((t * 120 + i * 50) % 160)}) scale(1.4)`} d="M0 8 C -20 -8 -12 -24 0 -14 C 12 -24 20 -8 0 8 Z" fill={C.pink} stroke={INK} strokeWidth={2.4} />)}
          {b >= 12 && b < 13 && [0, 1, 2, 3, 4].map((i) => <Sparkle key={i} x={200 + i * 170} y={900 + (i % 2) * 140} t={((t - T(12)) * 1.4 + i * 0.2) % 1} s={1.6} />)}
        </g>

        {/* STOP! */}
        {b >= 4 && b < 4.45 && (
          <g transform={`translate(${CX} 620) scale(${sp(f, fps, T(4), 6)}) rotate(-6)`}>
            <path d="M-150 -360 L 150 -360 L 360 -150 L 360 150 L 150 360 L -150 360 L -360 150 L -360 -150 Z" transform="scale(0.62)" fill={C.tomato} stroke="#fff" strokeWidth={13.2} />
            <Txt x={0} y={8} size={150} sw={0}>STOP!</Txt>
          </g>
        )}
        {/* título-regra */}
        {isTitle && (
          <g transform={`translate(${CX} ${b < 1 || b >= 13.85 ? 310 : 420}) scale(${(b < 1 || b >= 13.85 ? 0.66 : 0.85) * sp(f, fps, tt0, 9)}) rotate(-3)`}>
            <rect x={-420} y={-170} width={840} height={340} rx={60} fill="#fff" stroke={INK} strokeWidth={7.2} />
            <Txt x={0} y={-95} size={92} fill={C.tomato} sw={16}>DON'T LEAVE</Txt>
            <Txt x={0} y={5} size={82} fill={C.grape} sw={14}>YOUR TOYS ON</Txt>
            <Txt x={0} y={100} size={82} fill={C.grape} sw={14}>THE FLOOR!</Txt>
          </g>
        )}
        {/* contador de brinquedos no refrão */}
        {b >= 6 && b < 10 && (() => {
          const n = TOYS.filter((_, j) => t >= clean(j) + 0.32).length;
          return <g transform={`translate(${CX} 360) scale(${1 + 0.1 * onBeat})`}>
            <rect x={-170} y={-56} width={340} height={112} rx={56} fill={C.mint} stroke={INK} strokeWidth={5.4} />
            <Txt x={0} y={6} size={70} sw={12}>{`${n} / ${TOYS.length}`}</Txt>
          </g>;
        })()}
        {b >= 1.2 && b < 2 && <Txt x={CX} y={420} size={90} fill={C.sun} sw={18} rot={-4} s={sp(f, fps, T(1.2), 8)}>MESSY!</Txt>}
        {b >= 2 && b < 3 && <Txt x={CX} y={420} size={90} fill={C.grape} sw={18} rot={4} s={sp(f, fps, T(2), 8)}>OH NO, TRIPSY!</Txt>}
        {b >= 13 && b < 13.6 && <Txt x={CX} y={420} size={96} fill={C.tomato} sw={18} rot={-4} s={sp(f, fps, T(13), 8)}>UH-OH!</Txt>}
        {b >= 6 && b < 6.5 && <Confetti t={t - T(6)} x={CX} y={700} n={30} />}
        {lyric}
        {[T(1), T(2), T(4), T(6), T(10), T(13)].map((x, k) => <rect key={k} width={1080} height={1920} fill="#fff" opacity={cl(1 - Math.abs(t - x) * 9) * 0.6} />)}
      </svg>
    </AbsoluteFill>
  );
};
