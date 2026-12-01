import React, { useMemo } from 'react';
import { AbsoluteFill, Img, spring, staticFile, useCurrentFrame } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import * as THREE from 'three';
import '@fontsource/inter/800.css';
import '@fontsource/inter/900.css';
import '@fontsource/jetbrains-mono/500.css';
import '@fontsource/jetbrains-mono/800.css';
import tempos from '../../public/lj60/tempos.json';
import { Ambiente, Camera, Estudio, Pos } from '../u2/tres';
import { Destaque, Gravador, LearjetModel } from './tres';
import { C, Carimbo, CenaProps, Fala, L, MONO, Painel, Rot, SANS, Seta, SVG, T, U, janela, marca, pop } from './lib';

// ======================= Crosswind #06 · The Learjet 60 Crash, Explained by Physics =======================
type V3 = [number, number, number];
type Av = { p?: V3; r?: V3; elev?: number; destaque?: Destaque; solta?: number; flutter?: number } | null;
const AM = U.amarelo;
const sm = (t: number) => t * t * (3 - 2 * t);
const lin = (t: number) => t;
const cl = (v: number) => Math.max(0, Math.min(1, v));
const fmt = (n: number) => Math.round(n).toLocaleString('en-US');

const Ceu: React.FC<{ tempo?: number }> = ({ tempo = 0 }) => {
  const mat = useMemo(() => new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { k: { value: tempo } },
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: 'uniform float k; varying vec3 vP; void main(){ float y = vP.y; vec3 c = mix(vec3(0.62,0.72,0.86), vec3(0.06,0.13,0.3), smoothstep(-0.06,0.08,y)); c = mix(c, vec3(0.006,0.012,0.03), smoothstep(0.08,0.5,y)); float s = max(0., dot(vP, normalize(vec3(-0.7,0.22,-0.6)))); c += vec3(1.,0.95,0.85)*pow(s,220.)*3. + vec3(1.,0.8,0.6)*pow(s,8.)*0.14; vec3 tormenta = mix(vec3(0.25,0.28,0.32), vec3(0.05,0.06,0.08), smoothstep(-0.1,0.4,y)); c = mix(c, tormenta, k); gl_FragColor = vec4(c,1.); }',
  }), [tempo]);
  const nuvens = useMemo(() => {
    const c = document.createElement('canvas'); c.width = 1024; c.height = 1024; const x = c.getContext('2d')!;
    x.fillStyle = '#7d93ad'; x.fillRect(0, 0, 1024, 1024);
    for (let i = 0; i < 1100; i++) { const r = 10 + Math.random() * 70; const g = x.createRadialGradient(0, 0, 0, 0, 0, r); g.addColorStop(0, 'rgba(240,246,255,0.5)'); g.addColorStop(1, 'rgba(240,246,255,0)'); const px = Math.random() * 1024, py = Math.random() * 1024; for (const ox of [-1024, 0, 1024]) for (const oy of [-1024, 0, 1024]) { x.save(); x.translate(px + ox, py + oy); x.fillStyle = g; x.fillRect(-r, -r, 2 * r, 2 * r); x.restore(); } }
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(8, 8); t.colorSpace = THREE.SRGBColorSpace; return t;
  }, []);
  return (
    <group>
      <mesh scale={6000} material={mat}><sphereGeometry args={[1, 32, 16]} /></mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -700, 0]}><planeGeometry args={[30000, 30000]} /><meshStandardMaterial map={nuvens} roughness={1} color={tempo ? '#8a93a0' : '#ffffff'} /></mesh>
      <fog attach="fog" args={[tempo ? '#4a525c' : '#8aa3c4', 1200, 8000]} />
      <hemisphereLight args={['#9ec2ff', '#c8d4e2', 0.9 - tempo * 0.4]} />
      <directionalLight position={[-70, 25, -60]} intensity={3.0 - tempo * 1.6} color="#fff4e2" />
    </group>
  );
};

export const Mundo: React.FC<{ amb: 'ceu' | 'estudio'; cam: [V3, V3, number?]; av?: Av; extra?: React.ReactNode; bloom?: number; tempo?: number; w?: number; h?: number }> = ({ amb, cam, av = {}, extra, bloom, tempo, w = 1920, h = 1080 }) => (
  <ThreeCanvas width={w} height={h} gl={{ antialias: true }} shadows>
    <Ambiente estudio={amb === 'estudio'} />
    <Camera p={cam[0]} alvo={cam[1]} fov={cam[2] ?? 30} />
    {amb === 'estudio' ? <Estudio /> : <Ceu tempo={tempo} />}
    {av && <group position={av.p ?? [0, amb === 'estudio' ? 2.2 : 0, 0]} rotation={av.r ?? [0, 0, 0]}><LearjetModel elev={av.elev} destaque={av.destaque} solta={av.solta} flutter={av.flutter} /></group>}
    {extra}
    <Pos bloom={bloom} />
  </ThreeCanvas>
);
const Fx: React.FC<{ children: React.ReactNode }> = ({ children }) => <AbsoluteFill><SVG>{children}</SVG></AbsoluteFill>;
const Ilu: React.FC<{ txt?: string }> = ({ txt = '3D RECONSTRUCTION · ILLUSTRATIVE' }) => <text x={1856} y={52} textAnchor="end" fill="#c9d2dc" fontFamily={MONO} fontSize={18} letterSpacing={4} opacity={0.45}>{txt}</text>;
const Fonte: React.FC<{ txt: string; op?: number }> = ({ txt, op = 1 }) => <text x={64} y={52} fill="#c9d2dc" fontFamily={MONO} fontSize={18} letterSpacing={3} opacity={0.55 * op}>SOURCE: {txt}</text>;
const Escuro: React.FC<{ k?: number; lado?: 'e' | 'd' | 'tudo' }> = ({ k = 0.6, lado = 'tudo' }) => <AbsoluteFill style={{ background: lado === 'tudo' ? `rgba(4,8,14,${k})` : `linear-gradient(${lado === 'e' ? 90 : 270}deg, rgba(4,8,14,${k}) 0%, rgba(4,8,14,${k * 0.4}) 50%, rgba(4,8,14,0) 75%)` }} />;
const Guia: React.FC<{ x: number; y: number; x2: number; y2: number; txt: string; sub?: string; op: number; cor?: string }> = ({ x, y, x2, y2, txt, sub, op, cor = C.laranja }) => op <= 0 ? null : (
  <g opacity={op}>
    <circle cx={x} cy={y} r={7} fill={cor} /><circle cx={x} cy={y} r={16} fill="none" stroke={cor} strokeWidth={2} opacity={0.6} />
    <polyline points={`${x},${y} ${x2},${y2} ${x2 + (x2 > x ? 60 : -60)},${y2}`} fill="none" stroke={cor} strokeWidth={2.5} />
    <T x={x2 + (x2 > x ? 72 : -72)} y={y2 + 12} s={34} w={900} a={x2 > x ? 'start' : 'end'}>{txt}</T>
    {sub && <T x={x2 + (x2 > x ? 72 : -72)} y={y2 + 46} s={22} mono a={x2 > x ? 'start' : 'end'} cor="#b8c2cc">{sub}</T>}
  </g>
);
const Contador: React.FC<{ x: number; y: number; v: string; rot: string; op: number; cor?: string; s?: number; a?: 'start' | 'middle' | 'end' }> = ({ x, y, v, rot, op, cor = C.texto, s = 120, a = 'start' }) => op <= 0 ? null : (
  <g opacity={op}><T x={x} y={y} s={s} w={900} a={a} cor={cor}>{v}</T><T x={x} y={y + s * 0.42} s={26} mono a={a} cor="#b8c2cc">{rot}</T></g>
);
// órbita de estúdio
const orbita = (g: number, a0: number, r: number, h: number, alvo: V3 = [0, 2.2, 0], vel = 0.003, fov = 30): [V3, V3, number] => [[Math.cos(a0 + g * vel) * r, h, Math.sin(a0 + g * vel) * r], alvo, fov];
// pitch (nariz para baixo = negativo) e rolagem: rotação do avião em [x=rolagem, y, z=arfagem]
const atitude = (pitch: number, roll: number): V3 => [roll, 0, pitch];

// ---------- mapa dos destroços (vista de cima, ilustrativo) ----------
const MI = 150; // px por milha
const Destrocos: React.FC<{ g: number; ini: number; cx?: number; cy?: number; op?: number; vento?: number; spread?: number }> = ({ g, ini, cx = 760, cy = 600, op = 1, vento = 0, spread = 0 }) => {
  const pecas: [number, number][] = [[1.3, -0.18], [2.6, 0.12], [3.8, -0.05]];
  return (
    <g opacity={op}>
      {[1, 2, 3, 4].map((r, i) => <g key={r} opacity={L(g, [ini + i * 4, ini + i * 4 + 10], [0, 1])}>
        <circle cx={cx} cy={cy} r={r * MI} fill="none" stroke="rgba(160,180,200,.25)" strokeWidth={2} strokeDasharray="6 10" />
        <T x={cx + r * MI * 0.707 + 8} y={cy - r * MI * 0.707} s={22} mono cor="#8b97a3">{r} MI</T>
      </g>)}
      <g transform={`translate(${cx},${cy})`} opacity={pop(g, ini)}>
        <line x1={-22} y1={-22} x2={22} y2={22} stroke={C.vermelho} strokeWidth={8} /><line x1={22} y1={-22} x2={-22} y2={22} stroke={C.vermelho} strokeWidth={8} />
        <T x={0} y={62} s={26} mono a="middle" cor={C.vermelho}>IMPACT SITE</T>
      </g>
      {pecas.map(([d, a], i) => {
        const o = pop(g, ini + 24 + i * 10); const px = cx + Math.cos(Math.PI + a) * d * MI * -1, py = cy + Math.sin(a) * d * MI;
        return <g key={i} opacity={o} transform={`translate(${px},${py}) scale(${0.6 + 0.4 * o}) rotate(${i * 40 - 20})`}>
          <path d="M-26,-8 L22,-14 L28,6 L-20,12 Z" fill={C.vermelho} stroke="#fff" strokeWidth={2} />
          <circle r={34} fill="none" stroke={C.vermelho} strokeWidth={2} opacity={0.5} />
        </g>;
      })}
      <g opacity={L(g, [ini + 60, ini + 72], [0, 1])}>
        <line x1={cx + 1.3 * MI} y1={cy + 150} x2={cx + 3.8 * MI} y2={cy + 150} stroke={AM} strokeWidth={4} />
        {[1.3, 3.8].map((d) => <line key={d} x1={cx + d * MI} y1={cy + 136} x2={cx + d * MI} y2={cy + 164} stroke={AM} strokeWidth={4} />)}
        <T x={cx + 2.55 * MI} y={cy + 200} s={30} w={900} a="middle" cor={AM}>1.3 – 3.8 MILES</T>
      </g>
      {spread > 0 && <g opacity={spread}><T x={cx + 2.55 * MI} y={cy - 150} s={44} w={900} a="middle" cor={C.laranja}>2.5 MILES OF SPREAD</T></g>}
      {vento > 0 && <g opacity={vento}>{[0, 1, 2].map((i) => <Seta key={i} x1={cx - 300 + i * 30} y1={cy - 300 + i * 70} x2={cx - 60 + i * 30} y2={cy - 300 + i * 70} cor="#6cc0ff" w={5} />)}<T x={cx - 300} y={cy - 340} s={26} mono cor="#6cc0ff">WIND</T></g>}
      <text x={cx} y={cy + 270} textAnchor="middle" fill="#8b97a3" fontFamily={MONO} fontSize={18} letterSpacing={3}>PIECE POSITIONS ILLUSTRATIVE · DISTANCES PER NTSB</text>
    </g>
  );
};

// ---------- 1. gancho ----------
const S1: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('gancho', i, p);
  if (g < ts[1]) {
    return (<AbsoluteFill>
      <Mundo amb="estudio" cam={orbita(g, 0.55, 24, 3.4, [0, 2.0, 0], 0.006)} bloom={0.8} />
      <Fx><Rot x={110} y={140} txt="LEARJET 60" sub="MIDSIZE BUSINESS JET · T-TAIL" op={pop(g, 4)} tam={52} /><Ilu /></Fx>
    </AbsoluteFill>);
  }
  if (g < ts[2]) {
    const k = g - ts[1], P = ts[2] - ts[1];
    const p = L(k, [0, P], [0, 1], lin);
    const pitch = -0.15 - 0.75 * sm(cl(p * 1.3));
    const tAlt = L(g, [m(1, 'fell'), ts[2] - 6], [0, 27000], lin);
    return (<AbsoluteFill>
      <Mundo amb="ceu" cam={[[-22 + p * 6, 6 - p * 14, 26], [0, -p * 10, 0], 34]} av={{ p: [0, -p * 14, 0], r: atitude(pitch, -0.35 * p) }} />
      <Fx>
        <T x={110} y={150} s={44} w={900} op={pop(g, ts[1] + 2)}>NOVEMBER 1, 2026 · <tspan fill={C.laranja}>FLORIDA</tspan></T>
        <Contador x={1812} y={420} a="end" v={`−${fmt(tAlt)} FT`} rot="ALTITUDE LOST" op={L(g, [m(1, 'fell'), m(1, 'fell') + 8], [0, 1])} cor={C.vermelho} s={110} />
        <Contador x={1812} y={640} a="end" v="≈ 1 MIN" rot="FLIGHT TRACKING DATA" op={L(g, [m(1, 'one minute'), m(1, 'one minute') + 8], [0, 1])} cor={AM} s={90} />
        <Ilu />
      </Fx>
    </AbsoluteFill>);
  }
  if (g < ts[4]) {
    return (<AbsoluteFill style={{ background: '#060a10' }}>
      <Fx>
        {Array.from({ length: 24 }, (_, i) => <line key={'v' + i} x1={i * 80} y1={0} x2={i * 80} y2={1080} stroke="rgba(120,150,180,.06)" />)}
        {Array.from({ length: 14 }, (_, i) => <line key={'h' + i} x1={0} y1={i * 80} x2={1920} y2={i * 80} stroke="rgba(120,150,180,.06)" />)}
        <Destrocos g={g - ts[2]} ini={0} cx={640} cy={540} />
        <T x={1812} y={200} s={72} w={900} a="end" op={pop(g, m(2, 'four miles'))}>TAIL PIECE</T>
        <T x={1812} y={290} s={72} w={900} a="end" cor={C.vermelho} op={pop(g, m(2, 'four miles') + 6)}>3.8 MI AWAY</T>
        <T x={1812} y={420} s={40} w={800} a="end" op={pop(g, ts[3] + 4)}>NOT AN ACCIDENT</T>
        <T x={1812} y={470} s={40} w={800} a="end" cor={AM} op={pop(g, ts[3] + 14)}>OF THE CRASH</T>
        <Fonte txt="NTSB BRIEFING, NOV 3, 2026" />
      </Fx>
    </AbsoluteFill>);
  }
  const k = g - ts[4];
  return (<AbsoluteFill>
    <Mundo amb="estudio" cam={[[-14 - k * 0.02, 6.5, -10], [-7.2, 4.4, -1.2], 30]} av={{ destaque: { elevEsq: pop(g, ts[4]) }, solta: L(k, [12, D - ts[4]], [0, 0.32]) }} bloom={0.9} />
    <Fx><Carimbo g={g} ini={ts[4] + 6} txt="BREAKING UP IN THE AIR" x={960} y={180} tam={58} /><Ilu /></Fx>
  </AbsoluteFill>);
};

// ---------- 2. aposta ----------
const S2: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('aposta', i, p);
  return (<AbsoluteFill>
    <Mundo amb="estudio" cam={orbita(g, 2.3, 27, 4.2, [0, 2.0, 0], 0.003)} />
    <Escuro k={0.62} lado="e" />
    <Fx>
      <g opacity={janela(g, 0, ts[1] + 4)}><T x={110} y={420} s={80} w={900}>9 PEOPLE</T><T x={110} y={490} s={36} mono cor="#b8c2cc">GREENACRES, FLORIDA</T></g>
      <Painel x={110} y={330} w={780} h={230} op={janela(g, ts[1], ts[3])}>
        <T x={150} y={410} s={44} w={900}>PROBABLE CAUSE</T>
        <T x={150} y={480} s={52} w={900} cor={AM}>NOT YET NAMED</T>
        <T x={150} y={530} s={24} mono cor="#b8c2cc" op={L(g, [m(1, 'year or two'), m(1, 'year or two') + 10], [0, 1])}>FINAL REPORT: TYPICALLY 12–24 MONTHS</T>
      </Painel>
      <g opacity={janela(g, ts[3], D)}><T x={110} y={400} s={64} w={900}>NO RANDOM FAILURES.</T><T x={110} y={480} s={64} w={900} cor={C.laranja}>ONLY PHYSICS.</T></g>
      <g opacity={L(g, [ts[4], ts[4] + 10], [0, 1])}>{['TAIL', 'SPEED', 'ICE', 'LOADS', 'DEBRIS'].map((x, i) => <g key={x} opacity={pop(g, ts[4] + 6 + i * 5)}><rect x={110 + i * 150} y={560} width={136} height={56} rx={10} fill="rgba(13,20,28,.9)" stroke={C.laranja} strokeWidth={2} /><T x={178 + i * 150} y={598} s={22} mono a="middle">{x}</T></g>)}</g>
      <Fonte txt="NTSB" />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 3. rota ----------
const S3: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('rota', i, p);
  const t = g / 30;
  const tremor = g >= ts[2] ? Math.sin(g * 1.7) * 0.02 + Math.sin(g * 0.9) * 0.015 : 0;
  const p = L(g, [ts[1], ts[2] + 20], [0, 0.72]);
  return (<AbsoluteFill>
    <Mundo amb="ceu" tempo={L(g, [ts[2], ts[2] + 30], [0, 0.7])} cam={[[16 - t * 0.3, 3 + tremor * 20, 22], [0, 0, 0], 32]} av={{ p: [0, tremor * 6, 0], r: atitude(tremor, tremor * 2), destaque: { gelo: L(g, [m(2, 'clear ice'), m(2, 'clear ice') + 20], [0, 1]) } }} />
    <Escuro k={0.5} lado="e" />
    <Fx>
      <g opacity={L(g, [ts[1], ts[1] + 10], [0, 1])}>
        <line x1={160} y1={240} x2={860} y2={240} stroke="rgba(255,255,255,.3)" strokeWidth={4} />
        <line x1={160} y1={240} x2={160 + 700 * p} y2={240} stroke={C.laranja} strokeWidth={6} />
        {[[160, 'AUSTIN, TX'], [700, 'FLORIDA'], [860, 'BAHAMAS']].map(([x, n]) => <g key={n as string}><circle cx={x as number} cy={240} r={10} fill="#fff" /><T x={x as number} y={200} s={24} mono a="middle">{n}</T></g>)}
        <path d={`M${160 + 700 * p},226 l18,14 l-18,14 z`} fill={C.laranja} />
      </g>
      <Painel x={110} y={330} w={720} h={250} op={L(g, [ts[2], ts[2] + 10], [0, 1])}>
        <T x={140} y={385} s={26} mono cor="#b8c2cc">CREW REPORT · ~2 H INTO FLIGHT</T>
        <T x={140} y={450} s={46} w={900} cor="#bfe9ff" op={L(g, [m(2, 'clear ice'), m(2, 'clear ice') + 8], [0, 1])}>LIGHT CLEAR ICE</T>
        <T x={140} y={515} s={46} w={900} cor={AM} op={L(g, [m(2, 'moderate'), m(2, 'moderate') + 8], [0, 1])}>MODERATE TURBULENCE</T>
        <T x={140} y={560} s={24} mono cor="#b8c2cc" op={L(g, [ts[3], ts[3] + 8], [0, 1])}>REQUEST: CLIMB TO SMOOTHER AIR</T>
      </Painel>
      <Carimbo g={g} ini={ts[4] + 4} txt="MAYDAY" x={480} y={720} tam={84} />
      <Fonte txt="NTSB BRIEFING, NOV 2, 2026" />
      <Ilu />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 4. profundor ----------
const S4: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('profundor', i, p);
  const k = g / 30;
  const elev = g >= ts[4] && g < ts[5] ? (g < m(4, 'Tilt it down') ? 0.35 : -0.3) * sm(cl(((g - ts[4]) % 60) / 20)) : 0;
  const pitch = elev * 0.25;
  const camT: [V3, V3, number] = g < ts[1] ? [[-6, 3.5, -9], [-7.6, 3.4, -1.5], 26] : g < ts[3] ? [[14, 4, 20], [-3, 2.6, 0], 32] : [[-17 + k * 0.05, 7.2, -8], [-7.6, 5.0, 0], 30];
  return (<AbsoluteFill>
    <Mundo amb="estudio" cam={camT} av={{ r: atitude(pitch, 0), elev, destaque: { elevEsq: g >= ts[3] ? 1 : pop(g, 6), elevDir: g >= ts[3] ? 1 : 0, estab: g >= ts[1] && g < ts[3] ? 0.5 : 0 } }} bloom={0.8} />
    <Fx>
      {g < ts[1] && <Rot x={110} y={140} txt="THE ELEVATOR" sub="FOUND MILES FROM THE CRASH" op={pop(g, 4)} tam={52} />}
      {g >= ts[1] && g < ts[3] && <g>
        <Guia x={600} y={330} x2={720} y2={200} txt="T-TAIL" sub="STABILIZER ON TOP OF THE FIN" op={pop(g, ts[1] + 4)} />
        <g opacity={L(g, [ts[2], ts[2] + 10], [0, 1])}><Seta x1={600} y1={330} x2={600} y2={470} cor={C.vermelho} w={8} /><T x={630} y={440} s={34} w={900} cor={C.vermelho}>TAIL PUSHES DOWN</T>
          <Seta x1={1500} y1={560} x2={1500} y2={400} cor={C.verde} w={8} /><T x={1530} y={460} s={34} w={900} cor={C.verde}>NOSE HELD UP</T></g>
      </g>}
      {g >= ts[3] && <g>
        <Rot x={110} y={140} txt="ELEVATOR = HINGED BACK EDGE" op={pop(g, ts[3] + 2)} tam={40} />
        <T x={110} y={230} s={60} w={900} cor={C.verde} op={janela(g, m(4, 'Tilt it up'), m(4, 'Tilt it down'))}>UP ↑ NOSE RISES</T>
        <T x={110} y={230} s={60} w={900} cor={C.vermelho} op={janela(g, m(4, 'Tilt it down'), ts[5])}>DOWN ↓ NOSE DROPS</T>
        <T x={110} y={230} s={52} w={900} op={janela(g, ts[5], ts[6])}>THE ONLY WAY TO <tspan fill={C.laranja}>PULL THE NOSE UP</tspan></T>
        <Painel x={110} y={760} w={1180} h={110} op={L(g, [ts[6], ts[6] + 10], [0, 1])}><T x={140} y={828} s={34} w={800}>"WITHOUT IT INTACT, THEY COULD NOT PULL OUT" <tspan fill="#b8c2cc" fontSize={24}>— NTSB, PARAPHRASED</tspan></T></Painel>
      </g>}
      <Ilu />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 5. virada 1 ----------
const S5: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('virada1', i, p);
  const a = L(g, [ts[3], ts[3] + 12], [0, 1]), b = L(g, [m(3, 'Or did'), m(3, 'Or did') + 12], [0, 1]);
  return (<AbsoluteFill>
    <Mundo amb="estudio" cam={orbita(g, 3.6, 22, 7, [-5, 3, 0], 0.004)} av={{ destaque: { elevEsq: 1 }, solta: 0.15 }} />
    <Escuro k={0.55} />
    <Fx>
      <T x={960} y={200} s={84} w={900} a="middle" op={pop(g, 2)} cor={AM}>BUT…</T>
      <g opacity={janela(g, ts[1], ts[3])}><T x={960} y={420} s={60} w={900} a="middle">SEPARATED IN FLIGHT: <tspan fill={C.verde}>PROVEN</tspan></T><T x={960} y={510} s={60} w={900} a="middle" op={L(g, [ts[2], ts[2] + 10], [0, 1])}>FIRST TO FAIL: <tspan fill={C.vermelho}>NOT PROVEN</tspan></T></g>
      <g opacity={a * L(g, [D - 10, D], [1, 0])}>
        <Painel x={200} y={380} w={680} h={300}><T x={540} y={470} s={34} mono a="middle" cor="#b8c2cc">OPTION A</T><T x={540} y={560} s={52} w={900} a="middle" cor={C.vermelho}>TAIL FAILS</T><T x={540} y={630} s={44} w={900} a="middle">→ DIVE</T></Painel>
      </g>
      <g opacity={b * L(g, [D - 10, D], [1, 0])}>
        <Painel x={1040} y={380} w={680} h={300}><T x={1380} y={470} s={34} mono a="middle" cor="#b8c2cc">OPTION B</T><T x={1380} y={560} s={52} w={900} a="middle" cor={C.vermelho}>DIVE</T><T x={1380} y={630} s={44} w={900} a="middle">→ TAIL TORN OFF</T></Painel>
      </g>
      <T x={960} y={800} s={110} w={900} a="middle" cor={C.laranja} op={L(g, [ts[4], ts[4] + 10], [0, 1])}>?</T>
      <Ilu />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 6. coffin corner ----------
const S6: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('corner', i, p);
  // gráfico: x = velocidade (esq→dir), y = altitude (baixo→cima). Ilustrativo.
  const X0 = 300, X1 = 1500, Y0 = 900, Y1 = 220;
  const ya = (ft: number) => Y0 - (ft - 20000) / 30000 * (Y0 - Y1);
  const stall = (ft: number) => X0 + 120 + Math.pow((ft - 20000) / 30000, 2.2) * 620;
  const mach = (ft: number) => X1 - 60 - Math.pow((ft - 20000) / 30000, 1.6) * 520;
  const pts = (f: (h: number) => number, ate: number) => Array.from({ length: 41 }, (_, i) => 20000 + i * (ate - 20000) / 40).map((h) => `${f(h)},${ya(h)}`).join(' ');
  const pS = L(g, [ts[1], ts[1] + 25], [20000, 47500]), pM = L(g, [ts[2], ts[2] + 25], [20000, 47500]);
  const fl = 41000;
  return (<AbsoluteFill style={{ background: '#060a10' }}>
    <Fx>
      <T x={110} y={130} s={56} w={900} op={pop(g, 2)}>THIN AIR = <tspan fill={C.laranja}>NARROW LIMITS</tspan></T>
      <line x1={X0} y1={Y0} x2={X1 + 60} y2={Y0} stroke="#8b97a3" strokeWidth={3} /><line x1={X0} y1={Y0} x2={X0} y2={Y1 - 40} stroke="#8b97a3" strokeWidth={3} />
      <T x={X1 + 60} y={Y0 + 50} s={24} mono a="end" cor="#8b97a3">SPEED →</T><T x={X0 - 20} y={Y1 - 50} s={24} mono a="end" cor="#8b97a3">ALTITUDE ↑</T>
      {[25000, 30000, 35000, 40000, 45000].map((h) => <T key={h} x={X0 - 16} y={ya(h) + 8} s={20} mono a="end" cor="#6b7783">{h / 1000}K</T>)}
      {pS > 20000 && <polyline points={pts(stall, pS)} fill="none" stroke={C.vermelho} strokeWidth={7} />}
      {pM > 20000 && <polyline points={pts(mach, pM)} fill="none" stroke={AM} strokeWidth={7} />}
      <T x={stall(28000) + 20} y={ya(28000)} s={30} w={900} cor={C.vermelho} op={L(g, [ts[1] + 10, ts[1] + 20], [0, 1])}>TOO SLOW: STALL</T>
      <T x={mach(25000) + 24} y={ya(25000)} s={30} w={900} cor={AM} op={L(g, [ts[2] + 10, ts[2] + 20], [0, 1])}>TOO FAST: SHOCK WAVES</T>
      <g opacity={L(g, [ts[3], ts[3] + 12], [0, 1])}>
        <polygon points={`${stall(44000)},${ya(44000)} ${mach(44000)},${ya(44000)} ${(stall(47500) + mach(47500)) / 2},${ya(47500)}`} fill="rgba(255,138,42,.35)" stroke={C.laranja} strokeWidth={3} />
        <T x={(stall(47000) + mach(47000)) / 2} y={ya(47500) - 24} s={40} w={900} a="middle" cor={C.laranja}>COFFIN CORNER</T>
      </g>
      <g opacity={L(g, [ts[4], ts[4] + 10], [0, 1])}>
        <line x1={X0} y1={ya(fl)} x2={X1 + 40} y2={ya(fl)} stroke="#6cc0ff" strokeWidth={2} strokeDasharray="8 8" />
        <T x={stall(fl) - 24} y={ya(fl) - 14} s={22} mono a="end" cor="#6cc0ff">41,000 FT · SPEED OF SOUND ≈ 570 KT</T>
      </g>
      <g opacity={L(g, [ts[5], ts[5] + 10], [0, 1])}>
        <line x1={stall(fl)} y1={ya(fl) + 30} x2={mach(fl)} y2={ya(fl) + 30} stroke="#fff" strokeWidth={3} />
        <T x={(stall(fl) + mach(fl)) / 2} y={ya(fl) + 70} s={28} mono a="middle">THE SAFE BAND</T>
      </g>
      <Painel x={1240} y={180} w={640} h={300} op={L(g, [ts[6], ts[6] + 10], [0, 1])}>
        <T x={1270} y={240} s={26} mono cor="#b8c2cc">LEARJET 60 · MAX MACH (MMO)</T>
        <T x={1270} y={320} s={64} w={900} op={L(g, [ts[8], ts[8] + 10], [0, 1])}>0.81 <tspan fill={C.vermelho}>→ 0.78</tspan></T>
        <T x={1270} y={370} s={26} mono op={L(g, [ts[8], ts[8] + 10], [0, 1])}>FL370–FL430 · BUFFET MARGIN</T>
        <T x={1270} y={440} s={26} mono cor={AM} op={L(g, [ts[7], ts[7] + 10], [0, 1])}>WING SHAPE ROOTS: LEARJET 23 (1960s)</T>
      </Painel>
      <Fonte txt="AVIATION WEEK" op={L(g, [ts[7], ts[7] + 10], [0, 1])} />
      <Ilu txt="CHART ILLUSTRATIVE · NOT TO SCALE" />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 7. turbulência e gelo ----------
const S7: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('turbulencia', i, p);
  const t = g / 30;
  const tr = Math.sin(g * 1.3) * 0.03 + Math.sin(g * 0.71) * 0.025 + Math.sin(g * 2.9) * 0.01;
  const largo = g < m(3, 'In a narrow') ? 1 : L(g, [m(3, 'In a narrow'), m(3, 'In a narrow') + 20], [1, 0.32]);
  const agulha = Math.sin(g * 0.18) * 0.8 + Math.sin(g * 0.47) * 0.35;
  const cx = 1340, w = 900 * largo;
  const gelo = g >= ts[4];
  return (<AbsoluteFill>
    <Mundo amb="ceu" tempo={0.75} cam={gelo ? [[7.5, 0.4, 7.5], [0.2, -0.45, 3.6], 30] : [[14 - t * 0.2, 2.6 + tr * 30, 18], [0, 0, 0], 32]} av={{ p: [0, tr * 8, 0], r: atitude(tr, tr * 3), destaque: { gelo: gelo ? L(g, [ts[4], ts[4] + 30], [0.3, 1]) : 0.4 } }} />
    {!gelo && <Escuro k={0.45} lado="d" />}
    <Fx>
      {!gelo && <g>
        <T x={1812} y={150} s={56} w={900} a="end" op={pop(g, 2)}>+ <tspan fill={AM}>TURBULENCE</tspan></T>
        <T x={1812} y={210} s={28} mono a="end" cor="#b8c2cc" op={L(g, [ts[1], ts[1] + 10], [0, 1])}>"MODERATE": DEFINITE STRAIN AGAINST SEAT BELTS</T>
        <g opacity={L(g, [ts[2], ts[2] + 10], [0, 1])}>
          <rect x={cx - 450} y={520} width={900} height={70} fill="rgba(13,20,28,.85)" />
          <rect x={cx - 450} y={520} width={(900 - w) / 2} height={70} fill="rgba(255,77,77,.6)" /><rect x={cx + w / 2} y={520} width={(900 - w) / 2} height={70} fill="rgba(255,210,63,.6)" />
          <T x={cx - 440} y={630} s={24} mono cor={C.vermelho}>STALL</T><T x={cx + 440} y={630} s={24} mono a="end" cor={AM}>MACH LIMIT</T>
          <line x1={cx + agulha * w * 0.5} y1={500} x2={cx + agulha * w * 0.5} y2={610} stroke="#fff" strokeWidth={6} />
          <T x={cx} y={480} s={34} w={900} a="middle" op={L(g, [ts[3], ts[3] + 10], [0, 1])} cor={C.laranja}>{largo < 0.6 ? 'NARROW BAND: GUSTS REACH THE EDGES' : 'WIDE BAND: GUSTS DON\'T MATTER'}</T>
        </g>
      </g>}
      {gelo && <g>
        <Guia x={760} y={560} x2={600} y2={300} txt="CLEAR ICE" sub="CHANGES THE SHAPE THAT MAKES LIFT" op={pop(g, ts[4] + 6)} cor="#bfe9ff" />
        <Painel x={1100} y={760} w={720} h={110} op={L(g, [ts[6], ts[6] + 10], [0, 1])}><T x={1130} y={828} s={30} w={800}>NTSB: WEATHER IS <tspan fill={AM}>"A MAJOR FOCUS"</tspan></T></Painel>
      </g>}
      <Ilu />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 8. Mach tuck ----------
const S8: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('tuck', i, p);
  const choque = L(g, [ts[1], ts[2] + 30], [0.45, 0.82]);
  const cl_ = L(g, [ts[2], ts[3]], [0.36, 0.62]);
  const tuck = L(g, [ts[3], ts[6]], [0, 0.55]);
  const trim = L(g, [ts[6], ts[6] + 40], [0, 1]);
  const pitch = -tuck + trim * 0.4;
  // perfil grande à esquerda
  const ox = 180, oy = 600, cw = 900;
  const perfil = Array.from({ length: 61 }, (_, i) => { const x = i / 60; const yv = 5 * 0.12 * (0.2969 * Math.sqrt(x) - 0.126 * x - 0.3516 * x * x + 0.2843 * x ** 3 - 0.1036 * x ** 4); return [x, yv]; });
  const d = 'M' + perfil.map(([x, y]) => `${ox + x * cw},${oy - y * cw}`).join(' L') + ' L' + [...perfil].reverse().map(([x, y]) => `${ox + x * cw},${oy + y * cw * 0.6}`).join(' L') + 'Z';
  return (<AbsoluteFill>
    <Mundo amb="ceu" cam={[[-10, 4, 44], [-12, -2, 0], 30]} av={{ p: [0, -tuck * 6, 0], r: atitude(pitch, 0) }} />
    <Escuro k={0.7} lado="e" />
    <Fx>
      <Rot x={110} y={140} txt="MACH TUCK" sub="THE NOSE DROPS ON ITS OWN" op={pop(g, 4)} tam={52} />
      <g opacity={L(g, [ts[1], ts[1] + 10], [0, 1])}>
        <path d={d} fill="#d9dee3" stroke="#fff" strokeWidth={2} />
        <line x1={ox + choque * cw} y1={oy - 90} x2={ox + choque * cw} y2={oy - 330} stroke={AM} strokeWidth={6} />
        <T x={ox + choque * cw} y={oy - 350} s={28} w={900} a="middle" cor={AM}>SHOCK WAVE</T>
        <g opacity={L(g, [ts[2], ts[2] + 10], [0, 1])}><Seta x1={ox + cl_ * cw} y1={oy + 120} x2={ox + cl_ * cw} y2={oy - 60} cor={C.verde} w={9} /><T x={ox + cl_ * cw} y={oy + 165} s={28} w={900} a="middle" cor={C.verde}>CENTER OF LIFT</T></g>
        <g opacity={L(g, [ts[3], ts[3] + 10], [0, 1])}><path d={`M${ox + 0.4 * cw - 18},${oy + 60} l18,-30 l18,30 z`} fill={C.laranja} /><T x={ox + 0.4 * cw} y={oy + 230} s={24} mono a="middle" cor={C.laranja}>BALANCE POINT</T></g>
      </g>
      <T x={110} y={930} s={52} w={900} op={L(g, [ts[5], ts[5] + 10], [0, 1])}>NOSE DOWN → <tspan fill={AM}>FASTER</tspan> → <tspan fill={C.vermelho}>MORE TUCK</tspan></T>
      <Painel x={1240} y={180} w={580} h={150} op={L(g, [ts[6], ts[6] + 10], [0, 1])}><T x={1270} y={240} s={40} w={900} cor={C.verde}>MACH TRIM</T><T x={1270} y={290} s={24} mono>AUTO NOSE-UP TRIM AS SPEED BUILDS</T></Painel>
      <T x={1812} y={420} s={32} w={800} a="end" cor="#b8c2cc" op={L(g, [ts[7], ts[7] + 10], [0, 1])}>ON THIS FLIGHT? <tspan fill={AM}>NOT YET KNOWN</tspan></T>
      <Ilu txt="ILLUSTRATION · NOT TO SCALE" />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 9. números ----------
const S9: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('numeros', i, p);
  const t = g / 30;
  let vs = 0;
  if (g >= ts[1]) vs = 10000; if (g >= ts[2]) vs = 20000; if (g >= ts[3]) vs = 22000;
  const vsA = g < ts[1] ? 0 : L(g, [ts[1], ts[1] + 15, ts[2], ts[2] + 15, ts[3], ts[3] + 15], [0, 10000, 10000, 20000, 20000, 22000]);
  const pitch = -0.2 - vsA / 22000 * 0.75, roll = g >= ts[3] ? -L(g, [ts[3], ts[3] + 20], [0, 1.05]) : -0.2;
  return (<AbsoluteFill>
    <Mundo amb="ceu" cam={[[-20 + t * 0.2, 10, 24], [0, -4, 0], 34]} av={{ p: [0, -t * 0.6, 0], r: atitude(pitch, roll) }} />
    <Escuro k={0.5} lado="d" />
    <Fx>
      <T x={1812} y={150} s={30} mono a="end" cor="#b8c2cc" op={pop(g, 2)}>CREW-REPORTED DESCENT RATES</T>
      {[[1, 10000, '#fff'], [2, 20000, AM], [3, 22000, C.vermelho]].map(([i, v, c]) => <g key={i as number} opacity={L(g, [ts[i as number], ts[i as number] + 8], [0, 1])}>
        <T x={1812} y={220 + (i as number) * 110} s={84} w={900} a="end" cor={c as string}>{fmt(v as number)} <tspan fontSize={36}>FT/MIN</tspan></T>
      </g>)}
      <T x={1812} y={630} s={34} w={800} a="end" cor={AM} op={L(g, [m(2, 'overspeed'), m(2, 'overspeed') + 8], [0, 1])}>+ OVERSPEED</T>
      <T x={1812} y={680} s={34} w={800} a="end" cor={C.vermelho} op={L(g, [m(3, 'sixty degree'), m(3, 'sixty degree') + 8], [0, 1])}>+ 60° BANK</T>
      <Painel x={110} y={700} w={860} h={180} op={L(g, [ts[4], ts[4] + 10], [0, 1]) * L(g, [ts[6] - 6, ts[6] + 4], [1, 0])}><T x={140} y={790} s={64} w={900}>≈ 250 MPH</T><T x={140} y={845} s={30} mono cor="#b8c2cc">STRAIGHT DOWN · VERTICAL ONLY</T></Painel>
      <Painel x={110} y={700} w={860} h={180} op={L(g, [ts[6], ts[6] + 10], [0, 1])}><T x={140} y={790} s={56} w={900}>27,000 FT / ~1 MIN</T><T x={140} y={845} s={30} mono cor={AM}>≈ 300 MPH AVERAGE, STRAIGHT DOWN</T></Painel>
      <Fonte txt="NTSB · ATC AUDIO · FLIGHT TRACKING" />
      <Ilu />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 10. inclinação ----------
const S10: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('banco', i, p);
  const phi = g < ts[2] ? L(g, [ts[1], ts[1] + 30], [0, 0.35]) : L(g, [ts[2], ts[2] + 30], [0.35, Math.PI / 3]);
  const nivel = g >= ts[5] ? L(g, [m(5, 'roll the wings'), m(5, 'roll the wings') + 40], [Math.PI / 3, 0]) : phi;
  const a = nivel;
  const cx = 960, cy = 470, Lv = 300;
  // vetor sustentação perpendicular à asa (tela: rolagem para a direita do avião → asa direita desce)
  const lx = cx - Math.sin(a) * Lv, ly = cy - Math.cos(a) * Lv;
  return (<AbsoluteFill>
    <Mundo amb="estudio" cam={[[30, 2.2, 0.01], [0, 2.2, 0], 26]} av={{ r: [a, 0, 0] }} />
    <Fx>
      <Rot x={110} y={140} txt={`BANK ${Math.round(a * 180 / Math.PI)}°`} op={pop(g, 2)} tam={52} />
      <g opacity={L(g, [ts[1], ts[1] + 10], [0, 1])}><Seta x1={cx} y1={cy} x2={lx} y2={ly} cor={C.verde} w={10} /><T x={lx - 20} y={ly - 10} s={32} w={900} a="end" cor={C.verde}>LIFT</T></g>
      <g opacity={L(g, [ts[2] + 20, ts[2] + 30], [0, 1])}>
        <line x1={cx} y1={cy} x2={cx} y2={cy - Math.cos(a) * Lv} stroke="#fff" strokeWidth={6} strokeDasharray="12 8" />
        <T x={cx + 20} y={cy - Math.cos(a) * Lv - 20} s={32} w={900}>UP: {Math.round(Math.cos(a) * 100)}%</T>
      </g>
      <T x={1812} y={300} s={96} w={900} a="end" cor={AM} op={L(g, [ts[3], ts[3] + 10], [0, 1])}>2 G</T>
      <T x={1812} y={350} s={26} mono a="end" cor="#b8c2cc" op={L(g, [ts[3], ts[3] + 10], [0, 1])}>1 / COS 60° = 2 · TO HOLD ALTITUDE</T>
      <Painel x={1160} y={640} w={660} h={180} op={L(g, [ts[4], ts[4] + 10], [0, 1])}><T x={1190} y={710} s={36} w={900} cor={C.vermelho}>PULL → TIGHTER TURN</T><T x={1190} y={770} s={30} mono op={L(g, [ts[5], ts[5] + 10], [0, 1])}>1) ROLL LEVEL  2) THEN PULL</T></Painel>
      <Ilu />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 11. cargas ----------
const S11: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('carga', i, p);
  const b1 = L(g, [ts[1], ts[1] + 20], [0, 1]), b2 = L(g, [ts[2], ts[2] + 30], [0, 1]);
  const bx = 220, by = 820, H = 120;
  return (<AbsoluteFill>
    <Mundo amb="estudio" cam={orbita(g, 4.1, 23, 5, [-2, 2.4, 0], 0.003)} av={{ destaque: { cauda: L(g, [ts[6], ts[6] + 15], [0, 0.8]), estab: L(g, [ts[6], ts[6] + 15], [0, 0.8]) } }} />
    <Escuro k={0.6} lado="e" />
    <Fx>
      <T x={110} y={150} s={56} w={900} op={pop(g, 2)}>AIR FORCE ∝ <tspan fill={C.laranja}>SPEED²</tspan></T>
      <g opacity={b1}>
        <rect x={bx} y={by - H * b1} width={120} height={H * b1} fill="#8b97a3" /><T x={bx + 60} y={by + 44} s={28} mono a="middle">1× SPEED</T><T x={bx + 60} y={by - H - 16} s={34} w={900} a="middle">1×</T>
        <rect x={bx + 260} y={by - 4 * H * b2} width={120} height={4 * H * b2} fill={C.vermelho} /><T x={bx + 320} y={by + 44} s={28} mono a="middle" op={b2}>2× SPEED</T><T x={bx + 320} y={by - 4 * H * b2 - 16} s={40} w={900} a="middle" cor={C.vermelho} op={b2}>4× FORCE</T>
      </g>
      <Painel x={110} y={880} w={940} h={110} op={L(g, [ts[4], ts[4] + 10], [0, 1])}><T x={140} y={948} s={32} w={900}>TOO GENTLE: <tspan fill={C.vermelho}>GROUND</tspan> · TOO HARD: <tspan fill={C.vermelho}>STRUCTURE</tspan></T></Painel>
      <g opacity={L(g, [ts[5], ts[5] + 10], [0, 1]) * L(g, [ts[6] - 6, ts[6] + 4], [1, 0.25])}>
        <T x={1812} y={260} s={30} mono a="end" cor="#b8c2cc">TRANSPORT-CATEGORY DESIGN</T>
        <T x={1812} y={360} s={96} w={900} a="end">2.5 G</T><T x={1812} y={410} s={28} mono a="end">LIMIT LOAD</T>
        <T x={1812} y={500} s={56} w={900} a="end" cor={AM}>+50% MARGIN</T><T x={1812} y={545} s={28} mono a="end">ULTIMATE: 3.75 G</T>
      </g>
      <T x={1812} y={760} s={44} w={900} a="end" cor={C.vermelho} op={L(g, [ts[6], ts[6] + 10], [0, 1])}>THE TAIL CARRIES A BIG SHARE</T>
      <Fonte txt="14 CFR PART 25" op={L(g, [ts[5], ts[5] + 10], [0, 1])} />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 12. flutter ----------
const S12: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('flutter', i, p);
  const ini = ts[3], cresce = g >= ini ? Math.min(0.5, 0.012 * Math.exp((g - ini) / 55)) : 0;
  const fl = Math.sin(g * 1.4) * (g >= ts[2] && g < ini ? 0.04 : cresce);
  const ox = 1100, oy = 740, W = 720;
  const onda = Array.from({ length: 180 }, (_, i) => { const tt = i / 179; const k = g < ini ? 0.25 : Math.min(1, 0.25 * Math.exp(tt * 3 * L(g, [ini, ts[4] + 30], [0.2, 1]))); return `${ox + tt * W},${oy - Math.sin(tt * 40) * 90 * k}`; }).join(' ');
  return (<AbsoluteFill>
    <Mundo amb="estudio" cam={[[-15, 7.6, -7.5], [-7.6, 4.6, -0.8], 30]} av={{ flutter: fl, destaque: { elevEsq: L(g, [ts[1], ts[1] + 10], [0, 1]) } }} bloom={0.8} />
    <Fx>
      <Rot x={110} y={140} txt="FLUTTER" sub="WHEN AIR FEEDS A VIBRATION" op={pop(g, ts[1])} tam={56} />
      <T x={110} y={260} s={36} w={900} op={L(g, [ts[2], ts[2] + 10], [0, 1])}>EVERY STRUCTURE HAS A <tspan fill={C.laranja}>NATURAL FREQUENCY</tspan></T>
      <Painel x={ox - 30} y={oy - 170} w={W + 60} h={340} op={L(g, [ts[3], ts[3] + 10], [0, 1])}>
        <polyline points={onda} fill="none" stroke={C.vermelho} strokeWidth={5} />
        <T x={ox} y={oy - 130} s={24} mono cor="#b8c2cc">AMPLITUDE ↑ EVERY CYCLE</T>
      </Painel>
      <Painel x={110} y={760} w={760} h={120} op={L(g, [ts[5], ts[5] + 10], [0, 1])}><T x={140} y={834} s={34} w={900}>1959 · 1960: <tspan fill={C.vermelho}>2 LOCKHEED ELECTRAS</tspan></T></Painel>
      <T x={110} y={340} s={32} w={900} cor={C.verde} op={L(g, [ts[6], ts[6] + 10], [0, 1])}>CERTIFIED FLUTTER-FREE BEYOND MAX DIVE SPEED</T>
      <g opacity={L(g, [ts[7], ts[7] + 10], [0, 1])}><T x={1812} y={180} s={34} w={900} a="end" cor={AM}>PAST THAT SPEED?</T><T x={1812} y={230} s={34} w={900} a="end" cor={AM}>DAMAGED BEFORE?</T><T x={1812} y={290} s={26} mono a="end" cor="#b8c2cc">OPEN QUESTIONS</T></g>
      <Ilu />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 13. virada 2: a distância ----------
const S13: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('virada2', i, p);
  const lado = g >= ts[4] && g < ts[7];
  const k = g - ts[4];
  // vista lateral: altitude × distância
  const X0 = 200, Y0 = 860, esc = 1;
  const jet = Array.from({ length: 30 }, (_, i) => `${X0 + 80 + i * 4},${Y0 - 600 + i * 20}`).join(' ');
  const leve = (h: number, cor: string, off: number) => { const n = Math.max(2, Math.floor(L(k, [ts[5] - ts[4] + off, ts[6] - ts[4] + 60 + off], [2, 60]))); return <polyline points={Array.from({ length: n }, (_, i) => `${X0 + 120 + i * 18 * esc + Math.sin(i / 3) * 8},${Y0 - h + i * (h / 60)}`).join(' ')} fill="none" stroke={cor} strokeWidth={5} strokeDasharray="10 8" />; };
  return (<AbsoluteFill style={{ background: '#060a10' }}>
    <Fx>
      {Array.from({ length: 24 }, (_, i) => <line key={'v' + i} x1={i * 80} y1={0} x2={i * 80} y2={1080} stroke="rgba(120,150,180,.05)" />)}
      <T x={110} y={140} s={56} w={900} op={pop(g, 2)}>THE STRANGEST CLUE: <tspan fill={C.laranja}>DISTANCE</tspan></T>
      {!lado && <Destrocos g={g - ts[1]} ini={0} cx={600} cy={560} op={g < ts[4] ? 1 : L(g, [ts[7], ts[7] + 12], [0, 1])} vento={g >= ts[7] ? L(g, [ts[8], ts[8] + 12], [0, 1]) : 0} spread={g >= ts[7] ? L(g, [m(7, 'two and a half'), m(7, 'two and a half') + 12], [0, 1]) : 0} />}
      {!lado && g >= ts[3] && g < ts[4] && <T x={1812} y={560} s={60} w={900} a="end" op={pop(g, ts[3])} cor={AM}>THINK ABOUT IT.</T>}
      {lado && <g>
        <line x1={X0} y1={Y0} x2={1800} y2={Y0} stroke="#8b97a3" strokeWidth={3} /><T x={1800} y={Y0 + 44} s={22} mono a="end" cor="#8b97a3">DISTANCE →</T>
        <g opacity={pop(g, ts[4] + 4)}><polyline points={jet} fill="none" stroke="#fff" strokeWidth={7} /><T x={X0 + 210} y={Y0 - 560} s={30} w={900}>HEAVY JET: KEEPS ITS SPEED, GOES ALMOST STRAIGHT DOWN</T></g>
        <g opacity={L(g, [ts[5], ts[5] + 10], [0, 1])}>{leve(560, C.vermelho, 0)}{leve(400, '#ff9a8a', 20)}<T x={980} y={Y0 - 330} s={30} w={900} cor={C.vermelho}>LIGHT TAIL PIECE: SLOWS, TUMBLES, DRIFTS</T></g>
        <T x={980} y={Y0 - 260} s={34} w={900} cor={AM} op={L(g, [ts[6], ts[6] + 10], [0, 1])}>HIGHER SEPARATION → FARTHER DRIFT</T>
        {Array.from({ length: 5 }, (_, i) => <Seta key={i} x1={300 + ((g * 6 + i * 300) % 1400)} y1={300 + i * 40} x2={380 + ((g * 6 + i * 300) % 1400)} y2={300 + i * 40} cor="#6cc0ff" w={4} op={0.6} />)}
      </g>}
      {g >= ts[8] && <Painel x={1180} y={280} w={640} h={240} op={L(g, [ts[8], ts[8] + 10], [0, 1])}>
        <T x={1210} y={340} s={26} mono cor="#b8c2cc">WIND DATA + RADAR TRACK</T>
        <T x={1210} y={410} s={44} w={900}>→ WHEN EACH</T><T x={1210} y={465} s={44} w={900} cor={C.laranja}>PIECE LEFT</T>
      </Painel>}
      {g >= ts[9] && <g opacity={L(g, [ts[9], ts[9] + 10], [0, 1])}><T x={1500} y={700} s={52} w={900} a="middle" cor={C.verde}>CAUSE</T><T x={1500} y={770} s={40} w={900} a="middle">OR</T><T x={1500} y={840} s={52} w={900} a="middle" cor={C.vermelho}>RESULT?</T></g>}
      <Ilu txt="ILLUSTRATION · NOT TO SCALE" />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 14. gravador ----------
const S14: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('caixa', i, p);
  const a = g * 0.012;
  return (<AbsoluteFill>
    <Mundo amb="estudio" av={null} cam={[[Math.cos(a) * 1.7, 1.24, Math.sin(a) * 1.7], [0, 1.2, 0], 32]} extra={<group position={[0, 1.2, 0]} rotation={[0, 0.4, 0]}><Gravador /></group>} bloom={0.5} />
    <Fx>
      <Rot x={110} y={140} txt="COCKPIT VOICE RECORDER" sub="FOUND AT THE IMPACT SITE · NOV 9" op={pop(g, ts[1])} tam={46} />
      <T x={110} y={300} s={36} w={900} op={L(g, [ts[1] + 20, ts[1] + 30], [0, 1])}>NOW AT THE <tspan fill={C.laranja}>NTSB LAB, WASHINGTON</tspan></T>
      <Painel x={1160} y={640} w={660} h={210} op={L(g, [ts[3], ts[3] + 10], [0, 1])}>
        <T x={1190} y={700} s={26} mono cor="#b8c2cc">PRELIMINARY REPORT</T>
        <T x={1190} y={770} s={46} w={900} cor={C.verde}>FACTS ✓</T><T x={1500} y={770} s={46} w={900} cor={C.vermelho}>CAUSE ✗</T>
        <T x={1190} y={820} s={22} mono cor="#b8c2cc">EXPECTED ~30 DAYS AFTER THE CRASH</T>
      </Painel>
      <Ilu txt="GENERIC RECORDER · ILLUSTRATIVE" />
      <Fonte txt="NTSB, NOV 9, 2026" />
    </Fx>
  </AbsoluteFill>);
};

// ---------- 15. fecho ----------
const S15: React.FC<CenaProps> = ({ g, D, ts }) => {
  const itens = ['NEAR THE TOP OF ITS RANGE', 'NARROW SPEED BAND · ICE · TURBULENCE', '22,000 FT/MIN DIVE', 'TAIL BREAKING UP BEFORE IMPACT'];
  return (<AbsoluteFill>
    <Mundo amb="estudio" cam={orbita(g, 5.2, 26, 3.2, [0, 2.2, 0], 0.003)} av={{ destaque: { elevEsq: 0.6 } }} />
    <Escuro k={0.65} lado="e" />
    <Fx>
      <T x={110} y={160} s={30} mono cor="#b8c2cc" op={pop(g, 2)}>WHAT THE EVIDENCE SAYS SO FAR</T>
      {itens.map((x, i) => <g key={x} opacity={L(g, [ts[i + 1], ts[i + 1] + 10], [0, 1])}><rect x={110} y={220 + i * 110} width={900} height={86} rx={14} fill="rgba(13,20,28,.92)" stroke={i === 3 ? C.vermelho : C.laranja} strokeWidth={3} /><T x={140} y={276 + i * 110} s={36} w={900}>{x}</T></g>)}
      <T x={110} y={760} s={44} w={900} cor={AM} op={L(g, [ts[4], ts[4] + 10], [0, 1])}>WHAT CAME FIRST? STILL OPEN.</T>
      <g opacity={L(g, [ts[5], ts[5] + 10], [0, 1])}><rect x={110} y={820} width={420} height={76} rx={38} fill="#cc0000" /><T x={320} y={870} s={32} w={900} a="middle">SUBSCRIBE</T><T x={560} y={870} s={28} mono cor="#b8c2cc">FOR THE REPORT BREAKDOWN</T></g>
    </Fx>
  </AbsoluteFill>);
};

// ---------- 16. final (tela final aponta para o SR-71) ----------
const S16: React.FC<CenaProps> = ({ g, D }) => (
  <AbsoluteFill style={{ background: '#05080c' }}>
    <Mundo amb="estudio" cam={orbita(g, 0.9, 30, 2.6, [0, 2.0, 0], 0.004)} bloom={0.9} />
    <AbsoluteFill style={{ background: 'rgba(3,6,10,.6)' }} />
    <Fx>
      <T x={960} y={300} s={34} mono a="middle" cor={C.laranja} op={pop(g, 4)}>NEXT ON CROSSWIND</T>
      <T x={960} y={420} s={84} w={900} a="middle" op={pop(g, 12)}>THE JET BUILT</T>
      <T x={960} y={520} s={84} w={900} a="middle" cor={C.vermelho} op={pop(g, 22)}>TO LEAK</T>
      <T x={960} y={610} s={34} mono a="middle" cor="#b8c2cc" op={pop(g, 30)}>SR-71 BLACKBIRD</T>
    </Fx>
  </AbsoluteFill>
);

const CENAS: Record<string, React.FC<CenaProps>> = { gancho: S1, aposta: S2, rota: S3, profundor: S4, virada1: S5, corner: S6, turbulencia: S7, tuck: S8, numeros: S9, banco: S10, carga: S11, flutter: S12, virada2: S13, caixa: S14, fecho: S15, final: S16 };
type Bloco = { cena: string; ini: number; fim: number; falas: Fala[] };

const DEST = ['learjet', 'tail', 'elevator', 'miles', 'mayday', 'ice', 'turbulence', 'coffin', 'corner', 'mach', 'tuck', 'trim', 'stall', 'flutter', 'overspeed', 'four', 'physics', 'recorder', 'dive', 'subscribe', 'g.'];
const ESCRITA: [RegExp, string][] = [
  [/Learjet sixty/g, 'Learjet 60'], [/Learjet twenty three/g, 'Learjet 23'], [/N T S B/g, 'NTSB'], [/twenty seven thousand feet/g, '27,000 feet'], [/twenty two thousand feet/g, '22,000 feet'],
  [/ten thousand feet/g, '10,000 feet'], [/Then twenty thousand/g, 'Then 20,000'], [/forty one thousand feet/g, '41,000 feet'], [/five hundred and seventy knots/g, '570 knots'],
  [/thirty seven and forty three thousand feet/g, '37,000 and 43,000 feet'], [/point eight one/g, '0.81'], [/point seven eight/g, '0.78'], [/nineteen sixties/g, '1960s'],
  [/two hundred and fifty miles per hour/g, '250 mph'], [/three hundred miles per hour/g, '300 mph'], [/sixty degree/g, '60-degree'], [/sixty degrees/g, '60 degrees'], [/two and a half G/g, '2.5 G'],
  [/fifty percent/g, '50%'], [/nineteen fifty nine and nineteen sixty/g, '1959 and 1960'], [/one point three and three point eight miles/g, '1.3 and 3.8 miles'], [/two and a half miles/g, '2.5 miles'],
  [/T tail/g, 'T-tail'], [/nose up/g, 'nose-up'], [/flutter free/g, 'flutter-free'], [/Two G/g, '2 G'],
];
const escrita = (t: string) => ESCRITA.reduce((a, [r, v]) => a.replace(r, v), t);
const Legenda: React.FC<{ f: number; falas: Fala[] }> = ({ f, falas }) => {
  const t = f / 30;
  const mm = falas.find((x) => t >= x.t - 0.05 && t < x.t + x.d + 0.25);
  if (!mm) return null;
  const ps = escrita(mm.txt).split(' ');
  const pedacos: number[][] = [];
  for (let i = 0; i < ps.length; i += 7) pedacos.push([i, Math.min(ps.length, i + 7)]);
  if (pedacos.length > 1 && pedacos[pedacos.length - 1][1] - pedacos[pedacos.length - 1][0] < 3) { const u = pedacos.pop()!; pedacos[pedacos.length - 1][1] = u[1]; }
  const tot = ps.reduce((s, p) => s + p.length + 1, 0);
  let acc = 0; const iniP = ps.map((p) => { const v = acc; acc += p.length + 1; return mm.t + (mm.d * v) / tot; });
  const atual = [...pedacos].reverse().find((pc) => t >= iniP[pc[0]] - 0.05) ?? pedacos[0];
  return (
    <div style={{ position: 'absolute', bottom: 58, width: '100%', textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 54, letterSpacing: -0.5, textShadow: '0 4px 22px rgba(0,0,0,.95), 0 0 2px #000', padding: '0 160px', boxSizing: 'border-box' }}>
      {ps.slice(atual[0], atual[1]).map((p, j) => {
        const i = atual[0] + j;
        const s = Math.min(1, spring({ frame: f - iniP[i] * 30, fps: 30, config: { damping: 14, stiffness: 220 } }));
        const dest = DEST.some((d) => p.replace(/[.,!?…]/g, '').toLowerCase() === d.replace('.', ''));
        return <span key={i} style={{ display: 'inline-block', marginRight: 14, color: dest ? C.laranja : C.texto, opacity: 0.22 + 0.78 * s, transform: `translateY(${(1 - s) * 12}px)` }}>{p}</span>;
      })}
    </div>
  );
};

export const LJ_FRAMES = Math.ceil((tempos as any).total * 30);
export const Crosswind06: React.FC = () => {
  const f = useCurrentFrame();
  const X = 10;
  const blocos = (tempos as any).blocos as Bloco[];
  const falas = blocos.flatMap((b) => b.falas);
  const i = blocos.findIndex((b) => f < Math.round(b.fim * 30));
  const k = i < 0 ? blocos.length - 1 : i;
  const b = blocos[k];
  const ini = Math.round(b.ini * 30), fim = Math.round(b.fim * 30);
  const Comp = CENAS[b.cena];
  const ts = b.falas.map((x) => Math.round(x.t * 30) - ini);
  const veu = Math.max(k ? L(f, [ini, ini + X], [1, 0]) : 0, k < blocos.length - 1 ? L(f, [fim - X, fim], [0, 1]) : 0);
  return (
    <AbsoluteFill style={{ background: '#05080c', overflow: 'hidden' }}>
      <AbsoluteFill><Comp g={f - ini} D={fim - ini} ts={ts} /></AbsoluteFill>
      <AbsoluteFill style={{ background: '#05080c', opacity: veu * 0.92 }} />
      <AbsoluteFill style={{ opacity: 0.05, mixBlendMode: 'overlay' }}><Img src={staticFile(`fx/grain${f % 4}.png`)} style={{ width: '100%', height: '100%', objectFit: 'cover' }} /></AbsoluteFill>
      <Legenda f={f} falas={falas} />
      <AbsoluteFill style={{ background: '#000', opacity: L(f, [0, 10], [1, 0]) }} />
    </AbsoluteFill>
  );
};
