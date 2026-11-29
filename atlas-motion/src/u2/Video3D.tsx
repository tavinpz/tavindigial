import React, { useMemo } from 'react';
import { AbsoluteFill, Img, random, spring, staticFile, useCurrentFrame } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import * as THREE from 'three';
import '@fontsource/inter/800.css';
import '@fontsource/inter/900.css';
import '@fontsource/jetbrains-mono/500.css';
import '@fontsource/jetbrains-mono/800.css';
import tempos from '../../public/u2/tempos.json';
import { Ambiente, Camera, CarroModel, Estudio, Pista, Pos, U2Model } from './tres';
import { C, Carimbo, CenaProps, Fala, Item, L, MONO, Painel, Rot, SANS, Seta, T, janela, mix, pop } from './lib';
import { Radio, SVG, U, Velocimetro, clamp01, lin, marca } from './lib';

// ======================= Crosswind #04 em 3D (padrão estúdio) =======================
type V3 = [number, number, number];
type Av = { p?: V3; r?: V3; pogos?: number; destaque?: { asa?: number; rodas?: number; pogos?: number; skid?: number }; giro?: number } | null;
type Ca = { p: V3; ry?: number; giro?: number; cor?: string } | null;

const Ceu: React.FC = () => {
  const mat = useMemo(() => new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: 'varying vec3 vP; void main(){ float y = vP.y; vec3 c = mix(vec3(0.62,0.74,0.9), vec3(0.05,0.12,0.32), smoothstep(-0.06,0.06,y)); c = mix(c, vec3(0.004,0.008,0.025), smoothstep(0.06,0.45,y)); float sol = pow(max(0., dot(vP, normalize(vec3(-0.7,0.25,-0.6)))), 200.); c += vec3(1.,0.95,0.85)*sol*3.; c += vec3(1.,0.8,0.6)*pow(max(0., dot(vP, normalize(vec3(-0.7,0.25,-0.6)))), 8.)*0.15; gl_FragColor = vec4(c,1.); }',
  }), []);
  const nuvens = useMemo(() => {
    const c = document.createElement('canvas'); c.width = 1024; c.height = 1024; const x = c.getContext('2d')!;
    x.fillStyle = '#7d93ad'; x.fillRect(0, 0, 1024, 1024);
    for (let i = 0; i < 900; i++) { const r = 10 + Math.random() * 60; const g = x.createRadialGradient(0, 0, 0, 0, 0, r); g.addColorStop(0, 'rgba(240,246,255,0.5)'); g.addColorStop(1, 'rgba(240,246,255,0)'); x.save(); x.translate(Math.random() * 1024, Math.random() * 1024); x.fillStyle = g; x.fillRect(-r, -r, 2 * r, 2 * r); x.restore(); }
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(8, 8); t.colorSpace = THREE.SRGBColorSpace; return t;
  }, []);
  return (
    <group>
      <mesh scale={6000} material={mat}><sphereGeometry args={[1, 32, 16]} /></mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -900, 0]}><planeGeometry args={[30000, 30000]} /><meshStandardMaterial map={nuvens} roughness={1} /></mesh>
      <fog attach="fog" args={['#8aa3c4', 1500, 9000]} />
      <hemisphereLight args={['#9ec2ff', '#c8d4e2', 0.9]} />
      <directionalLight position={[-70, 25, -60]} intensity={3.2} color="#fff4e2" />
    </group>
  );
};

export const Mundo: React.FC<{ g: number; amb: 'pista' | 'estudio' | 'ceu'; cam: [V3, V3, number?]; off?: number; av?: Av; car?: Ca; extra?: React.ReactNode; bloom?: number; w?: number; h?: number }> = ({ g, amb, cam, off = 0, av = {}, car = null, extra, bloom, w = 1920, h = 1080 }) => (
  <ThreeCanvas width={w} height={h} gl={{ antialias: true }} shadows>
    <Ambiente estudio={amb === 'estudio'} />
    <Camera p={cam[0]} alvo={cam[1]} fov={cam[2] ?? 30} />
    {amb === 'pista' && <Pista off={off} />}
    {amb === 'estudio' && <Estudio />}
    {amb === 'ceu' && <Ceu />}
    {av && <group position={av.p ?? [0, 0, 0]} rotation={av.r ?? [0, 0, 0]}><U2Model pogos={av.pogos ?? 0} destaque={av.destaque} giroRoda={av.giro ?? 0} /></group>}
    {car && <group position={car.p} rotation={[0, car.ry ?? 0, 0]}><CarroModel t={g / 30} giro={car.giro ?? 0} cor={car.cor} /></group>}
    {extra}
    <Pos bloom={bloom} />
  </ThreeCanvas>
);

const FT = 0.3048;
const sm = (t: number) => t * t * (3 - 2 * t);
const lerpV = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const Fx: React.FC<{ children: React.ReactNode }> = ({ children }) => <AbsoluteFill><SVG>{children}</SVG></AbsoluteFill>;
// faixa de "ilustração"
const Ilu = () => <text x={1856} y={52} textAnchor="end" fill="#c9d2dc" fontFamily={MONO} fontSize={18} letterSpacing={4} opacity={0.45}>3D RECONSTRUCTION · ILLUSTRATIVE</text>;
// rótulo com linha-guia (estilo estúdio)
const Guia: React.FC<{ x: number; y: number; x2: number; y2: number; txt: string; sub?: string; op: number; cor?: string }> = ({ x, y, x2, y2, txt, sub, op, cor = C.laranja }) => op <= 0 ? null : (
  <g opacity={op}>
    <circle cx={x} cy={y} r={7} fill={cor} /><circle cx={x} cy={y} r={14 + 4 * Math.sin(op * 6)} fill="none" stroke={cor} strokeWidth={2} opacity={0.6} />
    <polyline points={`${x},${y} ${x2},${y2} ${x2 + (x2 > x ? 60 : -60)},${y2}`} fill="none" stroke={cor} strokeWidth={2.5} />
    <T x={x2 + (x2 > x ? 72 : -72)} y={y2 + 12} s={34} w={900} a={x2 > x ? 'start' : 'end'}>{txt}</T>
    {sub && <T x={x2 + (x2 > x ? 72 : -72)} y={y2 + 46} s={22} mono a={x2 > x ? 'start' : 'end'} cor="#b8c2cc">{sub}</T>}
  </g>
);

// ---------- 1. gancho ----------
const S1: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('pista', i, p);
  const tTwo = m(3, 'Two feet'), tOne = m(3, 'One foot'), tLeft = m(3, 'Left rudder'), tIn = m(3, 'Inches'), tGamble = m(4, 'gamble'), tRazao = m(5, 'And the reason');
  const vel = 46; // m/s ≈ 103 mph
  let hft = L(g, [0, tTwo], [9, 2.4], lin);
  if (g >= tTwo) hft = L(g, [tTwo, tOne, tLeft, tIn, tIn + 30], [2.4, 1.2, 1.0, 0.35, 0.1]);
  const h = hft * FT + 0.05 * Math.sin(g / 9);
  const t = g / 30;
  // planos: A lateral telefoto (0..ts[3]) · B atrás do carro (ts[3]..ts[4]) · C aéreo (ts[4]..)
  const carX = -15 + L(g, [0, ts[1] + 20], [-30, 0]);
  let cam: [V3, V3, number];
  if (g < ts[3]) cam = [[-7 + t * 0.3, 4.4 + 0.3 * Math.sin(t / 2), 40], [-6 + t * 0.2, 1.5, 0], 30];
  else if (g < ts[4]) cam = [[carX - 9, 2.0, 7.5], [4, 1.6, -1], 34];
  else cam = [[lerpV([-30, 26, 30], [-10, 34, 18], sm(L(g, [ts[4], D], [0, 1], lin)))[0], 28, 26], [-6, 0, 0], 32];
  const v = L(g, [ts[2], ts[2] + 50], [0, 118]) + Math.sin(g / 6) * 1.5;
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="pista" cam={cam} off={t * vel} av={{ p: [0, h, 0], giro: g > tIn + 20 ? t * vel / 0.44 : 0 }} car={{ p: [carX, 0, 3.2], giro: t * vel / 0.36 }} />
      <Fx>
        <Rot x={110} y={110} txt="LOCKHEED U-2S" sub="'DRAGON LADY' · STILL FLYING" op={janela(g, 6, ts[1])} tam={44} />
        <T x={1812} y={110} s={40} w={900} a="end" op={janela(g, m(0, 'ten hours'), ts[1])}>10 HOURS AT THE <tspan fill={C.laranja}>EDGE OF SPACE</tspan></T>
        <Guia x={250} y={700} x2={380} y2={470} txt="A SPORTS CAR?" sub="FLAT OUT, RIGHT BEHIND IT" op={janela(g, ts[1] + 20, ts[3])} />
        <Velocimetro x={1720} y={300} v={v} op={janela(g, ts[2], ts[4])} />
        <Radio x={140} y={300} txt="TWO FEET" op={janela(g, tTwo, tOne + 4, 6)} />
        <Radio x={140} y={300} txt="ONE" op={janela(g, tOne, tLeft + 2, 6)} />
        <Radio x={140} y={300} txt="LEFT RUDDER" op={janela(g, tLeft, tIn + 2, 6)} />
        <Radio x={140} y={300} txt="INCHES" op={janela(g, tIn, ts[4], 6)} cor={C.verde} />
        <T x={1812} y={1000 - 120} s={44} mono a="end" cor={U.amarelo} op={janela(g, tTwo - 10, ts[4])}>{hft.toFixed(1)} FT</T>
        <Carimbo g={g} ini={ts[4] + 4} txt="EVERY SINGLE LANDING" x={960} y={300} fim={tGamble + 6} tam={60} />
        <g opacity={janela(g, tGamble, ts[5] + 10)}><T x={960} y={330} s={90} w={900} a="middle">NO CAR = <tspan fill={C.vermelho}>A GAMBLE</tspan></T></g>
        <g opacity={L(g, [tRazao + 20, tRazao + 40], [0, 1])}><T x={960} y={250} s={80} w={900} a="middle">WHY?</T></g>
        <Ilu />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 2. título ----------
const S2: React.FC<CenaProps> = ({ g, D }) => {
  const a = 0.5 + g * 0.004, s = pop(g, 4);
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="estudio" cam={[[Math.cos(a) * 30, 2.6 + g * 0.004, Math.sin(a) * 30], [0, 1.9, 0], 30]} av={{}} bloom={0.8} />
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'flex-start', paddingTop: 150, opacity: s, transform: `scale(${0.95 + 0.05 * s})` }}>
        <div style={{ fontFamily: MONO, color: C.laranja, fontSize: 28, letterSpacing: 12, marginBottom: 18 }}>CROSSWIND</div>
        <div style={{ fontFamily: SANS, fontWeight: 900, color: '#fff', fontSize: 104, letterSpacing: -3, textAlign: 'center', lineHeight: 1, textShadow: '0 8px 40px rgba(0,0,0,.8)' }}>WHY A CAR<br />CHASES THE U-2</div>
        <div style={{ height: 6, width: 700 * L(g, [10, 40], [0, 1]), background: C.laranja, marginTop: 26, borderRadius: 3 }} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- 3. 70 mil pés ----------
const S3: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('altitude', i, p);
  const t = g / 30;
  const A = g < ts[3];
  const cam: [V3, V3, number] = A ? [[28 - t * 1.2, 4 + t * 0.1, 34 - t * 0.6], [0, 4.5, 0], 34] : [[11 - (g - ts[3]) * 0.006, 3.4, 7.5], [5.4, 2.0, 0], 30];
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="ceu" cam={cam} av={{ p: [0, 0, 0], r: [0.04 * Math.sin(t / 3), 0, 0.02] }} bloom={0.9} />
      <Fx>
        {A && <g>
          <g opacity={L(g, [6, 20], [0, 1])}>
            <rect x={110} y={140} width={10} height={720} rx={5} fill="rgba(255,255,255,.15)" />
            <rect x={110} y={140 + 720 * (1 - L(g, [6, 60], [0, 1]))} width={10} height={720 * L(g, [6, 60], [0, 1])} rx={5} fill={C.laranja} />
            <T x={140} y={160} s={56} w={900}>{Math.round(L(g, [6, 60], [0, 70])).toString()},000 FT</T>
            <T x={140} y={530} s={26} mono cor={C.azul} op={L(g, [m(0, 'airliner'), m(0, 'airliner') + 10], [0, 1])}>AIRLINERS · 35,000 FT</T>
            <line x1={110} y1={500} x2={420} y2={500} stroke={C.azul} strokeWidth={3} strokeDasharray="10 8" opacity={L(g, [m(0, 'airliner'), m(0, 'airliner') + 10], [0, 1])} />
          </g>
          <T x={1812} y={150} s={44} w={900} a="end" op={janela(g, ts[1], ts[2])}>THE SKY <tspan fill={C.azul}>TURNS BLACK</tspan></T>
          <g opacity={janela(g, ts[2], ts[3] + 4)}>
            <Painel x={1150} y={160} w={660} h={190} cor={C.vermelho}>
              <T x={1190} y={235} s={40} w={900} cor={C.vermelho}>LOSE CABIN PRESSURE</T>
              <T x={1190} y={300} s={36} w={800}>BLOOD STARTS TO <tspan fill={C.vermelho}>BOIL</tspan></T>
            </Painel>
          </g>
        </g>}
        {!A && <g>
          <Rot x={110} y={110} txt="FULL PRESSURE SUIT" sub="THE SAME IDEA AS AN ASTRONAUT'S" op={pop(g, ts[3] + 10)} tam={44} />
          <Item x={110} y={260} txt="PURE OXYGEN" ok={true} op={L(g, [m(3, 'pure oxygen'), m(3, 'pure oxygen') + 8], [0, 1])} tam={40} />
          <Item x={110} y={330} txt="10+ HOURS PER MISSION" ok={true} op={L(g, [m(3, 'whole mission'), m(3, 'whole mission') + 8], [0, 1])} tam={40} />
          <Carimbo g={g} ini={ts[4] + 4} txt="REMEMBER THE HELMET" cor={C.laranja} x={1300} y={300} tam={54} />
        </g>}
        <Ilu />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 4. asa de planador ----------
const S4: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('asa', i, p);
  const B = g >= ts[4];
  const t = g / 30;
  if (!B) {
    const k = L(g, [0, ts[1]], [0, 1], lin);
    const cam: [V3, V3, number] = g < ts[1] ? [[18 - 10 * k, 9 + 8 * k, 22 - 4 * k], [0, 1.4, 0], 34] : [[0, 52, 0.01], [0, 0, 0], 40];
    const asa = janela(g, ts[2], ts[3]);
    return (
      <AbsoluteFill>
        <Mundo g={g} amb="estudio" cam={cam} av={{ r: [0, g < ts[1] ? 0 : Math.PI / 2, 0], destaque: { asa: asa * (0.6 + 0.4 * Math.sin(g / 5)) } }} bloom={0.7} />
        <Fx>
          <Rot x={110} y={110} txt="KELLY JOHNSON · LOCKHEED" sub="SKUNK WORKS · FIRST FLIGHT 1955" op={janela(g, 8, ts[1])} tam={40} />
          <T x={1812} y={120} s={54} w={900} a="end" op={janela(g, m(0, 'glider'), ts[1])}>A JET-POWERED <tspan fill={C.laranja}>GLIDER</tspan></T>
          {g >= ts[1] && <g opacity={L(g, [m(1, 'Over a hundred'), m(1, 'Over a hundred') + 12], [0, 1])}>
            <line x1={510} y1={170} x2={1410} y2={170} stroke={C.laranja} strokeWidth={4} /><line x1={510} y1={150} x2={510} y2={190} stroke={C.laranja} strokeWidth={4} /><line x1={1410} y1={150} x2={1410} y2={190} stroke={C.laranja} strokeWidth={4} />
            <T x={960} y={145} s={46} w={900} a="middle" cor={C.laranja}>WINGSPAN · ~104 FT</T>
          </g>}
          {g >= ts[1] && <g opacity={L(g, [m(1, 'Longer'), m(1, 'Longer') + 12], [0, 1])}><T x={1780} y={560} s={34} mono a="end" cor={C.azul}>LENGTH ~63 FT</T></g>}
          {asa > 0 && [-0.42, -0.26, -0.1, 0.1, 0.26, 0.42].map((q, i) => <Seta key={q} x1={960 + q * 1000} y1={420} x2={960 + q * 1000} y2={420 - 140 * L(g, [ts[2] + i * 4, ts[2] + 30 + i * 4], [0, 1])} cor={C.verde} w={6} op={asa} />)}
          <g opacity={asa}><T x={960} y={860} s={50} w={900} a="middle">HUGE <tspan fill={C.verde}>LIFT</tspan> · LITTLE <tspan fill={C.azul}>DRAG</tspan></T></g>
          <g opacity={janela(g, ts[3], ts[4] + 4)}>
            <Painel x={110} y={600} w={560} h={230} cor={C.vermelho}>
              {['EXTRA STRENGTH', 'EJECTION SEAT (FIRST JETS)', 'NORMAL LANDING GEAR'].map((tx, i) => <g key={tx}>
                <T x={140} y={662 + i * 60} s={32} w={800} op={L(g, [ts[3] + 10 + i * 12, ts[3] + 18 + i * 12], [0, 1])}>{tx}</T>
                <line x1={136} y1={650 + i * 60} x2={136 + 480 * L(g, [ts[3] + 24 + i * 12, ts[3] + 34 + i * 12], [0, 1])} y2={650 + i * 60} stroke={C.vermelho} strokeWidth={5} />
              </g>)}
            </Painel>
          </g>
          <Ilu />
        </Fx>
      </AbsoluteFill>
    );
  }
  // plano original: carrinho para decolar
  const k = L(g, [ts[4] + 30, ts[4] + 150], [0, 1]);
  const xa = -20 + 60 * k, ya = Math.max(0, (k - 0.55) * 14);
  const extra = (
    <group position={[-20 + 52 * Math.min(k, 0.6) / 0.6 * 0.9, 0, 0]}>
      <mesh position={[3, 0.75, 0]} castShadow><boxGeometry args={[9, 0.3, 2.4]} /><meshStandardMaterial color="#6d4a26" roughness={0.8} /></mesh>
      {[-0.4, 3, 6.4].flatMap((x) => [-1.1, 1.1].map((z) => <mesh key={`${x}${z}`} position={[x, 0.32, z]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.32, 0.32, 0.25, 20]} /><meshStandardMaterial color="#111" /></mesh>))}
    </group>
  );
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="pista" cam={[[xa - 6, 4, 30], [xa, 2, 0], 34]} off={0} av={{ p: [xa, 0.55 + ya, 0], r: [0, 0, ya * 0.01] }} extra={extra} />
      <Fx>
        <Rot x={110} y={110} txt="THE FIRST DESIGN" sub="NO LANDING GEAR AT ALL" op={pop(g, ts[4] + 6)} tam={44} />
        <T x={960} y={860} s={40} mono a="middle" cor={C.laranja} op={janela(g, ts[4] + 10, m(4, 'land on a skid'))}>TAKE OFF FROM A WHEELED CART</T>
        <T x={960} y={860} s={40} mono a="middle" cor={C.laranja} op={L(g, [m(4, 'land on a skid'), m(4, 'land on a skid') + 10], [0, 1])}>…AND LAND ON A SKID ON ITS BELLY</T>
        <Ilu />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 5. coffin corner (gráfico de estúdio sobre o avião em voo) ----------
const S5: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('canto', i, p);
  const X0 = 360, X1 = 1560, Y0 = 860, Y1 = 290;
  const stall = (a: number) => X0 + 120 + 520 * Math.pow(a, 2.2);
  const mach = (a: number) => X1 - 60 - 560 * Math.pow(a, 1.8);
  const pS = L(g, [ts[1] + 20, ts[2]], [0, 1]), pM = L(g, [ts[2] + 60, ts[3]], [0, 1]);
  const curva = (fn: (a: number) => number, p: number) => Array.from({ length: 41 }, (_, i) => { const a = (i / 40) * 0.93 * p; return `${i ? 'L' : 'M'}${fn(a)},${Y0 - a * (Y0 - Y1)}`; }).join(' ');
  const aTop = 0.93, yTop = Y0 - aTop * (Y0 - Y1);
  const treme = janela(g, ts[5], ts[6]) * 0.06 * Math.sin(g * 1.7);
  const t = g / 30;
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="ceu" cam={[[-30 + t * 0.4, 4, -22], [0, 0.5, 0], 30]} av={{ r: [treme, 0, 0] }} />
      <AbsoluteFill style={{ background: 'linear-gradient(90deg, rgba(4,8,14,.82) 0%, rgba(4,8,14,.72) 60%, rgba(4,8,14,.35) 100%)' }} />
      <Fx>
        <T x={960} y={140} s={70} w={900} a="middle" op={pop(g, m(0, 'coffin'))}>THE <tspan fill={C.vermelho}>COFFIN CORNER</tspan></T>
        <g opacity={L(g, [ts[1] - 10, ts[1] + 10], [0, 1])}>
          <line x1={X0} y1={Y0} x2={X1} y2={Y0} stroke="#8f99a5" strokeWidth={3} /><line x1={X0} y1={Y0} x2={X0} y2={Y1 - 20} stroke="#8f99a5" strokeWidth={3} />
          <T x={X1} y={Y0 + 50} s={28} mono a="end" cor={C.cinza}>SPEED →</T>
          <T x={X0 - 20} y={Y1} s={28} mono a="end" cor={C.cinza}>ALTITUDE ↑</T>
          <path d={curva(stall, pS)} fill="none" stroke={C.azul} strokeWidth={8} strokeLinecap="round" style={{ filter: 'drop-shadow(0 0 8px #6cc0ff)' }} />
          <T x={stall(0) - 10} y={Y0 - 30} s={32} mono a="end" cor={C.azul} op={pS}>STALL</T>
          <path d={curva(mach, pM)} fill="none" stroke={C.vermelho} strokeWidth={8} strokeLinecap="round" style={{ filter: 'drop-shadow(0 0 8px #ff4d4d)' }} />
          <T x={mach(0) + 10} y={Y0 - 30} s={32} mono cor={C.vermelho} op={pM}>MACH BUFFET</T>
        </g>
        <g opacity={L(g, [ts[3], ts[3] + 20], [0, 1])}>
          <path d={`${curva(stall, 1)} ${Array.from({ length: 41 }, (_, i) => { const a = ((40 - i) / 40) * 0.93; return `L${mach(a)},${Y0 - a * (Y0 - Y1)}`; }).join(' ')} Z`} fill={C.verde} opacity={0.14} />
          <Seta x1={stall(0.5) - 120} y1={Y0 - 0.5 * (Y0 - Y1)} x2={stall(0.5) + 10} y2={Y0 - 0.5 * (Y0 - Y1)} cor={C.azul} w={5} />
          <Seta x1={mach(0.5) + 120} y1={Y0 - 0.5 * (Y0 - Y1)} x2={mach(0.5) - 10} y2={Y0 - 0.5 * (Y0 - Y1)} cor={C.vermelho} w={5} />
        </g>
        <g opacity={L(g, [ts[4], ts[4] + 20], [0, 1])}>
          <line x1={stall(aTop)} y1={yTop - 30} x2={mach(aTop)} y2={yTop - 30} stroke={U.amarelo} strokeWidth={4} />
          <T x={(stall(aTop) + mach(aTop)) / 2} y={yTop - 50} s={46} w={900} a="middle" cor={U.amarelo}>~5–6 KNOTS</T>
        </g>
        <g opacity={janela(g, ts[5], ts[6] + 4)}>
          <T x={1812} y={420} s={36} w={900} a="end" cor={C.azul} op={L(g, [ts[5], ts[5] + 10], [0, 1])}>TOO SLOW: STALL</T>
          <T x={1812} y={480} s={36} w={900} a="end" cor={C.vermelho} op={L(g, [m(5, 'Too fast'), m(5, 'Too fast') + 10], [0, 1])}>TOO FAST: BUFFET</T>
          <T x={1812} y={540} s={36} w={900} a="end" cor={U.amarelo} op={L(g, [m(5, 'for hours'), m(5, 'for hours') + 10], [0, 1])}>FOR HOURS</T>
        </g>
        <Carimbo g={g} ini={m(6, 'exactly the wing')} txt="SAME WING · HARD LANDING" cor={C.laranja} x={960} y={300} tam={52} />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 6. a bicicleta e os pogos ----------
const S6: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('bicicleta', i, p);
  const tCaem = m(4, 'fall off');
  const t = g / 30;
  if (g < ts[4]) {
    const k = L(g, [0, ts[4]], [0, 1], lin);
    const pog = L(g, [ts[3] + 20, ts[3] + 50], [0, 1]);
    const cam: [V3, V3, number] = g < ts[3] ? [[-3 + 5 * k, 2.2, 22 - 3 * k], [-1.5, 0.9, 0], 32] : [[10, 3.4, 20 - 4 * k], [1, 0.9, 4], 36];
    return (
      <AbsoluteFill>
        <Mundo g={g} amb="estudio" cam={cam} av={{ pogos: pog, destaque: { rodas: janela(g, ts[1], ts[3]) * (0.6 + 0.4 * Math.sin(g / 4)), pogos: janela(g, ts[3] + 40, ts[4]) * (0.6 + 0.4 * Math.sin(g / 4)) } }} />
        <Fx>
          <T x={110} y={150} s={56} w={900} op={janela(g, ts[1], ts[2])}>2 WHEELS · <tspan fill={C.laranja}>ONE BEHIND THE OTHER</tspan></T>
          <g opacity={janela(g, ts[2], ts[3])}>
            <g transform="translate(160,220) scale(0.9)" stroke="#fff" strokeWidth={6} fill="none" strokeLinecap="round"><circle cx={0} cy={60} r={50} /><circle cx={200} cy={60} r={50} /><path d="M0,60 L70,-10 L160,-10 L200,60 M70,-10 L100,60 L160,-10 M150,-30 L170,-30 M100,60 L0,60" /></g>
            <T x={420} y={250} s={70} w={900}>A <tspan fill={C.laranja}>BICYCLE</tspan></T>
          </g>
          <g opacity={L(g, [ts[3] + 30, ts[3] + 50], [0, 1])}><Rot x={110} y={130} txt="POGOS" sub="SMALL WHEELS ON LONG LEGS" tam={52} /></g>
          <Ilu />
        </Fx>
      </AbsoluteFill>
    );
  }
  if (g < ts[5]) {
    // decolagem: os pogos caem
    const k = L(g, [ts[4], ts[5]], [0, 1], lin);
    const x = -20 + 140 * k * k;
    const sobe = Math.max(0, (g - (tCaem - 10)) / 30) ** 1.6 * 1.2;
    const cai = Math.max(0, g - (tCaem - 8));
    const extra = cai > 0 ? [-1, 1].map((s) => {
      const yy = Math.max(0.2, 0.2 + sobe - 0.5 * 9.8 * (cai / 30) ** 2);
      return <group key={s} position={[x + 1 - cai * 0.6, yy, s * 6.8]} rotation={[0, 0, Math.min(1.4, cai * 0.04)]}>
        <mesh position={[0, 0.65, 0]}><cylinderGeometry args={[0.05, 0.05, 1.3, 12]} /><meshStandardMaterial color="#b9c1c9" metalness={0.9} roughness={0.3} /></mesh>
        <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.2, 0.2, 0.1, 20]} /><meshStandardMaterial color="#111" /></mesh>
      </group>;
    }) : null;
    return (
      <AbsoluteFill>
        <Mundo g={g} amb="pista" cam={[[x - 18, 3, 30], [x + 2, 2.5, 0], 36]} av={{ p: [x, sobe, 0], r: [0, 0, Math.min(0.12, sobe * 0.05)], pogos: cai > 0 ? 0 : 1, giro: x / 0.44 }} extra={extra} />
        <Fx>
          <T x={110} y={150} s={64} w={900} op={L(g, [tCaem, tCaem + 10], [0, 1])}>THE POGOS <tspan fill={C.vermelho}>FALL OFF</tspan></T>
          <T x={110} y={210} s={30} mono cor="#c9d2dc" op={L(g, [m(4, 'a truck'), m(4, 'a truck') + 10], [0, 1])}>A TRUCK GOES OUT TO PICK THEM UP</T>
          <Ilu />
        </Fx>
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="ceu" cam={[[-24, -3.5, 0.01], [0, 0.4, 0], 42]} av={{ r: [0.03 * Math.sin(t), 0, 0] }} />
      <Fx>
        <T x={960} y={150} s={60} w={900} a="middle" op={L(g, [m(5, 'nothing under'), m(5, 'nothing under') + 10], [0, 1])}>NOTHING UNDER <tspan fill={C.vermelho}>THE WINGS</tspan></T>
        {[-1, 1].map((s) => <T key={s} x={960 + s * 560} y={640} s={90} w={900} a="middle" cor={C.vermelho} op={L(g, [ts[5] + 30, ts[5] + 50], [0, 1])}>?</T>)}
        <Ilu />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 7. efeito solo ----------
const S7: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('flutua', i, p);
  const t = g / 30;
  const perto = L(g, [ts[1], ts[1] + 80], [0, 1]);
  const h = (12 - 9.5 * perto) * FT + 0.08 * Math.sin(g / 10);
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="pista" off={t * 40} cam={[[24, 1.3, 1.5], [0, 1.7, 0], 46]} av={{ p: [0, h, 0] }} />
      <Fx>
        {perto > 0.1 && Array.from({ length: 22 }, (_, i) => { const x = 140 + i * 75, fase = ((g * 3 + i * 13) % 60) / 60; return <path key={i} d={`M${x},${780} q22,${-34 * fase} 44,0`} stroke={C.azul} strokeWidth={4} fill="none" opacity={perto * (1 - fase) * 0.85} />; })}
        <g opacity={L(g, [m(1, 'lift goes up'), m(1, 'lift goes up') + 12], [0, 1])}>
          {[-560, -280, 280, 560].map((dx) => <Seta key={dx} x1={960 + dx} y1={560} x2={960 + dx} y2={420 - 30 * Math.sin(g / 8) ** 2} cor={C.verde} w={8} />)}
          <T x={960} y={380} s={44} w={900} a="middle" cor={C.verde}>MORE LIFT</T>
        </g>
        <T x={110} y={150} s={64} w={900} op={L(g, [ts[2], ts[2] + 10], [0, 1])}>GROUND <tspan fill={C.azul}>EFFECT</tspan></T>
        <T x={110} y={210} s={30} mono cor="#c9d2dc" op={janela(g, m(2, 'But on a wing'), ts[3])}>LONGER WING → STRONGER EFFECT</T>
        <Carimbo g={g} ini={m(3, 'It floats')} txt="IT FLOATS" cor={C.laranja} x={1450} y={250} fim={ts[4]} tam={70} />
        <g opacity={L(g, [ts[4], ts[4] + 12], [0, 1])}><T x={960} y={260} s={56} w={900} a="middle">WAIT FOR THE WING <tspan fill={C.laranja}>TO GIVE UP</tspan></T></g>
        <Ilu />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 8. o piloto não vê ----------
const S8: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('cego', i, p);
  const t = g / 30;
  if (g < ts[4]) {
    const pov = g >= ts[2];
    const h = 2 * FT;
    const cam: [V3, V3, number] = pov ? [[5.4, 1.42 + h + 0.95, 0], [40, 1.0, 0], 60] : [[3, 2.8 + h, 5.5], [5.7, 2.2 + h, 0], 40];
    return (
      <AbsoluteFill>
        <Mundo g={g} amb="pista" off={t * 40} cam={cam} av={{ p: [0, h, 0] }} />
        {pov && <AbsoluteFill style={{ background: 'radial-gradient(ellipse 60% 55% at 50% 42%, rgba(0,0,0,0) 60%, rgba(0,0,0,.85) 100%)' }} />}
        <Fx>
          <g opacity={janela(g, ts[1], ts[2] + 10)}>
            <Item x={110} y={180} txt="PRESSURE SUIT" ok={null} op={L(g, [m(1, 'pressure suit'), m(1, 'pressure suit') + 8], [0, 1])} tam={42} />
            <Item x={110} y={250} txt="BIG HELMET" ok={null} op={L(g, [m(1, 'big helmet'), m(1, 'big helmet') + 8], [0, 1])} tam={42} />
            <Item x={110} y={320} txt="10 HOURS IN THE AIR" ok={null} op={L(g, [m(1, 'ten hours'), m(1, 'ten hours') + 8], [0, 1])} tam={42} />
          </g>
          {pov && <g>
            <rect x={0} y={780} width={1920} height={300} fill={C.vermelho} opacity={0.28 * L(g, [m(2, "can't see"), m(2, "can't see") + 20], [0, 1])} />
            <T x={960} y={760} s={40} w={900} a="middle" cor={C.vermelho} op={L(g, [m(2, "can't see"), m(2, "can't see") + 20], [0, 1])}>BLIND SPOT · THE LAST FEW FEET</T>
            <T x={960} y={140} s={30} mono a="middle" cor="#c9d2dc" op={janela(g, ts[2], ts[3])}>PILOT'S VIEW · ILLUSTRATIVE</T>
          </g>}
          <g opacity={janela(g, ts[3], ts[4] + 4)}>
            <Painel x={340} y={130} w={1240} h={200} cor={C.azul}>
              <T x={380} y={200} s={28} mono cor={C.azul}>U.S. AIR FORCE · 99TH RECONNAISSANCE SQUADRON</T>
              <T x={380} y={280} s={44} w={800}>"You can't see very well, and you need a wingman to help you land."</T>
            </Painel>
          </g>
          <Ilu />
        </Fx>
      </AbsoluteFill>
    );
  }
  // asa-companheira no chão
  const k = L(g, [ts[4], D], [0, 1], lin);
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="pista" off={t * 40} cam={[[-22 + 4 * k, 6, -14], [-4, 1, 0], 38]} av={{ p: [0, 2 * FT, 0] }} car={{ p: [-15, 0, 3.2], giro: t * 110 }} />
      <Fx>
        <Carimbo g={g} ini={m(4, 'in the way')} txt="CHASE PLANE ✗" x={1400} y={250} tam={50} />
        <Guia x={760} y={760} x2={620} y2={430} txt="WINGMAN ON THE GROUND" op={L(g, [m(4, 'on the ground'), m(4, 'on the ground') + 12], [0, 1])} cor={C.verde} />
        <Ilu />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 9. dois pés ----------
const S9: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('dois', i, p);
  const t = g / 30;
  let hft = 12, rx = 0;
  if (g < ts[2]) hft = L(g, [ts[1], m(1, 'about two feet'), m(1, 'And wait')], [12, 2, 2]);
  else if (g < ts[3]) hft = L(g, [ts[2] + 20, ts[2] + 60], [2, 0]);
  else if (g < ts[4]) { hft = L(g, [ts[3], ts[3] + 20, ts[3] + 42], [3.8, 3.8, 0], lin); rx = g > ts[3] + 42 && g < ts[3] + 60 ? 0.02 * Math.sin(g * 3) : 0; }
  else { const tt = g - ts[4] - 20; hft = tt < 0 ? 0.6 : Math.abs(Math.sin(tt / 22)) * 3 * Math.exp(-tt / 120); }
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="pista" off={t * 40} cam={[[-1, 1.0, 24], [0, 1.4, 0], 40]} av={{ p: [0, hft * FT, 0], r: [rx, 0, 0] }} />
      <Fx>
        {/* régua de altura */}
        <g opacity={L(g, [ts[1], ts[1] + 10], [0, 1])}>
          <rect x={110} y={250} width={8} height={560} rx={4} fill="rgba(255,255,255,.2)" />
          <rect x={110} y={810 - 560 * hft / 12} width={8} height={560 * hft / 12} rx={4} fill={hft <= 2.3 && hft >= 1.5 ? C.verde : U.amarelo} />
          <rect x={126} y={810 - 560 * 2.5 / 12} width={20} height={560 * 1 / 12} rx={3} fill={C.verde} opacity={0.6} />
          <T x={160} y={810 - 560 * hft / 12 + 14} s={46} mono w={800} cor={U.amarelo}>{hft.toFixed(1)} FT</T>
        </g>
        <g opacity={janela(g, ts[1], ts[2])}>
          <Item x={1300} y={180} txt="BELOW 10 FT" ok={true} op={L(g, [m(1, 'below ten'), m(1, 'below ten') + 8], [0, 1])} tam={40} />
          <Item x={1300} y={240} txt="HOLD AT ~2 FT" ok={true} op={L(g, [m(1, 'about two'), m(1, 'about two') + 8], [0, 1])} tam={40} />
          <Item x={1300} y={300} txt="ENGINE AT IDLE" ok={true} op={L(g, [m(1, 'Engine at idle'), m(1, 'Engine at idle') + 8], [0, 1])} tam={40} />
          <Item x={1300} y={360} txt="WAIT FOR THE STALL" ok={true} op={L(g, [m(1, 'And wait'), m(1, 'And wait') + 8], [0, 1])} tam={40} />
        </g>
        <Carimbo g={g} ini={ts[2] + 40} txt="2 FT · GENTLE" cor={C.verde} x={1400} y={260} fim={ts[3]} tam={56} />
        <g opacity={janela(g, ts[3], ts[4])}><T x={1300} y={200} s={52} w={900} cor={C.vermelho}>3–4 FT: DROPS HARD</T><T x={1300} y={255} s={30} mono cor="#c9d2dc" op={L(g, [m(3, 'break the sensors'), m(3, 'break the sensors') + 10], [0, 1])}>ENOUGH TO BREAK SENSORS</T></g>
        <g opacity={janela(g, ts[4], ts[5])}><T x={1300} y={200} s={52} w={900} cor={C.vermelho}>TOO EARLY: BOUNCES</T><T x={1300} y={255} s={30} mono cor="#c9d2dc" op={L(g, [m(4, 'Or runs off'), m(4, 'Or runs off') + 10], [0, 1])}>OR RUNS OFF THE RUNWAY</T></g>
        <g opacity={L(g, [ts[5], ts[5] + 12], [0, 1])}><T x={1300} y={220} s={120} w={900} cor={U.amarelo}>2 FT</T><T x={1300} y={290} s={40} w={900} op={L(g, [m(5, "can't see"), m(5, "can't see") + 10], [0, 1])}>AND HE <tspan fill={C.vermelho}>CAN'T SEE IT</tspan></T></g>
        <Ilu />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 10. o carro ----------
const S10: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('carro', i, p);
  const t = g / 30;
  const tPassa = m(2, 'passes over'), tPisa = m(2, 'floors it');
  if (g < ts[3]) {
    // vista aérea: carro parado na cabeceira, jato passa por cima, carro arranca
    const xJ = L(g, [ts[2] - 60, tPassa, ts[3] + 20], [-140, 0, 70], lin);
    const xC = g < tPisa ? 0 : 0 + 0.5 * 9 * ((g - tPisa) / 30) ** 2 * 1.6;
    const hJ = L(g, [ts[2] - 60, tPassa, ts[3]], [14, 4, 1]);
    const cam: [V3, V3, number] = g < ts[2] - 20 ? [[-14, 4.5, 9], [0, 1, 3], 36] : [[xC - 30, 34, 26], [xC + 8, 0, 0], 34];
    return (
      <AbsoluteFill>
        <Mundo g={g} amb="pista" cam={cam} av={{ p: [xJ, hJ, 0] }} car={{ p: [xC, 0, 4], giro: xC / 0.36 }} />
        <Fx>
          <Rot x={110} y={110} txt="THE 'MOBILE'" sub="AIR FORCE NAME FOR THE CHASE CAR" op={pop(g, ts[1] + 6)} tam={48} />
          <g opacity={janela(g, m(1, 'another qualified'), ts[2])}><Painel x={1100} y={120} w={720} h={140} cor={C.laranja}><T x={1130} y={180} s={28} mono cor={C.laranja}>THE DRIVER</T><T x={1130} y={232} s={44} w={900}>ANOTHER <tspan fill={C.laranja}>U-2 PILOT</tspan></T></Painel></g>
          <T x={960} y={880} s={40} mono a="middle" cor={U.amarelo} op={janela(g, tPisa, ts[3])}>FLOORS IT</T>
          <Ilu />
        </Fx>
      </AbsoluteFill>
    );
  }
  if (g < ts[5]) {
    const idx = Math.min(3, Math.floor(L(g, [ts[3], ts[3] + 180], [0, 3.99], lin)));
    const cores = ['#b3261e', '#d8dbde', '#1f4fa8', '#2b2f36'];
    const a = 1.15 + (g - ts[3]) * 0.0016;
    const v = L(g, [ts[4], ts[4] + 40], [0, 100]) + (g > m(4, 'Sometimes more') ? L(g, [m(4, 'Sometimes more'), m(4, 'Sometimes more') + 20], [0, 18]) : 0);
    return (
      <AbsoluteFill>
        <Mundo g={g} amb="estudio" cam={[[Math.cos(a) * 9, 1.6, Math.sin(a) * 9], [0, 0.8, 0], 34]} av={null} car={{ p: [0, 0, 0], cor: cores[idx] }} bloom={0.8} />
        <Fx>
          {['CAMARO', 'PONTIAC', 'MUSTANG', 'SUBARU'].map((n, i) => <g key={n} opacity={L(g, [ts[3] + 10 + i * 40, ts[3] + 20 + i * 40], [0, 1])}><T x={110} y={250 + i * 80} s={56} w={900} cor={i === idx ? C.laranja : '#fff'}>{n}</T></g>)}
          <Velocimetro x={1660} y={640} v={v} op={L(g, [ts[4] - 10, ts[4] + 10], [0, 1])} />
          <T x={1660} y={480} s={28} mono a="middle" cor="#c9d2dc" op={L(g, [ts[4], ts[4] + 10], [0, 1])}>U-2 TOUCHDOWN SPEED</T>
        </Fx>
      </AbsoluteFill>
    );
  }
  const cl = L(g, [m(5, 'Hit subscribe'), m(5, 'Hit subscribe') + 6], [0, 1]);
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="pista" off={t * 46} cam={[[-24, 1.4, 9], [-6, 1.6, 0], 34]} av={{ p: [0, 0.3, 0] }} car={{ p: [-16, 0, 3.2], giro: t * 128 }} />
      <AbsoluteFill style={{ background: 'rgba(3,6,10,.35)' }} />
      <Fx>
        <T x={960} y={330} s={48} w={900} a="middle">THIS CHANNEL IS MADE <tspan fill={C.laranja}>FOR YOU</tspan></T>
        <g transform={`translate(960,520) scale(${1 + 0.05 * Math.sin(g / 6) * (1 - cl)})`}>
          <rect x={-300} y={-70} width={600} height={140} rx={70} fill={mix(cl, '#cc1f1f', '#333a42')} />
          <text x={0} y={22} textAnchor="middle" fill="#fff" fontFamily={SANS} fontWeight={900} fontSize={64}>{cl > 0.5 ? 'SUBSCRIBED ✓' : 'SUBSCRIBE'}</text>
          <path d="M220,40 l0,80 l22,-20 l16,36 l14,-6 l-16,-36 l30,0 Z" fill="#fff" stroke="#000" strokeWidth={3} transform={`translate(${-120 * cl},${-60 * cl})`} opacity={L(g, [ts[5] + 40, ts[5] + 60], [0, 1])} />
        </g>
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 11. chamadas no rádio ----------
const S11: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('chamada', i, p);
  const t = g / 30;
  const calls: [string, string, number][] = [['Two feet', 'TWO FEET', 2], ['One and a half', 'ONE AND A HALF', 1.5], ['One.', 'ONE', 1], ['Left rudder', 'LEFT RUDDER', 0.9], ['Inches', 'INCHES', 0.3]];
  const tc = calls.map((c) => m(0, c[0]));
  let hft = 2.6;
  tc.forEach((tt, i) => { if (g >= tt) hft = L(g, [tt, tt + 14], [i ? calls[i - 1][2] : 2.6, calls[i][2]]); });
  if (g > ts[3] + 40) hft = L(g, [ts[3] + 40, ts[3] + 80], [0.3, 0]);
  const rol = g > tc[3] && g < tc[4] + 20 ? 0.03 * Math.sin(g / 5) : 0;
  // POV de dentro do carro (atrás do jato)
  const cam: [V3, V3, number] = g < ts[1] || g >= ts[2] ? [[-17.5, 1.25, 3.0], [2, 1.6, -0.4], 50] : [[-10, 0.7, 13], [0, 1.0, 0], 36];
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="pista" off={t * 46} cam={cam} av={{ p: [0, hft * FT, 0], r: [rol, 0, 0], giro: hft < 0.2 ? t * 100 : 0 }} car={g < ts[1] || g >= ts[2] ? null : { p: [-16, 0, 3.2], giro: t * 128 }} />
      {(g < ts[1] || g >= ts[2]) && <AbsoluteFill><SVG><path d="M0,1080 L0,860 Q300,800 960,790 Q1620,800 1920,860 L1920,1080 Z" fill="#0b0b0c" /><path d="M0,0 L1920,0 L1920,70 Q960,120 0,70 Z" fill="#0b0b0c" /><rect x={880} y={70} width={160} height={50} rx={10} fill="#141518" /></SVG></AbsoluteFill>}
      <Fx>
        {calls.map((c, i) => <Radio key={c[1]} x={140} y={260} txt={c[1]} s={64} op={janela(g, tc[i], (tc[i + 1] ?? ts[1]) + 2, 5)} cor={i === 4 ? C.verde : U.amarelo} />)}
        <T x={1812} y={260} s={46} mono a="end" cor={U.amarelo} op={janela(g, 0, ts[3])}>{hft.toFixed(1)} FT</T>
        <T x={960} y={160} s={30} mono a="middle" cor="#c9d2dc" op={janela(g, ts[2], ts[3])}>VIEW FROM THE MOBILE</T>
        <g opacity={janela(g, ts[2], ts[3] + 10)}>
          <Painel x={1160} y={330} w={660} h={190} cor={C.laranja}>
            <T x={1190} y={400} s={38} w={900}>PILOT 1 · <tspan fill={C.azul}>FLIES THE JET</tspan></T>
            <T x={1190} y={470} s={38} w={900} op={L(g, [m(2, 'The other one'), m(2, 'The other one') + 10], [0, 1])}>PILOT 2 · <tspan fill={C.laranja}>FROM THE CAR</tspan></T>
          </Painel>
        </g>
        <T x={960} y={300} s={56} w={900} a="middle" op={L(g, [m(3, 'still isn'), m(3, 'still isn') + 10], [0, 1])}>NOT OVER <tspan fill={C.vermelho}>YET</tspan></T>
        <Ilu />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 12. tomba na ponta da asa ----------
const ROLL = Math.atan2(1.42 + 0.2, 15.7); // rad até a sapata tocar
const S12: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('tombo', i, p);
  const t = g / 30;
  const tToca = m(2, 'and touches'), tPog = m(4, 'pushes the pogos');
  let rz = g < ts[2] ? 0.015 * Math.sin(g / 9) : L(g, [ts[2] + 20, tToca + 6], [0, ROLL], (x) => x * x);
  const pog = L(g, [tPog, tPog + 30], [0, 1]);
  if (g > tPog + 20) rz = L(g, [tPog + 20, tPog + 50], [ROLL, 0]);
  const vel = L(g, [0, ts[2] + 20], [18, 1.5]);
  const cam: [V3, V3, number] = g < ts[3] ? [[19, 1.8, 0.01 + 5 * L(g, [0, ts[3]], [0, 1])], [0, 1.4, 0], 50] : [[7, 1.2, 23], [0.5, 0.5, 14], 32];
  const fa = g > tToca && g < tToca + 40;
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="pista" off={t * vel} cam={cam} av={{ r: [rz, 0, 0], pogos: pog, destaque: { skid: janela(g, ts[3], ts[4]) } }} extra={g >= ts[4] ? [-1, 1].map((s) => <group key={s} position={[2.2, 0, s * (7.4 + 3 * (1 - pog))]}><mesh position={[0, 0.85, 0]}><capsuleGeometry args={[0.2, 0.9, 6, 12]} /><meshStandardMaterial color="#3d4a3a" roughness={0.8} /></mesh><mesh position={[0, 1.62, 0]}><sphereGeometry args={[0.13, 12, 8]} /><meshStandardMaterial color="#c99a7a" /></mesh><mesh position={[0, 1.2, 0]}><boxGeometry args={[0.42, 0.18, 0.44]} /><meshStandardMaterial color="#ffb020" emissive="#ffb020" emissiveIntensity={0.3} /></mesh></group>) : null} />
      <Fx>
        {fa && g < ts[3] && Array.from({ length: 18 }, (_, i) => { const a = random(`f${i}`) * Math.PI, r = 10 + (g - tToca) * 7 + random(`r${i}`) * 30; return <circle key={i} cx={1600 + r * Math.cos(a)} cy={760 - r * Math.sin(a) * 0.5} r={3} fill="#ffd27a" opacity={1 - (g - tToca) / 40} />; })}
        <T x={110} y={150} s={52} w={900} op={janela(g, ts[1], ts[2] + 10)}>WINGS LEVEL · <tspan fill={C.azul}>AS LONG AS POSSIBLE</tspan></T>
        <T x={110} y={150} s={52} w={900} op={janela(g, ts[2] + 12, ts[3])}>WALKING SPEED · <tspan fill={C.laranja}>ONE WING DOWN</tspan></T>
        <Guia x={980} y={640} x2={760} y2={380} txt="TITANIUM SKID PLATE" sub="BUILT FOR EXACTLY THIS" op={janela(g, ts[3] + 10, ts[4] + 10)} />
        <Carimbo g={g} ini={ts[3] + 2} txt="ON PURPOSE" cor={C.verde} x={1400} y={250} fim={ts[4]} tam={64} />
        <T x={960} y={200} s={48} w={900} a="middle" op={L(g, [m(4, 'ground crew'), m(4, 'ground crew') + 10], [0, 1])}>POGOS BACK IN · <tspan fill={C.laranja}>TAXI HOME</tspan></T>
        <Ilu />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 13. por que não um trem normal ----------
const S13: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('porque', i, p);
  const itens: [string, string][] = [['LANDING GEAR', 'Landing gear'], ['STRONGER STRUCTURE', 'stronger structure'], ['EASIER WING', 'easier wing']];
  const nIt = itens.filter((it) => g >= m(3, it[1])).length;
  const desce = nIt * 7 * L(g, [ts[3], ts[3] + 120], [0, 1]);
  const t = g / 30;
  const tr = g >= ts[4];
  return (
    <AbsoluteFill>
      <Mundo g={g} amb={tr ? 'estudio' : 'ceu'} cam={tr ? [[Math.cos(0.9 + t * 0.03) * 32, 3, Math.sin(0.9 + t * 0.03) * 32], [0, 1.8, 0], 30] : [[26, 3 + desce * 0.4, 22], [0, -desce * 0.6, 0], 34]} av={{ p: [0, tr ? 0 : -desce, 0], r: [0, 0, tr ? 0 : -0.05 * Math.min(1, desce)] }} />
      <AbsoluteFill style={{ background: 'linear-gradient(90deg, rgba(4,8,14,.75) 0%, rgba(4,8,14,.2) 55%, rgba(4,8,14,0) 100%)' }} />
      <Fx>
        {!tr && <g>
          <T x={110} y={150} s={64} w={900} op={pop(g, 4)}>WHY NOT <tspan fill={C.laranja}>NORMAL GEAR?</tspan></T>
          <T x={110} y={220} s={40} w={800} op={L(g, [m(1, 'every pound'), m(1, 'every pound') + 10], [0, 1])}>EVERY POUND <tspan fill={C.vermelho}>COSTS ALTITUDE</tspan></T>
          <g opacity={janela(g, ts[2], ts[3])}><T x={110} y={420} s={46} w={900}>ITS ONLY DEFENSE IN THE 1950s:</T><T x={110} y={490} s={46} w={900} cor={C.laranja}>FLY HIGHER THAN ANYTHING</T></g>
          {itens.map((it, i) => <g key={it[0]} opacity={L(g, [m(3, it[1]), m(3, it[1]) + 8], [0, 1])}><rect x={110} y={400 + i * 110} width={600} height={84} rx={14} fill="rgba(13,20,28,.92)" stroke={C.vermelho} strokeWidth={3} /><T x={140} y={456 + i * 110} s={38} w={800}>+ {it[0]}</T></g>)}
          <T x={110} y={800} s={44} w={900} cor={C.vermelho} op={L(g, [m(3, 'into reach'), m(3, 'into reach') + 10], [0, 1])}>= PULLED DOWN INTO REACH</T>
        </g>}
        {tr && <g>
          <T x={960} y={160} s={70} w={900} a="middle" op={pop(g, ts[4] + 4)}>LOCKHEED'S <tspan fill={C.laranja}>TRADE</tspan></T>
          <T x={110} y={900} s={60} w={900} cor={C.verde} op={L(g, [m(4, 'brilliant'), m(4, 'brilliant') + 10], [0, 1])}>BRILLIANT AT 70,000 FT</T>
          <T x={1812} y={900} s={60} w={900} a="end" cor={C.vermelho} op={L(g, [m(4, 'dangerous'), m(4, 'dangerous') + 10], [0, 1])}>DANGEROUS AT 2</T>
        </g>}
        <Ilu />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 14. resultado ----------
const S14: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('resultado', i, p);
  const t = g / 30;
  const A = g < ts[2];
  const p = L(g, [ts[2] + 10, ts[3] + 60], [0, 1]);
  return (
    <AbsoluteFill>
      <Mundo g={g} amb="pista" off={t * 30} cam={A ? [[-12, 2.4, 18], [-8, 1.2, 0], 36] : [[20 - t * 0.4, 5, 30], [0, 1.6, 0], 32]} av={{ p: [0, 0.4, 0] }} car={A ? { p: [-15, 0, 3.2], giro: t * 90 } : null} />
      <AbsoluteFill style={{ background: 'rgba(3,6,10,.45)' }} />
      <Fx>
        {A && <g>
          <T x={960} y={200} s={70} w={900} a="middle" op={pop(g, 4)}>THE CAR WAS <tspan fill={C.verde}>THE FIX</tspan></T>
          <T x={960} y={290} s={44} w={900} a="middle" op={L(g, [ts[1], ts[1] + 12], [0, 1])}>SERIOUS LANDING ACCIDENTS: <tspan fill={C.verde}>NEARLY GONE</tspan></T>
        </g>}
        {!A && <g>
          <line x1={260} y1={720} x2={1660} y2={720} stroke="rgba(255,255,255,.35)" strokeWidth={4} />
          <line x1={260} y1={720} x2={260 + 1400 * p} y2={720} stroke={C.laranja} strokeWidth={8} />
          <circle cx={260} cy={720} r={14} fill={C.laranja} /><T x={260} y={790} s={44} w={900} a="middle">1955</T><T x={260} y={680} s={26} mono a="middle" cor="#c9d2dc">FIRST FLIGHT</T>
          <g opacity={L(g, [m(2, 'obsolete'), m(2, 'obsolete') + 10], [0, 1])}><line x1={560} y1={690} x2={560} y2={750} stroke={C.vermelho} strokeWidth={4} /><T x={560} y={800} s={26} mono a="middle" cor={C.vermelho}>"OBSOLETE IN A FEW YEARS"</T></g>
          <g opacity={L(g, [ts[3], ts[3] + 10], [0, 1])}><circle cx={1660} cy={720} r={14} fill={C.verde} /><T x={1660} y={790} s={44} w={900} a="middle">TODAY</T><T x={1660} y={680} s={26} mono a="middle" cor={C.verde}>STILL FLYING</T></g>
          <T x={960} y={300} s={120} w={900} a="middle" cor={C.laranja} op={L(g, [ts[3], ts[3] + 10], [0, 1])}>{Math.round(L(g, [ts[3], ts[3] + 30], [0, 70]))} YEARS</T>
        </g>}
        <Ilu />
      </Fx>
    </AbsoluteFill>
  );
};

// ---------- 15. final ----------
const S15: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('final', i, p);
  const t = g / 30;
  if (g < ts[2]) {
    return (
      <AbsoluteFill>
        <Mundo g={g} amb="pista" off={t * 44} cam={[[-6 + t * 0.4, 4.2, 36], [-6, 1.5, 0], 28]} av={{ p: [0, 0.4 * FT, 0] }} car={{ p: [-17, 0, 3.2], giro: t * 122 }} />
        <Fx>
          <T x={960} y={200} s={70} w={900} a="middle" op={L(g, [m(0, 'nobody is racing'), m(0, 'nobody is racing') + 10], [0, 1])}>NOBODY IS <tspan fill={C.laranja}>RACING</tspan></T>
          <T x={960} y={270} s={40} w={800} a="middle" op={L(g, [ts[1], ts[1] + 10], [0, 1])}>A SECOND PILOT · COUNTING DOWN <tspan fill={U.amarelo}>THE LAST 2 FEET</tspan></T>
          <Ilu />
        </Fx>
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ background: '#05080c' }}>
      <Mundo g={g} amb="estudio" cam={[[-34, 2.0, 12], [0, 1.6, 0], 30]} av={{}} bloom={0.9} />
      <AbsoluteFill style={{ background: 'rgba(3,6,10,.55)' }} />
      <Fx>
        <T x={960} y={330} s={34} mono a="middle" cor={C.laranja} op={pop(g, ts[2] + 4)}>NEXT ON CROSSWIND</T>
        <T x={960} y={440} s={84} w={900} a="middle" op={L(g, [m(2, 'The fastest'), m(2, 'The fastest') + 10], [0, 1])}>THE SR-71 COULDN'T</T>
        <T x={960} y={540} s={84} w={900} a="middle" cor={C.vermelho} op={L(g, [m(2, 'The fastest') + 10, m(2, 'The fastest') + 20], [0, 1])}>START ITSELF</T>
        <g opacity={L(g, [m(2, 'two car engines'), m(2, 'two car engines') + 10], [0, 1])}>
          {[-1, 1].map((s) => <g key={s} transform={`translate(${960 + s * 200},700)`}><rect x={-140} y={-60} width={280} height={120} rx={16} fill="rgba(13,20,28,.9)" stroke={C.laranja} strokeWidth={4} /><T x={0} y={20} s={58} w={900} a="middle" cor={C.laranja}>V8</T></g>)}
        </g>
      </Fx>
    </AbsoluteFill>
  );
};

const CENAS: Record<string, React.FC<CenaProps>> = { pista: S1, titulo: S2, altitude: S3, asa: S4, canto: S5, bicicleta: S6, flutua: S7, cego: S8, dois: S9, carro: S10, chamada: S11, tombo: S12, porque: S13, resultado: S14, final: S15 };
type Bloco = { cena: string; ini: number; fim: number; falas: Fala[] };

const DEST = ['U-2', 'car', 'Camaro', 'sports', 'feet', 'foot', 'Inches', 'rudder', '70,000', 'helmet', 'glider', 'wings', 'wing', 'coffin', 'corner', 'stall', 'stalls', 'bicycle', 'pogos', 'floats', 'ground', 'effect', 'wingman', 'mobile', 'pilot', 'titanium', 'altitude', 'trade', 'subscribe', 'SR-71'];
const ESCRITA: [RegExp, string][] = [[/U two/g, 'U-2'], [/nineteen fifties/g, '1950s'], [/nineteen fifty five/g, '1955'], [/Seventy thousand feet/g, '70,000 feet'], [/seventy thousand feet/g, '70,000 feet']];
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
        const dest = DEST.some((d) => p.replace(/[.,!?…]/g, '').toLowerCase() === d.toLowerCase());
        return <span key={i} style={{ display: 'inline-block', marginRight: 14, color: dest ? C.laranja : C.texto, opacity: 0.22 + 0.78 * s, transform: `translateY(${(1 - s) * 12}px)` }}>{p}</span>;
      })}
    </div>
  );
};

export const CW04_FRAMES = Math.ceil((tempos as any).total * 30);
export const Crosswind04_3D: React.FC<{ n?: number }> = () => {
  const f = useCurrentFrame();
  const X = 10;
  const blocos = (tempos as any).blocos as Bloco[];
  const falas = blocos.flatMap((b) => b.falas);
  // só uma cena 3D por vez (o crossfade é feito com um véu escuro curto)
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
