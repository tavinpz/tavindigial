import React, { useMemo } from 'react';
import * as THREE from 'three';
import { texPainel } from '../u2/tres';

// ===== Crosswind #06 · Learjet 60 (genérico, sem matrícula/pintura real). Metros. Nariz +X, cima +Y, asa direita +Z. =====
// Medidas públicas: comprimento 17,9 m · envergadura 13,3 m · altura 4,5 m · T-tail · 2 motores na fuselagem traseira.

type Sec = { x: number; y: number; z: number; c: number; t: number };
const naca = (x: number, t: number) => 5 * t * (0.2969 * Math.sqrt(x) - 0.126 * x - 0.3516 * x * x + 0.2843 * x ** 3 - 0.1036 * x ** 4);
// loft: seções de perfil; eixo = direção da espessura ('y' asa/estab, 'z' deriva). u0..u1 = trecho da corda usado (para separar o profundor)
export function loft(secs: Sec[], eixo: 'y' | 'z', N = 26, u0 = 0, u1 = 1): THREE.BufferGeometry {
  const xs: number[] = [];
  for (let i = 0; i <= N; i++) { const a = (i / N) * Math.PI; xs.push(u0 + (u1 - u0) * (1 - Math.cos(a)) / 2); }
  const prof: [number, number][] = [];
  for (let i = N; i >= 0; i--) prof.push([xs[i], naca(xs[i], 1)]);
  for (let i = 1; i < N; i++) prof.push([xs[i], -naca(xs[i], 1)]);
  const M = prof.length; const pos: number[] = [];
  secs.forEach((s) => prof.forEach(([u, v]) => {
    const px = s.x - u * s.c; const th = v * s.t * s.c;
    if (eixo === 'y') pos.push(px, s.y + th, s.z); else pos.push(px, s.y, s.z + th);
  }));
  const idx: number[] = [];
  for (let k = 0; k < secs.length - 1; k++) for (let i = 0; i < M; i++) {
    const a = k * M + i, b = k * M + ((i + 1) % M), c = (k + 1) * M + i, d = (k + 1) * M + ((i + 1) % M);
    idx.push(a, c, b, b, c, d);
  }
  [0, secs.length - 1].forEach((k, j) => { const cx = pos.length / 3; const s = secs[k]; pos.push(s.x - s.c * (u0 + u1) / 2, s.y, s.z); for (let i = 0; i < M; i++) { const a = k * M + i, b = k * M + ((i + 1) % M); if (j) idx.push(cx, b, a); else idx.push(cx, a, b); } });
  const uv: number[] = []; secs.forEach((_, k) => prof.forEach(([u]) => uv.push(u, k / (secs.length - 1)))); uv.push(0.5, 0, 0.5, 1);
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx); g.computeVertexNormals(); return g;
}
const espelha = (s: Sec[]) => [...s].reverse().map((q) => ({ ...q, z: -q.z })).concat(s);

// faixa da pintura (genérica): branco com faixa grafite e fio laranja da marca
const texFus = (() => {
  let cache: THREE.CanvasTexture | null = null;
  return () => {
    if (cache) return cache;
    const base = texPainel('fus').image as HTMLCanvasElement;
    const c = document.createElement('canvas'); c.width = 2048; c.height = 1024; const x = c.getContext('2d')!;
    x.fillStyle = '#e9ecef'; x.fillRect(0, 0, 2048, 1024);
    x.globalAlpha = 0.22; x.drawImage(base, 0, 0); x.globalAlpha = 1;
    // u = volta (0..1 em torno), v = ao longo (0 nariz → 1 cauda). Faixa nas laterais (u≈0.25 e 0.75)
    [0.25, 0.75].forEach((u) => { x.fillStyle = '#2b3138'; x.fillRect(0, 0, 0, 0); x.fillStyle = '#323941'; x.fillRect(u * 2048 - 70, 120, 140, 860); x.fillStyle = '#ff8a2a'; x.fillRect(u * 2048 + 74, 160, 10, 820); });
    for (let i = 0; i < 2500; i++) { x.fillStyle = 'rgba(120,128,136,0.18)'; x.fillRect(Math.random() * 2048, Math.random() * 1024, 2, 2); }
    cache = new THREE.CanvasTexture(c); cache.colorSpace = THREE.SRGBColorSpace; cache.anisotropy = 8; return cache;
  };
})();
const texAsa = (() => {
  let cache: THREE.CanvasTexture | null = null;
  return () => {
    if (cache) return cache;
    const base = texPainel('asa').image as HTMLCanvasElement;
    const c = document.createElement('canvas'); c.width = 2048; c.height = 1024; const x = c.getContext('2d')!;
    x.fillStyle = '#dfe3e7'; x.fillRect(0, 0, 2048, 1024); x.globalAlpha = 0.25; x.drawImage(base, 0, 0); x.globalAlpha = 1;
    cache = new THREE.CanvasTexture(c); cache.colorSpace = THREE.SRGBColorSpace; cache.anisotropy = 8; return cache;
  };
})();

export const useMatLJ = () => useMemo(() => ({
  fus: new THREE.MeshPhysicalMaterial({ color: '#ffffff', map: texFus(), metalness: 0.15, roughness: 0.38, clearcoat: 0.6, clearcoatRoughness: 0.25 }),
  asa: new THREE.MeshPhysicalMaterial({ color: '#ffffff', map: texAsa(), metalness: 0.2, roughness: 0.42, clearcoat: 0.4, clearcoatRoughness: 0.3, side: THREE.DoubleSide }),
  grafite: new THREE.MeshPhysicalMaterial({ color: '#30363d', metalness: 0.3, roughness: 0.45, clearcoat: 0.5 }),
  vidro: new THREE.MeshPhysicalMaterial({ color: '#0c1a26', metalness: 0.3, roughness: 0.04, clearcoat: 1 }),
  metal: new THREE.MeshStandardMaterial({ color: '#c2c9d0', metalness: 0.95, roughness: 0.25 }),
  escuro: new THREE.MeshStandardMaterial({ color: '#0b0d10', metalness: 0.2, roughness: 0.7 }),
  gelo: new THREE.MeshPhysicalMaterial({ color: '#dff3ff', metalness: 0, roughness: 0.08, transmission: 0.2, transparent: true, opacity: 0.85, clearcoat: 1 }),
}), []);

export type Destaque = { elevEsq?: number; elevDir?: number; estab?: number; asa?: number; gelo?: number; cauda?: number };
// elev: deflexão do profundor (rad, + = bordo de fuga para cima). solta: 0..1 profundor esquerdo se soltando (deslocamento em metros e giro)
export const LearjetModel: React.FC<{ elev?: number; destaque?: Destaque; solta?: number; fantasma?: boolean; flutter?: number }> = ({ elev = 0, destaque = {}, solta = 0, flutter = 0 }) => {
  const m = useMatLJ();
  const geo = useMemo(() => {
    const L = 17.4;
    const perfil: [number, number][] = [[0, 0], [0.015, 0.2], [0.04, 0.42], [0.08, 0.62], [0.14, 0.78], [0.22, 0.88], [0.32, 0.92], [0.5, 0.92], [0.62, 0.88], [0.72, 0.78], [0.82, 0.6], [0.92, 0.38], [1, 0.16]];
    const lat = new THREE.LatheGeometry(perfil.map(([s, r]) => new THREE.Vector2(r, L / 2 - s * L)), 64, 0, Math.PI * 2);
    lat.rotateZ(-Math.PI / 2); lat.scale(1, 1.06, 1); lat.translate(0.3, 0, 0);
    // asa baixa, enflechamento leve, diedro, winglets
    const asa = loft(espelha([
      { x: 1.2, y: -0.62, z: 0.75, c: 3.2, t: 0.13 }, { x: 0.55, y: -0.52, z: 2.6, c: 2.5, t: 0.12 },
      { x: -0.35, y: -0.36, z: 5.2, c: 1.55, t: 0.1 }, { x: -0.75, y: -0.3, z: 6.35, c: 1.15, t: 0.09 },
    ]), 'y');
    const wl = (s: number) => loft([{ x: -0.78, y: -0.3, z: s * 6.4, c: 1.1, t: 0.08 }, { x: -1.15, y: 0.05, z: s * 6.6, c: 0.85, t: 0.08 }, { x: -1.55, y: 0.85, z: s * 6.68, c: 0.55, t: 0.08 }], 'z');
    // deriva enflechada até o topo (T-tail)
    const deriva = loft([{ x: -5.3, y: 0.55, z: 0, c: 3.3, t: 0.11 }, { x: -6.6, y: 1.9, z: 0, c: 2.3, t: 0.1 }, { x: -7.5, y: 3.05, z: 0, c: 1.7, t: 0.09 }], 'z');
    // estabilizador no topo: parte fixa = 0..0.68 da corda; profundor = 0.68..1
    const secE = (s: number): Sec[] => [{ x: -7.25, y: 3.08, z: s * 0.2, c: 1.75, t: 0.1 }, { x: -7.85, y: 3.16, z: s * 1.6, c: 1.3, t: 0.09 }, { x: -8.45, y: 3.24, z: s * 3.0, c: 0.85, t: 0.08 }];
    const estab = loft(espelha(secE(1)), 'y', 26, 0, 0.68);
    // profundor de cada lado em coordenadas locais da dobradiça (raiz da dobradiça na origem)
    const prof = (s: 1 | -1) => {
      const secs = secE(s).map((q) => ({ ...q }));
      const h0 = new THREE.Vector3(secs[0].x - 0.68 * secs[0].c, secs[0].y, secs[0].z);
      const h1 = new THREE.Vector3(secs[2].x - 0.68 * secs[2].c, secs[2].y, secs[2].z);
      const g = loft(s > 0 ? secs : [...secs].reverse(), 'y', 18, 0.68, 1);
      g.translate(-h0.x, -h0.y, -h0.z);
      return { g, h0, eixo: h1.clone().sub(h0).normalize() };
    };
    const motor = new THREE.LatheGeometry([[0, 0.3], [0.05, 0.38], [0.2, 0.43], [0.6, 0.44], [0.85, 0.4], [1, 0.28]].map(([s, r]) => new THREE.Vector2(r, 1.3 - s * 2.6)), 40);
    motor.rotateZ(-Math.PI / 2);
    const casca = (s0: number, s1: number, ph0: number, phL: number) => {
      const pts: THREE.Vector2[] = [];
      for (let k = 0; k <= 12; k++) { const sv = s0 + (s1 - s0) * k / 12; let r = 0; for (let j = 0; j < perfil.length - 1; j++) { const [a, ra] = perfil[j], [b, rb] = perfil[j + 1]; if (sv >= a && sv <= b) { r = ra + (rb - ra) * (sv - a) / (b - a); break; } } pts.push(new THREE.Vector2(r * 1.012, L / 2 - sv * L)); }
      const g = new THREE.LatheGeometry(pts, 24, ph0, phL); g.rotateZ(-Math.PI / 2); g.scale(1, 1.06, 1); g.translate(0.3, 0, 0); return g;
    };
    const TOPO = Math.PI * 1.5;
    const vidro = casca(0.085, 0.16, TOPO - 0.95, 1.9);
    const lateral = [casca(0.13, 0.19, TOPO - 1.75, 0.6), casca(0.13, 0.19, TOPO + 1.15, 0.6)];
    return { vidro, lateral, lat, asa, wl: [wl(1), wl(-1)], deriva, estab, pE: prof(-1), pD: prof(1), motor };
  }, []);
  const vermelho = (k: number) => new THREE.Color('#ffffff').lerp(new THREE.Color('#ff2a1f'), k);
  const matDest = (base: THREE.Material, k?: number) => {
    if (!k) return base;
    const mm = (base as THREE.MeshPhysicalMaterial).clone(); mm.color = vermelho(k); mm.emissive = new THREE.Color('#ff2a1f'); mm.emissiveIntensity = 0.55 * k; return mm;
  };
  const q = (eixo: THREE.Vector3, a: number) => new THREE.Quaternion().setFromAxisAngle(eixo, a);
  // profundor esquerdo: deflexão + flutter + separação (sobe, vai para trás e gira)
  const aE = elev + flutter;
  const solt = Math.max(0, solta);
  const pE = geo.pE;
  const posE: [number, number, number] = [pE.h0.x - solt * 9, pE.h0.y + solt * 2.2 - solt * solt * 3, pE.h0.z - solt * 3.5];
  const qE = q(pE.eixo, aE).premultiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(solt * 2.4, solt * 3.1, solt * 1.3)));
  return (
    <group>
      <mesh geometry={geo.lat} material={m.fus} castShadow receiveShadow />
      {/* para-brisa e janelas da cabine: casca da própria fuselagem (1,2% maior), em vidro escuro */}
      <mesh geometry={geo.vidro} material={m.vidro} />
      {geo.lateral.map((g, i) => <mesh key={'cl' + i} geometry={g} material={m.vidro} />)}
      {/* janelas da cabine de passageiros (ovais pequenas) */}
      {Array.from({ length: 6 }, (_, i) => [-1, 1].map((s) => <mesh key={`j${i}${s}`} position={[3.5 - i * 0.74, 0.3, s * 0.9]} rotation={[0, s > 0 ? 0 : Math.PI, 0]} scale={[0.13, 0.1, 0.05]}><sphereGeometry args={[1, 16, 10]} /><primitive object={m.vidro} attach="material" /></mesh>))}
      <mesh geometry={geo.asa} material={matDest(m.asa, destaque.asa)} castShadow receiveShadow />
      {geo.wl.map((g, i) => <mesh key={'wl' + i} geometry={g} material={matDest(m.asa, destaque.asa)} castShadow />)}
      {/* gelo no bordo de ataque (fio translúcido) */}
      {(destaque.gelo ?? 0) > 0 && [-1, 1].map((s) => { const a = new THREE.Vector3(1.22, -0.6, s * 0.8), b = new THREE.Vector3(-0.72, -0.3, s * 6.3); const d = b.clone().sub(a); const q0 = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize()); const mid = a.clone().add(b).multiplyScalar(0.5); const r = 0.03 + 0.05 * (destaque.gelo ?? 0); return <mesh key={'g' + s} position={mid.toArray() as any} quaternion={q0}><cylinderGeometry args={[r, r, d.length(), 16]} /><primitive object={m.gelo} attach="material" /></mesh>; })}
      <mesh geometry={geo.deriva} material={matDest(m.fus, destaque.cauda)} castShadow />
      <mesh geometry={geo.estab} material={matDest(m.asa, destaque.estab)} castShadow />
      {/* profundores */}
      <group position={[geo.pD.h0.x, geo.pD.h0.y, geo.pD.h0.z]} quaternion={q(geo.pD.eixo, -elev)}><mesh geometry={geo.pD.g} material={matDest(m.asa, destaque.elevDir)} castShadow /></group>
      <group position={posE} quaternion={qE}><mesh geometry={pE.g} material={matDest(m.asa, destaque.elevEsq)} castShadow /></group>
      {/* motores na fuselagem traseira */}
      {[-1, 1].map((s) => <group key={'m' + s} position={[-4.3, 0.55, s * 1.42]}>
        <mesh geometry={geo.motor} material={m.fus} castShadow />
        <mesh position={[1.31, 0, 0]} rotation={[0, 0, Math.PI / 2]}><circleGeometry args={[0.3, 32]} /><meshStandardMaterial color="#14181c" metalness={0.6} roughness={0.4} side={THREE.DoubleSide} /></mesh>
        <mesh position={[-1.28, 0, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.27, 0.27, 0.06, 24]} /><primitive object={m.metal} attach="material" /></mesh>
        <mesh position={[0, -0.05, -s * 0.5]} rotation={[0.0, 0, 0]}><boxGeometry args={[1.4, 0.12, 0.5]} /><primitive object={m.fus} attach="material" /></mesh>
      </group>)}
      {/* luzes de navegação */}
      <mesh position={[-1.5, 0.85, 6.7]}><sphereGeometry args={[0.06, 8, 6]} /><meshStandardMaterial color="#3f3" emissive="#3f3" emissiveIntensity={4} /></mesh>
      <mesh position={[-1.5, 0.85, -6.7]}><sphereGeometry args={[0.06, 8, 6]} /><meshStandardMaterial color="#f33" emissive="#f33" emissiveIntensity={4} /></mesh>
    </group>
  );
};

// gravador de voz da cabine (caixa laranja genérica)
export const Gravador: React.FC = () => (
  <group>
    <mesh castShadow><boxGeometry args={[0.32, 0.16, 0.16]} /><meshStandardMaterial color="#ff6a00" roughness={0.45} metalness={0.1} /></mesh>
    <mesh position={[0.2, 0, 0]} rotation={[0, 0, Math.PI / 2]} castShadow><cylinderGeometry args={[0.07, 0.07, 0.12, 24]} /><meshStandardMaterial color="#ff6a00" roughness={0.4} /></mesh>
    {[-0.06, 0.06].map((y) => <mesh key={y} position={[0, y, 0.081]}><boxGeometry args={[0.3, 0.012, 0.002]} /><meshStandardMaterial color="#e8e8e8" roughness={0.6} /></mesh>)}
    <mesh position={[0, -0.09, 0]}><boxGeometry args={[0.36, 0.02, 0.2]} /><meshStandardMaterial color="#222" metalness={0.6} roughness={0.4} /></mesh>
  </group>
);
