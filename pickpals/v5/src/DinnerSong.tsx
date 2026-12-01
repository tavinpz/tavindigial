import React from 'react';
import { AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, Fonts } from './PickPals';
import { CoachKiwi, RoomBG } from './Toon';
import { BoBunny } from './Toon2';
import { Txt, Confetti, Sparkle, cam, sp, cl, ease, eio, lerp, CX } from './ToonEp';

/* "Don't Talk With Your Mouth Full!" — canção falada no ritmo (104 bpm, 14 compassos). Mesma grade do DontSong.
   Erro em close (fala de boca cheia) -> Crumbo (almôndega travessa) espalha migalhas -> STOP! -> refrão comendo no ritmo -> prato vazio -> loop. */
type Beat = { t0: number; t1: number; txt: string; who: string };
type Dados = { dur: number; quadros: number; beats: Record<string, Beat>; boca: number[]; quem: string; ep: { bpm: number; bars: number; titulo: string; variante?: string; l1?: string; l2?: string; vilao?: string } };
const INK = '#5E4A6E';
const FY = 1250;
const TOPY = FY - 70;           // tampo da mesa
const PLATE = { x: 430, y: TOPY - 6 };

const Meatball: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <g transform={`scale(${s})`}><circle r={16} fill="#B5562F" stroke={INK} strokeWidth={2.5} /><circle cx={-5} cy={-5} r={4} fill="#fff" opacity={0.5} /></g>
);
const Crumbo: React.FC<{ x: number; y: number; t: number; s?: number; veg?: boolean }> = ({ x, y, t, s = 1, veg }) => (
  <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(t * 9) * 10})`}>
    <ellipse cy={52} rx={50} ry={10} fill="#000" opacity={0.12} />
    <path d="M-26 30 l -8 22 M26 30 l 8 22" stroke={INK} strokeWidth={9} strokeLinecap="round" />
    <circle r={52} fill={veg ? '#6CCB5F' : '#B5562F'} stroke={INK} strokeWidth={5} />
    {veg && <path d="M0 -52 C -10 -80 -36 -84 -40 -70 C -26 -64 -12 -60 0 -52 C 10 -80 36 -84 40 -70 C 26 -64 12 -60 0 -52 Z" fill="#3FAE4F" stroke={INK} strokeWidth={3} />}
    {[[-20, -30], [18, -26], [26, 14], [-30, 12], [0, 34]].map(([a, b], i) => <circle key={i} cx={a} cy={b} r={6} fill={veg ? '#4FAE45' : '#8E3F21'} />)}
    <ellipse cx={-16} cy={-34} rx={14} ry={7} fill="#fff" opacity={0.35} />
    <circle cx={-18} cy={-6} r={13} fill="#fff" stroke={INK} strokeWidth={3} /><circle cx={18} cy={-6} r={13} fill="#fff" stroke={INK} strokeWidth={3} />
    <circle cx={-15} cy={-4} r={6} fill={INK} /><circle cx={21} cy={-4} r={6} fill={INK} />
    <path d="M-32 -26 l 18 6 M32 -26 l -18 6" stroke={INK} strokeWidth={5} strokeLinecap="round" />
    <path d="M-16 18 Q 0 32 16 18" stroke={INK} strokeWidth={5} fill="#7A1E3A" strokeLinejoin="round" />
  </g>
);
const Table: React.FC = () => (
  <g>
    <rect x={-300} y={TOPY} width={1700} height={44} rx={18} fill="#E9A86A" stroke={INK} strokeWidth={4.5} />
    <rect x={-300} y={TOPY + 34} width={1700} height={400} fill="#F6E3C8" />
    <path d={`M-300 ${TOPY + 34} h1700`} stroke={INK} strokeWidth={4} />
    {Array.from({ length: 9 }).map((_, i) => <path key={i} d={`M${-300 + i * 200} ${TOPY + 34} l 100 60 l 100 -60`} stroke="#F2B8C6" strokeWidth={10} fill="none" />)}
  </g>
);
const PlateD: React.FC = () => (
  <g transform={`translate(${PLATE.x} ${PLATE.y})`}>
    <ellipse rx={150} ry={34} fill="#fff" stroke={INK} strokeWidth={4} /><ellipse rx={110} ry={22} fill="#F1F5F9" />
  </g>
);
/* 16 garfadas no prato (posição relativa ao centro do prato) */
const BITES: [number, number, string][] = Array.from({ length: 16 }).map((_, i) => [(i % 6 - 2.5) * 32 + (i % 2) * 6, -10 - Math.floor(i / 6) * 16, i % 3 === 0 ? 'm' : 'n']);
export const DinnerSong: React.FC<{ id: string; dados: Dados; semAudio?: boolean }> = ({ id, dados, semAudio }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = f / fps;
  const B = dados.beats;
  const VEG = dados.ep.variante === 'veg';
  const bar = (4 * 60) / dados.ep.bpm, beat = bar / 4;
  const b = (t - 0.04) / bar;                 // compasso atual (float)
  const onBeat = 1 - cl(((t - 0.04) % beat) / 0.18); // pulso a cada tempo
  const at = (k: string, d = 0) => B[k].t0 + d;
  const T = (x: number) => 0.04 + x * bar;
  const q = Math.min(f, dados.boca.length - 1);
  const mouth = (who: string) => (dados.quem[q] === who ? dados.boca[q] : 0);
  const blink = (o = 0) => { const x = (t + o) % 2.1; return t > dados.dur - 0.5 ? 1 : x > 1.8 && x < 1.93 ? 0.1 : 1; };

  // garfadas: o prato começa cheio; no refrão some 1 por tempo (vai até a boca do Bo); volta no fim (Crumbo)
  const eatT = (j: number) => T(6) + j * beat;
  const refill = T(13.35);
  const mouthPos = () => ({ x: boX, y: boY - 429 + 58 });
  const crumbo = (t >= T(2) && t < T(3.4)) || t >= T(13);
  const crX = t < T(13) ? lerp(-120, 900, cl((t - T(2)) / (bar * 1.2))) : lerp(-150, 170, ease((t - T(13)) / (bar * 0.4)));
  const crY = TOPY - 52 - Math.abs(Math.sin((t - 0.04) / beat * Math.PI)) * 70;
  // migalhas: saem da boca do Bo (compasso 0-1) e do Crumbo (2-3); somem no refrão
  const crumbs = Array.from({ length: 22 }).map((_, i) => {
    const fromBo = i < 10;
    const t0 = fromBo ? T(0.3) + i * beat * 0.45 : T(2) + (i - 10) * beat * 0.33;
    if (t < t0 || t > T(6.3)) return null;
    const k = ease(cl((t - t0) / 0.45));
    const sx = fromBo ? 430 + 40 : lerp(-120, 900, cl((t0 - T(2)) / (bar * 1.2)));
    const sy = fromBo ? 961 + 58 : TOPY - 90;
    const ex = fromBo ? 560 + (i * 53) % 300 : 640 + (i * 71) % 380, ey = (i % 4 === 0 && !fromBo) ? 700 + (i % 3) * 20 : TOPY - 8 - (i % 3) * 4;
    const fade = 1 - cl((t - T(6)) / 0.3);
    return { x: lerp(sx, ex, k), y: lerp(sy, ey, k) - Math.sin(k * Math.PI) * 160, o: fade, n: i % 3 === 0 };
  });
  const allDone = t >= eatT(15) + 0.3 && t < refill;

  // Bo: sempre à mesa (x 430); o corpo fica atrás da mesa
  let boX = 430, boY = FY + 140, boVis = 'grin' as any, armR = 0.15, armL = 0.05, bounce = 0, look: [number, number] = [0.3, 0], happy = false, boMouth = mouth('b');
  const chewing = b >= 6 && b < 10;
  const chew = chewing ? 1 - cl(((t - 0.04) % beat) / (beat * 0.6)) : 0;
  if (b < 2) { boVis = 'o'; boMouth = Math.max(boMouth, 0.5 + 0.5 * Math.abs(Math.sin(t * 12))); armR = 0.35 + 0.2 * Math.abs(Math.sin(t * 5)); look = [0.6, 0]; }
  else if (b < 4) { boVis = 'o'; look = [-0.6, 0]; }
  else if (b < 6) { boVis = 'wow'; look = [0.5, -0.1]; }
  else if (b < 10) { boVis = 'smile'; boMouth = 0; armR = 0.3 + 0.35 * chew; look = [0, 0.2]; happy = chew < 0.4; }
  else if (b < 13) { boVis = 'grin'; happy = true; armR = 0.5; bounce = b > 11 ? onBeat * 0.5 : 0; }
  else { boVis = 'wow'; look = [-0.6, 0.2]; }
  if (t > dados.dur - 0.6) { boVis = 'o'; boMouth = 0.6; look = [0.6, 0]; }

  // câmera (grade da skill §9)
  const head = { x: boX, y: boY - 330 * 1.3 };
  const CZ = 2.6, CY = head.y - 120 / CZ, WY = 1070, WZ = 1.4;
  let cx = 600, cy = WY, z = WZ;
  if (b < 1) { cx = head.x + 60; cy = CY; z = CZ + 0.06 * (1 - eio(b / 0.9)); }
  else if (b < 2) { const k = eio((b - 1) / 0.35); cx = lerp(head.x + 60, 600, k); cy = lerp(CY, WY, k); z = lerp(CZ, WZ, k); }
  else if (b < 3) { cx = lerp(420, 720, b - 2); cy = 1080; z = 1.5; }
  else if (b < 4) { cx = 820; cy = 1000; z = lerp(1.5, 1.8, eio(b - 3)); }
  else if (b < 5) { cx = 600; cy = WY; z = WZ + 0.04 * eio(b - 4); }
  else if (b < 6) { cx = 680; cy = WY; z = WZ + 0.04 + 0.04 * eio(b - 5); }
  else if (b < 10) { cx = 600 + Math.sin(t * 1.2) * 24; cy = WY; z = WZ + 0.025 * onBeat; }
  else if (b < 11) { const k = eio((b - 10) / 0.4); cx = lerp(600, head.x + 60, k); cy = lerp(WY, CY, k); z = lerp(WZ, CZ, k); }
  else if (b < 12) { cx = 600; cy = WY; z = WZ + 0.025 * onBeat; }
  else if (b < 13) { const k = eio(b - 12); cx = head.x + 60; cy = CY; z = lerp(2.3, CZ, k); }
  else { const k = eio((b - 13.2) / 0.7); cx = lerp(600, head.x + 60, k); cy = lerp(WY, CY, k); z = lerp(WZ, CZ, k); }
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
          <RoomBG wall="#FFF1D6" wall2="#FFF9EC" px={Math.sin(t * 0.5) * 20} />
          <CoachKiwi x={860} y={FY + 60} s={0.9} t={tF} flip mouth={mouth('k')} viseme={b >= 3 && b < 4 ? 'frown' : 'smile'} brow={b >= 3 && b < 4 ? 0.8 : 0} wing={b >= 6 && b < 10 ? 0.5 + 0.4 * onBeat : b >= 5 && b < 6 ? 0.6 : 0.2} point={b >= 5 && b < 6 ? 0.7 : 0} blink={blink(0.6)} bounce={0} />
          {/* migalhas no boné do Kiwi */}
          {b >= 2.6 && b < 6.3 && [0, 1, 2, 3, 4].map((i) => <circle key={i} cx={830 + i * 26} cy={FY + 60 - 0.9 * 470 - (i % 2) * 10} r={7} fill="#D9A066" stroke={INK} strokeWidth={2} opacity={1 - cl((t - T(6)) / 0.3)} />)}
          <BoBunny x={boX} y={boY - bounce * 26} s={1.3} t={tF} mouth={boMouth} viseme={boVis} happyEyes={happy} look={look} blink={blink()} armR={armR} armL={armL} bounce={bounce} />
          {/* bochechas cheias mastigando */}
          {chewing && [-1, 1].map((sd) => <ellipse key={sd} cx={boX + sd * 94 * 1.3} cy={boY - 429 + 36} rx={24 + 12 * chew} ry={18 + 8 * chew} fill="#FFE6EC" stroke={INK} strokeWidth={3} />)}
          <Table />
          <PlateD />
          {BITES.map(([dx, dy, k], j) => {
            let x = PLATE.x + dx, y = PLATE.y + dy, sc = 1;
            const te = eatT(j);
            if (t >= te && t < refill) { const kk = ease(cl((t - te) / 0.28)); const m = mouthPos(); x = lerp(x, m.x, kk); y = lerp(y, m.y, kk) - Math.sin(kk * Math.PI) * 30; sc = 1 - kk * 0.7; }
            else if (t >= refill) { const kk = ease(cl((t - refill - j * 0.02) / 0.3)); y = y - (1 - kk) * 200; sc = kk; }
            return sc > 0.02 && <g key={j} transform={`translate(${x} ${y}) scale(${sc})`}>{k === 'm' ? (VEG ? <g><circle r={15} fill="#3FAE4F" stroke={INK} strokeWidth={2.5} /><circle cx={-9} cy={-7} r={9} fill="#4FC25E" /><circle cx={9} cy={-7} r={9} fill="#4FC25E" /><rect x={-4} y={8} width={8} height={12} rx={3} fill="#8BD17C" /></g> : <Meatball />) : VEG ? <path d="M-18 -6 L 18 0 L -18 6 Z" fill="#FF8A3D" stroke={INK} strokeWidth={2.5} strokeLinejoin="round" /> : <path d="M-20 0 q 10 -14 20 0 t 20 0" stroke="#F4C04E" strokeWidth={10} fill="none" strokeLinecap="round" />}</g>;
          })}
          {crumbs.map((c, i) => c && (c.n ? <path key={i} transform={`translate(${c.x} ${c.y})`} d="M-14 0 q 7 -10 14 0 t 14 0" stroke={VEG ? '#FF8A3D' : '#F4C04E'} strokeWidth={8} fill="none" strokeLinecap="round" opacity={c.o} /> : <circle key={i} cx={c.x} cy={c.y} r={8} fill={VEG ? '#5BBF4E' : '#D9453B'} opacity={c.o} />))}
          {crumbo && <Crumbo x={crX} y={crY} t={t} s={1.0} veg={VEG} />}
          {allDone && [0, 1, 2, 3].map((i) => <Sparkle key={i} x={PLATE.x - 150 + i * 100} y={PLATE.y - 60 - (i % 2) * 40} t={((t - eatT(15)) * 1.3 + i * 0.25) % 1} s={1.2} />)}
          {b >= 12 && b < 13 && [0, 1, 2].map((i) => <path key={i} transform={`translate(${boX + 220 + i * 40} ${boY - 560 - ((t * 120 + i * 50) % 160)}) scale(1.2)`} d="M0 8 C -20 -8 -12 -24 0 -14 C 12 -24 20 -8 0 8 Z" fill={C.pink} stroke={INK} strokeWidth={2.4} />)}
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
          const n = BITES.filter((_, j) => t >= eatT(j) + 0.28).length;
          return <g transform={`translate(${CX} 360) scale(${1 + 0.1 * onBeat})`}>
            <rect x={-230} y={-56} width={460} height={112} rx={56} fill={C.mint} stroke={INK} strokeWidth={5.4} />
            <Txt x={0} y={6} size={64} sw={12}>{`BITES ${n} / ${BITES.length}`}</Txt>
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
