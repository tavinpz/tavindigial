import React, { useMemo } from 'react';
import { useThree } from '@react-three/fiber';
import * as THREE from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { Bloom, DepthOfField, EffectComposer, Noise, SMAA, ToneMapping, Vignette } from '@react-three/postprocessing';
import { BlendFunction, ToneMappingMode } from 'postprocessing';

// pós-produção: brilho nas luzes, vinheta e grão de filme
export const Pos: React.FC<{ bloom?: number; foco?: number; desfoque?: number }> = ({ bloom = 0.6, foco, desfoque = 3 }) => (
  <EffectComposer multisampling={0}>
    <SMAA />
    {foco !== undefined ? <DepthOfField focusDistance={0} focalLength={0.02} bokehScale={desfoque} worldFocusDistance={foco} worldFocusRange={14} /> : <></>}
    <Bloom intensity={bloom} luminanceThreshold={0.75} luminanceSmoothing={0.2} mipmapBlur />
    <Vignette offset={0.28} darkness={0.62} />
    <ToneMapping mode={ToneMappingMode.ACES_FILMIC} />
    <Noise premultiply blendFunction={BlendFunction.SOFT_LIGHT} opacity={0.3} />
  </EffectComposer>
);

// ===== Crosswind #04 · peças 3D (metros). Avião: nariz para +X, cima +Y, asa direita para +Z. Chão em y = 0. =====

// ---------- geometria: asa por seções (perfil NACA simétrico) ----------
type Sec = { x: number; y: number; z: number; c: number; t: number };
const naca = (x: number, t: number) => 5 * t * (0.2969 * Math.sqrt(x) - 0.126 * x - 0.3516 * x * x + 0.2843 * x ** 3 - 0.1036 * x ** 4);
function loft(secs: Sec[], eixo: 'y' | 'z', N = 28): THREE.BufferGeometry {
  // pontos do perfil: do bordo de fuga por cima até o ataque e volta por baixo
  const xs: number[] = [];
  for (let i = 0; i <= N; i++) { const a = (i / N) * Math.PI; xs.push((1 - Math.cos(a)) / 2); }
  const prof: [number, number][] = [];
  for (let i = N; i >= 0; i--) prof.push([xs[i], naca(xs[i], 1)]);
  for (let i = 1; i < N; i++) prof.push([xs[i], -naca(xs[i], 1)]);
  const M = prof.length;
  const pos: number[] = [];
  secs.forEach((s) => prof.forEach(([u, v]) => {
    const px = s.x - u * s.c; // ataque em s.x, fuga em s.x - c
    const th = v * s.t * s.c;
    if (eixo === 'y') pos.push(px, s.y + th, s.z); else pos.push(px, s.y, s.z + th);
  }));
  const idx: number[] = [];
  for (let k = 0; k < secs.length - 1; k++) for (let i = 0; i < M; i++) {
    const a = k * M + i, b = k * M + ((i + 1) % M), c = (k + 1) * M + i, d = (k + 1) * M + ((i + 1) % M);
    idx.push(a, c, b, b, c, d);
  }
  // tampas
  [0, secs.length - 1].forEach((k, j) => { const cx = pos.length / 3; const s = secs[k]; pos.push(s.x - s.c * 0.45, s.y, s.z); for (let i = 0; i < M; i++) { const a = k * M + i, b = k * M + ((i + 1) % M); if (j) idx.push(cx, b, a); else idx.push(cx, a, b); } });
  const uv: number[] = [];
  secs.forEach((_, k) => prof.forEach(([u2], i) => uv.push(i < M / 2 ? u2 : u2, k / (secs.length - 1))));
  uv.push(0.45, 0, 0.45, 1);
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx); g.computeVertexNormals();
  return g;
}

// texturas de painel (linhas de chapa, rebites, sujeira leve) — dão escala de avião real
const texCache: Record<string, THREE.CanvasTexture> = {};
export const texPainel = (tipo: 'fus' | 'asa') => {
  if (texCache[tipo]) return texCache[tipo];
  const c = document.createElement('canvas'); c.width = 2048; c.height = 1024;
  const x = c.getContext('2d')!;
  x.fillStyle = '#2a2e34'; x.fillRect(0, 0, 2048, 1024);
  for (let i = 0; i < 9000; i++) { const v = 34 + Math.random() * 22; x.fillStyle = `rgba(${v},${v + 2},${v + 5},0.35)`; x.fillRect(Math.random() * 2048, Math.random() * 1024, 3, 3); }
  for (let i = 0; i < 40; i++) { x.fillStyle = `rgba(${Math.random() < 0.5 ? '20,22,26' : '62,66,72'},0.12)`; x.fillRect(Math.random() * 2048, Math.random() * 1024, 60 + Math.random() * 300, 30 + Math.random() * 160); }
  x.strokeStyle = 'rgba(10,11,13,0.85)'; x.lineWidth = 2.2;
  if (tipo === 'fus') {
    // anéis ao longo da fuselagem (v) e algumas emendas longitudinais (u)
    [0.06, 0.13, 0.2, 0.27, 0.36, 0.44, 0.52, 0.6, 0.68, 0.76, 0.84, 0.92].forEach((v) => { x.beginPath(); x.moveTo(0, v * 1024); x.lineTo(2048, v * 1024); x.stroke(); });
    [0.25, 0.5, 0.75].forEach((u) => { x.beginPath(); x.moveTo(u * 2048, 0); x.lineTo(u * 2048, 1024); x.stroke(); });
    // portas de inspeção
    for (let i = 0; i < 16; i++) { const px = Math.random() * 2048, py = 100 + Math.random() * 820; x.strokeRect(px, py, 50 + Math.random() * 80, 30 + Math.random() * 40); }
  } else {
    [0.18, 0.38, 0.6, 0.8].forEach((v) => { x.beginPath(); x.moveTo(0, v * 1024); x.lineTo(2048, v * 1024); x.stroke(); });
    [0.12, 0.3, 0.7, 0.88].forEach((u) => { x.beginPath(); x.moveTo(u * 2048, 0); x.lineTo(u * 2048, 1024); x.stroke(); });
  }
  x.fillStyle = 'rgba(150,156,164,0.25)';
  for (let i = 0; i < 2500; i++) x.fillRect(Math.random() * 2048, Math.random() * 1024, 2, 2);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = t.wrapT = THREE.RepeatWrapping;
  texCache[tipo] = t; return t;
};
const espelha = (s: Sec[]) => [...s].reverse().map((q) => ({ ...q, z: -q.z })).concat(s);

// ---------- materiais ----------
export const useMat = () => useMemo(() => ({
  pintura: new THREE.MeshPhysicalMaterial({ color: '#ffffff', map: texPainel('fus'), metalness: 0.25, roughness: 0.55, clearcoat: 0.15, clearcoatRoughness: 0.6 }),
  pinturaAsa: new THREE.MeshPhysicalMaterial({ color: '#ffffff', map: texPainel('asa'), metalness: 0.25, roughness: 0.55, clearcoat: 0.15, clearcoatRoughness: 0.6, side: THREE.DoubleSide }),
  escuro: new THREE.MeshStandardMaterial({ color: '#0d0f12', metalness: 0.3, roughness: 0.6 }),
  vidro: new THREE.MeshPhysicalMaterial({ color: '#1d3a52', metalness: 0.2, roughness: 0.05, clearcoat: 1, transparent: true, opacity: 0.88 }),
  metal: new THREE.MeshStandardMaterial({ color: '#b9c1c9', metalness: 0.9, roughness: 0.28 }),
  pneu: new THREE.MeshStandardMaterial({ color: '#121314', metalness: 0, roughness: 0.85 }),
  titanio: new THREE.MeshStandardMaterial({ color: '#c8ccd0', metalness: 1, roughness: 0.32 }),
  vermelho: new THREE.MeshStandardMaterial({ color: '#8e1d1d', metalness: 0.2, roughness: 0.5 }),
}), []);

// decalques (texto/insígnia em canvas, fundo transparente)
const decCache: Record<string, THREE.CanvasTexture> = {};
const decal = (tipo: 'estrela' | 'usaf' | 'bb' | 'nostep') => {
  if (decCache[tipo]) return decCache[tipo];
  const c = document.createElement('canvas'); const x = c.getContext('2d')!;
  if (tipo === 'estrela') {
    c.width = 512; c.height = 256;
    x.fillStyle = '#6f757c';
    x.fillRect(96, 104, 320, 48);
    x.beginPath(); x.arc(256, 128, 84, 0, Math.PI * 2); x.fill();
    x.fillStyle = '#2a2e34'; x.beginPath();
    for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i * Math.PI) / 5, r = i % 2 ? 26 : 66; x.lineTo(256 + r * Math.cos(a), 128 + r * Math.sin(a)); }
    x.fill();
  } else if (tipo === 'usaf') {
    c.width = 1024; c.height = 128; x.fillStyle = '#7a8087'; x.font = 'bold 86px Arial'; x.textBaseline = 'middle'; x.fillText('U.S. AIR FORCE', 20, 66);
  } else if (tipo === 'bb') {
    c.width = 256; c.height = 256; x.fillStyle = '#80868d'; x.font = 'bold 150px Arial'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('BB', 128, 120);
  } else {
    c.width = 512; c.height = 64; x.fillStyle = '#9a2a2a'; x.font = 'bold 40px Arial'; x.textBaseline = 'middle'; x.fillText('NO STEP', 10, 34);
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; decCache[tipo] = t; return t;
};
const Decal: React.FC<{ tipo: 'estrela' | 'usaf' | 'bb' | 'nostep'; pos: [number, number, number]; tam: [number, number]; lado: 1 | -1; rotX?: number }> = ({ tipo, pos, tam, lado, rotX = 0 }) => (
  <mesh position={pos} rotation={[rotX, lado > 0 ? 0 : Math.PI, 0]}>
    <planeGeometry args={tam} />
    <meshStandardMaterial map={decal(tipo)} transparent depthWrite={false} roughness={0.6} metalness={0.1} polygonOffset polygonOffsetFactor={-2} />
  </mesh>
);

// ---------- o U-2S ----------
export const U2_ALT = 1.42; // altura do eixo da fuselagem quando apoiado nas rodas
export const U2Model: React.FC<{ pogos?: number; destaque?: { asa?: number; rodas?: number; pogos?: number; skid?: number } ; giroRoda?: number }> = ({ pogos = 0, destaque = {}, giroRoda = 0 }) => {
  const m = useMat();
  const geo = useMemo(() => {
    // fuselagem (torno em volta de Y, depois deitada em X)
    const perfil: [number, number][] = [[0, 0], [0.02, 0.16], [0.06, 0.34], [0.12, 0.5], [0.2, 0.62], [0.32, 0.7], [0.48, 0.72], [0.64, 0.66], [0.8, 0.52], [0.92, 0.38], [1, 0.3]];
    const L = 19.2;
    const lat = new THREE.LatheGeometry(perfil.map(([s, r]) => new THREE.Vector2(r, L / 2 - s * L)), 48);
    lat.rotateZ(-Math.PI / 2); // eixo Y -> X (nariz em +X)
    lat.scale(1, 1.18, 1);
    const asa = loft(espelha([
      { x: 2.4, y: 0.05, z: 0.6, c: 3.3, t: 0.15 }, { x: 1.95, y: 0.08, z: 6, c: 2.55, t: 0.13 },
      { x: 1.35, y: 0.14, z: 12, c: 1.7, t: 0.11 }, { x: 1.0, y: 0.2, z: 15.6, c: 1.25, t: 0.1 },
    ]), 'y');
    const estab = loft(espelha([{ x: -6.6, y: 0.35, z: 0.3, c: 2.0, t: 0.1 }, { x: -7.5, y: 0.38, z: 3.3, c: 1.0, t: 0.09 }]), 'y');
    const deriva = loft([{ x: -5.6, y: 0.5, z: 0, c: 3.2, t: 0.1 }, { x: -7.0, y: 2.6, z: 0, c: 2.2, t: 0.09 }, { x: -7.9, y: 4.3, z: 0, c: 1.5, t: 0.08 }]
      .map((s) => s), 'z');
    // deriva usa y como posição da seção e espessura em z
    return { lat, asa, estab, deriva };
  }, []);
  const roda = (x: number, z: number, r: number, w: number, key: string) => (
    <group key={key} position={[x, r, z]} rotation={[0, 0, -giroRoda]}>
      <mesh rotation={[Math.PI / 2, 0, 0]} castShadow><cylinderGeometry args={[r, r, w, 32]} /><primitive object={m.pneu} attach="material" /></mesh>
      <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[r * 0.55, r * 0.55, w * 1.04, 24]} /><primitive object={m.metal} attach="material" /></mesh>
    </group>
  );
  const realce = (v = 0) => v > 0 ? <meshBasicMaterial color="#ff8a2a" transparent opacity={0.55 * v} depthWrite={false} /> : null;
  return (
    <group>
      <group position={[0, U2_ALT, 0]}>
        <mesh geometry={geo.lat} castShadow receiveShadow material={m.pintura} />
        <mesh geometry={geo.asa} castShadow receiveShadow material={m.pinturaAsa} />
        {destaque.asa ? <mesh geometry={geo.asa} scale={1.002}>{realce(destaque.asa)}</mesh> : null}
        <mesh geometry={geo.estab} castShadow material={m.pinturaAsa} />
        <mesh geometry={geo.deriva} castShadow material={m.pinturaAsa} />
        {/* cabine */}
        <mesh position={[5.7, 0.66, 0]} scale={[1.5, 0.42, 0.5]}><sphereGeometry args={[1, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2]} /><primitive object={m.vidro} attach="material" /></mesh>
        <mesh position={[5.7, 0.66, 0]} scale={[1.52, 0.06, 0.52]}><cylinderGeometry args={[1, 1, 1, 32]} /><primitive object={m.escuro} attach="material" /></mesh>
        {/* entradas de ar */}
        {[-1, 1].map((s) => <mesh key={s} position={[3.4, 0.1, s * 0.62]} rotation={[0, 0, Math.PI / 2]} scale={[0.42, 1, 0.3]} castShadow><capsuleGeometry args={[1, 3.2, 8, 24]} /><primitive object={m.pintura} attach="material" /></mesh>)}
        {[-1, 1].map((s) => <mesh key={'b' + s} position={[5.05, 0.1, s * 0.8]} rotation={[0, Math.PI / 2, 0]}><circleGeometry args={[0.24, 20]} /><primitive object={m.escuro} attach="material" /></mesh>)}
        {/* bocal */}
        <mesh position={[-9.65, 0.02, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.3, 0.34, 0.25, 24, 1, true]} /><primitive object={m.escuro} attach="material" /></mesh>
        {/* sapatas de titânio nas pontas */}
        {[-1, 1].map((s) => <mesh key={'sk' + s} position={[0.45, 0.04, s * 15.75]} scale={[0.9, 0.1, 0.12]}><sphereGeometry args={[1, 16, 8]} />{destaque.skid ? <meshStandardMaterial color="#ff8a2a" emissive="#ff8a2a" emissiveIntensity={0.6 * destaque.skid} metalness={0.8} roughness={0.3} /> : <primitive object={m.titanio} attach="material" />}</mesh>)}
        {/* superpods (U-2S): casulos de sensores nas asas */}
        {[-1, 1].map((s) => <mesh key={'sp' + s} position={[1.0, -0.05, s * 4.6]} rotation={[0, 0, Math.PI / 2]} scale={[0.34, 1, 0.34]} castShadow><capsuleGeometry args={[1, 6.2, 10, 28]} /><primitive object={m.pintura} attach="material" /></mesh>)}
        {/* carenagem dorsal (antena) */}
        <mesh position={[0.2, 0.74, 0]} rotation={[0, 0, Math.PI / 2]} scale={[0.1, 1, 0.16]} castShadow><capsuleGeometry args={[1, 4.0, 8, 24]} /><primitive object={m.pintura} attach="material" /></mesh>
        {/* sonda de pitot no nariz */}
        <mesh position={[10.1, 0, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.02, 0.03, 1.1, 8]} /><primitive object={m.metal} attach="material" /></mesh>
        {/* antenas de lâmina na barriga */}
        {[2.2, -1.5, -4].map((x) => <mesh key={'an' + x} position={[x, -0.86, 0]} rotation={[0, 0, -0.35]}><boxGeometry args={[0.22, 0.14, 0.02]} /><primitive object={m.escuro} attach="material" /></mesh>)}
        {/* luzes de navegação nas pontas */}
        <mesh position={[0.95, 0.2, 15.65]}><sphereGeometry args={[0.07, 10, 6]} /><meshStandardMaterial color="#3dff7a" emissive="#3dff7a" emissiveIntensity={4} /></mesh>
        <mesh position={[0.95, 0.2, -15.65]}><sphereGeometry args={[0.07, 10, 6]} /><meshStandardMaterial color="#ff3030" emissive="#ff3030" emissiveIntensity={4} /></mesh>
        <mesh position={[-1, 0.86, 0]}><sphereGeometry args={[0.06, 10, 6]} /><meshStandardMaterial color="#ff3030" emissive="#ff3030" emissiveIntensity={4 * (0.5 + 0.5 * Math.sin(giroRoda * 0.7))} /></mesh>
        {/* anel do escapamento (calor) */}
        <mesh position={[-9.75, 0.02, 0]} rotation={[0, 0, Math.PI / 2]}><torusGeometry args={[0.31, 0.035, 8, 24]} /><meshStandardMaterial color="#6b4a3a" metalness={0.8} roughness={0.35} /></mesh>
        {/* decalques nos dois lados */}
        {([1, -1] as const).map((l) => <group key={'dc' + l}>
          <Decal tipo="estrela" pos={[-6.2, 0.05, l * 0.53]} tam={[1.4, 0.7]} lado={l} />
          <Decal tipo="usaf" pos={[2.0, 0.28, l * 0.86]} tam={[2.6, 0.32]} lado={l} />
          <Decal tipo="bb" pos={[-7.3, 2.4, l * 0.13]} tam={[1.0, 1.0]} lado={l} />
        </group>)}
        {[-1, 1].map((s) => <Decal key={'ns' + s} tipo="nostep" pos={[1.2, 0.2, s * 7]} tam={[1.6, 0.2]} lado={1} rotX={-Math.PI / 2} />)}
        {/* faixas vermelhas */}
        {[-1, 1].map((s) => <mesh key={'f' + s} position={[0.9, 0.17, s * 4]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[0.06, 6]} /><primitive object={m.vermelho} attach="material" /></mesh>)}
      </group>
      {/* trem principal (bicicleta): duas rodas lado a lado na frente, duas pequenas atrás */}
      <mesh position={[3.1, 0.75, 0]} castShadow><boxGeometry args={[0.16, 0.9, 0.16]} /><primitive object={m.metal} attach="material" /></mesh>
      <mesh position={[3.3, 1.05, 0]}><sphereGeometry args={[0.09, 12, 8]} /><meshStandardMaterial color="#fff" emissive="#fff2d0" emissiveIntensity={5} /></mesh>
      {roda(3.1, -0.2, 0.44, 0.22, 'm1')}{roda(3.1, 0.2, 0.44, 0.22, 'm2')}
      <mesh position={[-6.4, 0.55, 0]} castShadow><boxGeometry args={[0.1, 0.6, 0.1]} /><primitive object={m.metal} attach="material" /></mesh>
      {roda(-6.4, -0.12, 0.22, 0.1, 't1')}{roda(-6.4, 0.12, 0.22, 0.1, 't2')}
      {destaque.rodas ? [3.1, -6.4].map((x) => <mesh key={x} position={[x, 0.44, 0]}><sphereGeometry args={[x > 0 ? 0.8 : 0.5, 24, 12]} />{realce(destaque.rodas)}</mesh>) : null}
      {/* pogos */}
      {pogos > 0 && [-1, 1].map((s) => <group key={s} position={[1.0, 0, s * 6.8]} scale={[1, pogos, 1]}>
        <mesh position={[0, 0.82, 0]} castShadow><cylinderGeometry args={[0.05, 0.05, 1.3, 12]} /><primitive object={m.metal} attach="material" /></mesh>
        <mesh position={[0, 0.2, 0]} rotation={[Math.PI / 2, 0, 0]} castShadow><cylinderGeometry args={[0.2, 0.2, 0.1, 20]} /><primitive object={m.pneu} attach="material" /></mesh>
        {destaque.pogos ? <mesh position={[0, 0.7, 0]}><sphereGeometry args={[0.7, 16, 8]} />{realce(destaque.pogos)}</mesh> : null}
      </group>)}
    </group>
  );
};

// ---------- o carro (esportivo de perseguição, ~4,8 m) ----------
export const CarroModel: React.FC<{ t: number; cor?: string; giro?: number }> = ({ t, cor = '#b3261e', giro = 0 }) => {
  const geo = useMemo(() => {
    const s = new THREE.Shape();
    s.moveTo(-2.4, 0.32); s.lineTo(-2.45, 0.78); s.quadraticCurveTo(-2.3, 0.98, -1.6, 1.02);
    s.lineTo(-0.7, 1.32); s.quadraticCurveTo(0.1, 1.42, 0.7, 1.28); s.lineTo(1.4, 0.98);
    s.quadraticCurveTo(2.35, 0.9, 2.45, 0.7); s.lineTo(2.42, 0.35); s.quadraticCurveTo(2.3, 0.24, 2.0, 0.24); s.lineTo(-2.2, 0.24); s.quadraticCurveTo(-2.4, 0.24, -2.4, 0.32);
    const corpo = new THREE.ExtrudeGeometry(s, { depth: 1.7, bevelEnabled: true, bevelThickness: 0.12, bevelSize: 0.1, bevelSegments: 5, curveSegments: 16 });
    corpo.translate(0, 0, -0.85);
    const v = new THREE.Shape();
    v.moveTo(-1.45, 1.03); v.lineTo(-0.68, 1.29); v.quadraticCurveTo(0.1, 1.38, 0.62, 1.26); v.lineTo(1.25, 1.0); v.lineTo(-1.45, 1.03);
    const vidro = new THREE.ExtrudeGeometry(v, { depth: 1.5, bevelEnabled: true, bevelThickness: 0.06, bevelSize: 0.06, bevelSegments: 3 });
    vidro.translate(0, 0.02, -0.75);
    return { corpo, vidro };
  }, []);
  const tinta = useMemo(() => new THREE.MeshPhysicalMaterial({ color: cor, metalness: 0.55, roughness: 0.28, clearcoat: 1, clearcoatRoughness: 0.08 }), [cor]);
  const m = useMat();
  const pisca = Math.sin(t * 14) > 0;
  return (
    <group>
      <mesh geometry={geo.corpo} material={tinta} castShadow receiveShadow />
      <mesh geometry={geo.vidro} castShadow><meshPhysicalMaterial color="#0c151d" metalness={0.3} roughness={0.05} clearcoat={1} /></mesh>
      {[[-1.55, 1], [1.5, 1]].flatMap(([x]) => [-0.86, 0.86].map((z) => (
        <group key={`${x}${z}`} position={[x, 0.36, z]} rotation={[0, 0, -giro]}>
          <mesh rotation={[Math.PI / 2, 0, 0]} castShadow><cylinderGeometry args={[0.36, 0.36, 0.28, 28]} /><primitive object={m.pneu} attach="material" /></mesh>
          <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.24, 0.24, 0.3, 10]} /><primitive object={m.metal} attach="material" /></mesh>
        </group>
      )))}
      <mesh position={[-2.25, 1.08, 0]} castShadow material={tinta}><boxGeometry args={[0.35, 0.05, 1.7]} /></mesh>
      {[-0.7, 0.7].map((z) => <mesh key={'pe' + z} position={[-2.2, 0.98, z]}><boxGeometry args={[0.1, 0.16, 0.06]} /><meshStandardMaterial color="#111" /></mesh>)}
      {[-1, 1].map((s) => <mesh key={'rv' + s} position={[0.95, 1.08, s * 0.98]}><boxGeometry args={[0.16, 0.1, 0.12]} /><meshStandardMaterial color="#111" /></mesh>)}
      <mesh position={[2.46, 0.5, 0]}><boxGeometry args={[0.05, 0.16, 1.2]} /><meshStandardMaterial color="#090a0b" roughness={0.6} /></mesh>
      {[-1, 1].map((s) => <mesh key={'pt' + s} position={[0.1, 0.72, s * 0.97]}><boxGeometry args={[1.5, 0.012, 0.005]} /><meshStandardMaterial color="#1a0605" /></mesh>)}
      <mesh position={[-1.6, 1.4, 0.4]}><cylinderGeometry args={[0.008, 0.008, 0.7, 6]} /><meshStandardMaterial color="#111" /></mesh>
      {/* barra de luz âmbar */}
      <mesh position={[-0.2, 1.46, 0]}><boxGeometry args={[0.26, 0.09, 1.1]} /><meshStandardMaterial color="#222" /></mesh>
      {[-0.3, 0.3].map((z, i) => <mesh key={z} position={[-0.2, 1.52, z]}><boxGeometry args={[0.22, 0.08, 0.42]} /><meshStandardMaterial color="#ffb020" emissive="#ffb020" emissiveIntensity={(pisca ? i : 1 - i) ? 4 : 0.2} /></mesh>)}
      <pointLight position={[-0.2, 1.8, 0]} color="#ffb020" intensity={pisca ? 6 : 2} distance={8} />
      {/* faróis e lanternas */}
      {[-0.6, 0.6].map((z) => <mesh key={'h' + z} position={[2.5, 0.72, z]}><sphereGeometry args={[0.1, 12, 8]} /><meshStandardMaterial color="#fff" emissive="#fff6d6" emissiveIntensity={3} /></mesh>)}
      {[-0.6, 0.6].map((z) => <mesh key={'l' + z} position={[-2.52, 0.74, z]}><boxGeometry args={[0.04, 0.1, 0.36]} /><meshStandardMaterial color="#ff2222" emissive="#ff2222" emissiveIntensity={2} /></mesh>)}
    </group>
  );
};

// ---------- ambiente ----------
export const Ambiente: React.FC<{ estudio?: boolean }> = ({ estudio }) => {
  const { gl, scene } = useThree();
  useMemo(() => {
    gl.toneMapping = THREE.NoToneMapping; gl.toneMappingExposure = estudio ? 1.0 : 1.05;
    gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFSoftShadowMap;
    gl.outputColorSpace = THREE.SRGBColorSpace;
    const pm = new THREE.PMREMGenerator(gl);
    scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
    (scene as any).environmentIntensity = estudio ? 0.55 : 0.35;
  }, [gl, scene, estudio]);
  return null;
};

const texPista = (() => {
  let cache: THREE.CanvasTexture | null = null;
  return () => {
    if (cache) return cache;
    const c = document.createElement('canvas'); c.width = 1024; c.height = 256;
    const x = c.getContext('2d')!;
    x.fillStyle = '#3a3d41'; x.fillRect(0, 0, 1024, 256);
    for (let i = 0; i < 26000; i++) { const v = 40 + Math.random() * 40; x.fillStyle = `rgba(${v},${v},${v + 3},0.5)`; x.fillRect(Math.random() * 1024, Math.random() * 256, 1.6, 1.6); }
    for (let i = 0; i < 18; i++) { x.fillStyle = 'rgba(20,20,22,0.18)'; x.fillRect(Math.random() * 1024, 90 + Math.random() * 76, 80 + Math.random() * 200, 3 + Math.random() * 8); }
    x.fillStyle = '#e9ecee'; x.fillRect(0, 10, 1024, 6); x.fillRect(0, 240, 1024, 6);
    x.fillRect(0, 124, 520, 8);
    for (let i = 0; i < 14; i++) { x.fillStyle = `rgba(12,12,13,${0.18 + Math.random() * 0.25})`; const y0 = 100 + Math.random() * 60; x.fillRect(Math.random() * 900, y0, 120 + Math.random() * 380, 2 + Math.random() * 3); x.fillRect(Math.random() * 900, y0 + 6, 100 + Math.random() * 300, 2 + Math.random() * 2); }
    cache = new THREE.CanvasTexture(c); cache.wrapS = THREE.RepeatWrapping; cache.colorSpace = THREE.SRGBColorSpace; cache.anisotropy = 8;
    return cache;
  };
})();

// pista: 45 m de largura em Z, infinita em X; off = deslocamento em metros (movimento)
export const Pista: React.FC<{ off: number; ceu?: 'tarde' | 'noite' }> = ({ off, ceu = 'tarde' }) => {
  const tex = texPista();
  tex.repeat.set(3000 / 60, 1); tex.offset.x = (off / 60) % 1;
  const montes = useMemo(() => {
    const g = new THREE.BufferGeometry(); const p: number[] = []; const n = 120;
    for (let i = 0; i <= n; i++) { const a = -Math.PI * 0.95 + (i / n) * Math.PI * 1.9; const h = 60 + 70 * Math.abs(Math.sin(i * 0.37) * Math.cos(i * 0.13)) + 25 * Math.sin(i * 1.7); const R = 2400; p.push(Math.cos(a) * R, 0, Math.sin(a) * R, Math.cos(a) * R, h, Math.sin(a) * R); }
    const idx: number[] = []; for (let i = 0; i < n; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
    g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
  }, []);
  const skyMat = useMemo(() => new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { a: { value: new THREE.Color(ceu === 'tarde' ? '#0b1a2e' : '#03060c') }, b: { value: new THREE.Color(ceu === 'tarde' ? '#3c6690' : '#0d1a2c') }, h: { value: new THREE.Color(ceu === 'tarde' ? '#f0a160' : '#2a3e58') } },
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: 'uniform vec3 a; uniform vec3 b; uniform vec3 h; varying vec3 vP; void main(){ float y = vP.y; vec3 c = mix(h, b, smoothstep(0.0, 0.18, y)); c = mix(c, a, smoothstep(0.18, 0.7, y)); float sol = pow(max(0., dot(normalize(vP), normalize(vec3(-0.6,0.06,-0.8)))), 60.); c += vec3(1.,0.7,0.4)*sol*0.9; gl_FragColor = vec4(c,1.); }',
  }), [ceu]);
  const luzes = useMemo(() => Array.from({ length: 70 }, (_, i) => i * 30 - 600), []);
  return (
    <group>
      <mesh scale={4000} material={skyMat}><sphereGeometry args={[1, 32, 16]} /></mesh>
      <fog attach="fog" args={[ceu === 'tarde' ? '#6d6a72' : '#0a121c', 300, 2600]} />
      {[[-380, -260], [-150, -290], [240, -250], [560, -300]].map(([x, z], i) => <group key={'hg' + i} position={[x, 0, z]}>
        <mesh position={[0, 7, 0]} castShadow receiveShadow><boxGeometry args={[56, 14, 44]} /><meshStandardMaterial color="#39414a" roughness={0.9} /></mesh>
        <mesh position={[0, 14, 0]} rotation={[Math.PI / 2, 0, 0]} scale={[1, 1, 0.32]}><cylinderGeometry args={[28, 28, 44, 32, 1, false, -Math.PI / 2, Math.PI]} /><meshStandardMaterial color="#444c55" roughness={0.8} /></mesh>
        <mesh position={[0, 6, 22.05]}><planeGeometry args={[46, 12]} /><meshStandardMaterial color="#141a20" /></mesh>
        {[-18, 0, 18].map((dx) => <mesh key={dx} position={[dx, 12.6, 22.2]}><sphereGeometry args={[0.5, 8, 6]} /><meshStandardMaterial color="#fff" emissive="#ffd08a" emissiveIntensity={5} /></mesh>)}
      </group>)}
      <mesh geometry={montes}><meshStandardMaterial color="#1c2430" roughness={1} side={THREE.DoubleSide} /></mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 0]} receiveShadow><planeGeometry args={[6000, 6000]} /><meshStandardMaterial color="#2c3326" roughness={1} /></mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]} receiveShadow><planeGeometry args={[3000, 45]} /><meshStandardMaterial map={tex} roughness={0.82} metalness={0.05} /></mesh>
      {luzes.map((x) => [-23.5, 23.5].map((z) => { const xx = ((x - off) % 2100 + 2100) % 2100 - 600; return <mesh key={`${x}${z}`} position={[xx, 0.25, z]}><sphereGeometry args={[0.16, 10, 6]} /><meshStandardMaterial color="#fff3c8" emissive="#ffd27a" emissiveIntensity={3} /></mesh>; }))}
      <directionalLight position={[80, 30, 120]} intensity={ceu === 'tarde' ? 0.9 : 0.3} color="#9cc4ff" />
      <hemisphereLight args={[ceu === 'tarde' ? '#9db7d6' : '#40506a', '#3a2c22', ceu === 'tarde' ? 0.9 : 0.4]} />
      <directionalLight position={[-120, 45, -160]} intensity={ceu === 'tarde' ? 2.6 : 0.6} color="#ffc69a" castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-40} shadow-camera-right={40} shadow-camera-top={40} shadow-camera-bottom={-40} shadow-camera-near={1} shadow-camera-far={600} shadow-bias={-0.0004} />
    </group>
  );
};

// estúdio: fundo em degradê (cúpula), chão escuro levemente refletivo, luz de cima + recortes
export const Estudio: React.FC<{ cor?: string }> = ({ cor = '#ff8a2a' }) => {
  const cupula = useMemo(() => new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { c: { value: new THREE.Color(cor) } },
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: 'uniform vec3 c; varying vec3 vP; void main(){ float y = vP.y; vec3 base = mix(vec3(0.035,0.05,0.07), vec3(0.012,0.016,0.022), smoothstep(0.0,0.6,y)); float halo = pow(max(0., dot(vP, normalize(vec3(-0.2,0.15,-1.)))), 6.); gl_FragColor = vec4(base + c*halo*0.10 + vec3(0.25,0.45,0.7)*pow(max(0.,dot(vP,normalize(vec3(0.9,0.1,-0.5)))),8.)*0.06, 1.); }',
  }), [cor]);
  return (
    <group>
      <mesh scale={300} material={cupula}><sphereGeometry args={[1, 48, 24]} /></mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><circleGeometry args={[290, 64]} /><meshStandardMaterial color="#07090c" roughness={0.42} metalness={0.15} envMapIntensity={0.15} /></mesh>
      <ambientLight intensity={0.05} />
      <spotLight position={[4, 45, 8]} angle={0.42} penumbra={1} intensity={2400} decay={1.6} color="#eef4ff" castShadow shadow-mapSize={[2048, 2048]} shadow-bias={-0.0004} />
      <spotLight position={[-30, 9, -30]} angle={0.5} penumbra={1} intensity={140} decay={1.6} color={cor} />
      <spotLight position={[32, 8, -26]} angle={0.5} penumbra={1} intensity={260} decay={1.6} color="#7cc4ff" />
      <spotLight position={[0, 4, 40]} angle={0.5} penumbra={1} intensity={300} decay={1.6} color="#ffffff" />
    </group>
  );
};

// câmera: posição e alvo
export const Camera: React.FC<{ p: [number, number, number]; alvo: [number, number, number]; fov?: number }> = ({ p, alvo, fov = 32 }) => {
  const { camera } = useThree();
  camera.position.set(...p); camera.lookAt(...alvo);
  (camera as THREE.PerspectiveCamera).fov = fov; (camera as THREE.PerspectiveCamera).near = 0.1; (camera as THREE.PerspectiveCamera).far = 9000;
  camera.updateProjectionMatrix();
  return null;
};
