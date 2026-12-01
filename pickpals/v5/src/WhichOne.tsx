import React from 'react';
import { AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, Fonts } from './PickPals';
import { Txt, Stamp, Confetti, sp, cl, eio, lerp, CX } from './ToonEp';
import { Scene, headOf } from './Scenes';

/* "Which One Is Right? #N" — 3 situações, tela dividida A/B (molde Boppy) + closes do Bo (régua Ecoom).
   Área segura x 110–910, y 290–1250. Mundo da cena 1560 x 780. */
type Beat = { t0: number; t1: number; txt: string; who: string };
type Sit = { cena: string; tema: string; a: string; b: string; right: 'A' | 'B'; ans: string };
type Dados = { dur: number; quadros: number; beats: Record<string, Beat>; boca: number[]; quem: string; ep: { num: number; sits: Sit[] } };
const INK = C.ink;
const PX = 120, PW = 780, PH = 390, PYA = 420, PYB = 838, MID = 824;
/* grade de espaçamento (skill desenho-infantil-ecoom §9): faixa de título 300–470, nada de texto sobre o rosto */
const BAND_Y = 372, HEAD_Y = 1080;

const Stripes: React.FC<{ t: number }> = ({ t }) => {
  const cols = ['#FFD6E7', '#FFF1B8', '#D4F7E6', '#D6ECFF', '#E7DBFF'];
  const off = (t * 90) % 500;
  return (
    <g>
      <rect width={1080} height={1920} fill="#FFF7EC" />
      <g transform={`rotate(-30 540 960) translate(${-off} 0)`}>
        {Array.from({ length: 16 }).map((_, i) => <rect key={i} x={-1400 + i * 100 * 3.2} y={-1200} width={160} height={4400} fill={cols[i % 5]} />)}
      </g>
    </g>
  );
};

/* moldura de painel com a cena dentro */
const Panel: React.FC<{ y: number; lab: 'A' | 'B'; txt: string; dim: number; act: number; res: number; children: React.ReactNode; f: number; fps: number; tl: number }> = ({ y, lab, txt, dim, act, res, children, f, fps, tl }) => {
  const s = 1 + act * 0.035;
  const col = lab === 'A' ? '#3E9BFF' : '#FF8A3D';
  const glow = res > 0 ? C.mint : res < 0 ? C.tomato : col;
  return (
    <g transform={`translate(${PX + PW / 2} ${y + PH / 2}) scale(${s}) translate(${-PW / 2} ${-PH / 2})`}>
      <rect x={-12} y={-12} width={PW + 24} height={PH + 24} rx={44} fill={glow} stroke={INK} strokeWidth={8} />
      <clipPath id={`cp${lab}`}><rect width={PW} height={PH} rx={34} /></clipPath>
      <g clipPath={`url(#cp${lab})`}>
        <svg width={PW} height={PH} viewBox="150 50 1360 680">{children}</svg>
        <rect width={PW} height={PH} fill="#1B1830" opacity={dim * 0.55} />
      </g>
      <g transform={`translate(52 46) scale(${0.9 + 0.1 * act})`}>
        <circle r={36} fill={col} stroke={INK} strokeWidth={7} /><Txt x={0} y={3} size={46} sw={0}>{lab}</Txt>
      </g>
      {tl > 0 && (
        <g transform={`translate(${PW / 2} ${PH - 36}) scale(${sp(f, fps, tl, 9)})`}>
          <rect x={-(txt.length * 10 + 34)} y={-28} width={txt.length * 20 + 68} height={56} rx={28} fill="#fff" stroke={INK} strokeWidth={5} />
          <Txt x={0} y={3} size={34} fill={INK} sw={0}>{txt}</Txt>
        </g>
      )}
    </g>
  );
};

export const WhichOne: React.FC<{ id: string; dados: Dados; semAudio?: boolean }> = ({ id, dados, semAudio }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = f / fps;
  const B = dados.beats, ep = dados.ep;
  const at = (k: string, d = 0) => B[k].t0 + d;
  const blink = (o = 0) => { const x = (t + o) % 1.9; return t > dados.dur - 0.5 ? 1 : x > 1.55 && x < 1.68 ? 0.1 : 1; };
  const q = Math.min(f, dados.boca.length - 1);
  const mouth = (who: string) => (dados.quem[q] === who ? dados.boca[q] : 0);

  // em qual situação estamos
  const N = ep.sits.length;
  let i = 0;
  for (let k = 0; k < N; k++) if (t >= at(`t${k}`) - 0.12) i = k;
  const s = ep.sits[i];
  const tA = at(`a${i}`), tB = at(`b${i}`), tC = at(`c${i}`), tR = at(`r${i}`), tY = at(`y${i}`);
  const nextT = i < N - 1 ? at(`t${i + 1}`) - 0.12 : at('end') - 0.1;
  const isEnd = t >= at('end') - 0.1;
  const isHook = t < at('t0') - 0.12;
  const split = !isHook && !isEnd && t >= tA - 0.12 && t < tY - 0.05;
  const closeWin = !isEnd && t >= tY - 0.05;
  const closeIntro = !isHook && !isEnd && t < tA - 0.12;

  const pA = cl((t - tA - 0.15) / (tB - tA - 0.2));
  const pB = cl((t - tB - 0.15) / (tC - tB - 0.2));
  const done = t >= tR - 0.05;
  const resA = done ? (s.right === 'A' ? 1 : -1) : 0, resB = done ? -resA : 0;
  const phase = t < tB - 0.05 ? 'A' : t < tC - 0.05 ? 'B' : 'C';

  // ----- close (gancho, tema, vitória, fim): cabeça do Bo >= 40% da altura
  const Close: React.FC<{ cena: string; side: 'A' | 'B'; p: number; res: number; z: number; title: React.ReactNode; dx?: number }> = ({ cena, side, p, res, z, title, dx = 0 }) => (
    <g>
      <g transform={`translate(${540} ${HEAD_Y}) scale(${z}) translate(${-headOf(cena, side, p).x - dx} ${-headOf(cena, side, p).y})`}>
        <g className="semtexto"><Scene cena={cena} side={side} p={p} t={t} res={res} blink={blink()} mouth={mouth('b')} /></g>
      </g>
      {title}
    </g>
  );

  const punch = (t0: number) => (t >= t0 && t < t0 + 0.35 ? Math.sin(((t - t0) / 0.35) * Math.PI) * 0.035 : 0);
  let body: React.ReactNode;

  if (isHook || isEnd) {
    // gancho e fim são o MESMO quadro (loop): Bo de perto, título grande
    const z = 2.85 + (isEnd ? 0 : 0.08 * eio(t / 2.1)) + punch(0.9) * 1.5;
    const t0 = isEnd ? at('end') - 0.1 : -0.3;
    body = (
      <Close cena={ep.sits[0].cena} side="A" p={0} res={0} z={z} dx={isEnd ? 0 : Math.sin(t * 1.3) * 12}
        title={<g>
          <g transform={`translate(${CX} ${BAND_Y - 30}) scale(${isEnd ? sp(f, fps, t0, 12) : 1})`}>
            <Txt x={0} y={0} size={78} fill={C.sun} sw={16}>WHICH ONE IS RIGHT?</Txt>
          </g>
          <g transform={`translate(${CX} ${BAND_Y + 62}) scale(${(isEnd ? sp(f, fps, t0 + 0.1, 12) : 1) * (1 + punch(0.9) * 3)})`}>
            <rect x={-70} y={-38} width={140} height={76} rx={38} fill={C.tomato} stroke={INK} strokeWidth={6} />
            <Txt x={0} y={4} size={54} sw={0}>#{ep.num}</Txt>
          </g>
        </g>} />
    );
  } else if (closeIntro) {
    const t0 = at(`t${i}`) - 0.12;
    const z = lerp(2.75, 2.9, eio((t - t0) / 1.0));
    body = (
      <Close cena={s.cena} side={s.right} p={0} res={0} z={z}
        title={<g transform={`translate(${CX} ${BAND_Y}) scale(${sp(f, fps, t0, 9)})`}>
          <rect x={-(s.tema.length * 22 + 60)} y={-56} width={s.tema.length * 44 + 120} height={112} rx={56} fill={C.sun} stroke={INK} strokeWidth={6} />
          <Txt x={0} y={4} size={66}>{s.tema.toUpperCase()}</Txt>
        </g>} />
    );
  } else if (split) {
    const k0 = tA - 0.12;
    const inA = sp(f, fps, k0, 13), inB = sp(f, fps, k0 + 0.12, 13);
    const dimA = phase === 'B' ? 1 : done && resA < 0 ? 1 : 0;
    const dimB = phase === 'A' ? 1 : done && resB < 0 ? 1 : 0;
    const zoom = 1 + punch(tA) + punch(tB) + punch(tR) + (phase === 'C' && !done ? Math.sin(t * 9) * 0.006 : 0) + 0.01 * Math.sin(t * 1.7);
    const cntK = ['c', 'd', 'e'].map((k) => at(`${k}${i}`));
    const cnt = done ? -1 : cntK.findIndex((v, j) => t >= v - 0.05 && (j === 2 || t < cntK[j + 1] - 0.05));
    const blinkPanel = phase === 'C' && !done ? Math.floor(t * 4) % 2 : -1;
    body = (
      <g>
        <Stripes t={t} />
        <g transform={`translate(540 800) scale(${zoom}) translate(-540 -800)`}>
          <g transform={`translate(${(1 - inA) * -1100} 0)`}>
            <Panel y={PYA} lab="A" txt={s.a} dim={dimA} act={phase === 'A' ? 1 : blinkPanel === 0 ? 1 : 0} res={resA} f={f} fps={fps} tl={phase === 'C' ? 0 : tA - 0.05}>
              <Scene cena={s.cena} side="A" p={pA} t={t} res={resA} blink={blink(0.3)} mouth={phase === 'A' ? mouth('b') : 0} />
            </Panel>
          </g>
          <g transform={`translate(${(1 - inB) * 1100} 0)`}>
            <Panel y={PYB} lab="B" txt={s.b} dim={dimB} act={phase === 'B' ? 1 : blinkPanel === 1 ? 1 : 0} res={resB} f={f} fps={fps} tl={phase === 'C' ? 0 : t >= tB - 0.05 ? tB - 0.05 : 0}>
              <Scene cena={s.cena} side="B" p={pB} t={t} res={resB} blink={blink(0.9)} mouth={phase === 'B' ? mouth('b') : 0} />
            </Panel>
          </g>
        </g>
        {/* título fixo */}
        <g transform={`translate(${CX} 352)`}>
          <Txt x={0} y={0} size={70} fill={C.sun} sw={14}>{`Which One Is Right? #${ep.num}`}</Txt>
        </g>
        {cnt >= 0 && (
          <g transform={`translate(${CX} ${MID}) scale(${sp(f, fps, cntK[cnt], 7)})`}>
            <circle r={96} fill={C.sun} stroke={INK} strokeWidth={11} /><circle r={72} fill="none" stroke="#fff" strokeWidth={6} opacity={0.6} />
            <Txt x={0} y={8} size={130} fill={INK} sw={0}>{3 - cnt}</Txt>
          </g>
        )}
        {done && <>
          <Stamp t={t - tR} ok={resA > 0} x={PX + PW - 60} y={PYA + 60} />
          <Stamp t={t - tR} ok={resB > 0} x={PX + PW - 60} y={PYB + 60} />
          <Confetti t={t - tR} x={CX} y={(resA > 0 ? PYA : PYB) + 150} n={50} />
          <g transform={`translate(${CX} ${MID}) scale(${sp(f, fps, tR, 6)})`}>
            <rect x={-170} y={-62} width={340} height={124} rx={62} fill={C.mint} stroke={INK} strokeWidth={10} />
            <Txt x={0} y={6} size={84} sw={0}>{s.right}!</Txt>
          </g>
        </>}
      </g>
    );
  } else if (closeWin) {
    const t0 = tY - 0.05;
    const z = lerp(1.4, 2.8, eio((t - t0) / 0.45)) + 0.08 * eio((t - t0 - 0.45) / 1.2);
    body = (
      <g>
        <Close cena={s.cena} side={s.right} p={1} res={1} z={z}
          title={<g>
            <g transform={`translate(${CX} ${BAND_Y}) scale(${sp(f, fps, t0 + 0.1, 8)})`}>
              <Txt x={0} y={0} size={96} fill={C.mint} sw={18}>GOOD HABIT!</Txt>
            </g>
          </g>} />
        <Confetti t={t - t0 + 0.3} x={CX} y={300} n={18} />
      </g>
    );
  }

  // legenda: palavra por palavra durante closes (no split o texto vai nos rótulos)
  const cur = Object.entries(B).find(([k, b]) => t >= b.t0 - 0.03 && t <= b.t1 + 0.08 && !/^(a|b|c|d|e|ra|rb)\d/.test(k))?.[1];
  let cap: React.ReactNode = null;
  if (cur && !split && t > 0.15 && t < dados.dur - 0.3) {
    const ws = cur.txt.split(' '); const tot = ws.reduce((a, w) => a + w.length + 1, 0);
    let acc = 0; let wi = ws.findIndex((w) => { acc += w.length + 1; return t < cur.t0 + ((cur.t1 - cur.t0) * acc) / tot; });
    if (wi < 0) wi = ws.length - 1;
    cap = <Txt x={CX} y={1215} size={86} fill="#fff" sw={18} s={1 + 0.06 * cl(1 - ((t * 30) % 3) / 3)}>{ws[wi].toUpperCase()}</Txt>;
  }
  const flash = [at('t0') - 0.12, ...ep.sits.map((_, k) => at(`a${k}`) - 0.12), ...ep.sits.map((_, k) => at(`y${k}`) - 0.05), ...ep.sits.slice(1).map((_, k) => at(`t${k + 1}`) - 0.12), at('end') - 0.1];

  return (
    <AbsoluteFill style={{ background: '#FFF7EC' }}>
      <Fonts />
      {!semAudio && <Audio src={staticFile(`pp/${id}/audio.wav`)} />}
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <style>{'.semtexto text{display:none}'}</style>
        {body}
        {null && cap}
        {flash.map((x, k) => <rect key={k} width={1080} height={1920} fill="#fff" opacity={cl(1 - Math.abs(t - x) * 9) * 0.7} />)}
      </svg>
    </AbsoluteFill>
  );
};
