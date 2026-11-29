import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import { Ambiente, Camera, CarroModel, Estudio, Pista, Pos, U2Model } from './tres';

export const U2Teste3D: React.FC = () => {
  const f = useCurrentFrame(); const t = f / 30;
  if (f < 90) {
    const v = 45; // m/s ~ 100 mph
    const alt = 0.6 + 0.15 * Math.sin(t * 2);
    return (
      <AbsoluteFill>
        <ThreeCanvas width={1920} height={1080} gl={{ antialias: true }} shadows>
          <Ambiente />
          <Camera p={[-3 + t * 0.5, 5.2, 36]} alvo={[-4, 1.4, 0]} fov={28} />
          <Pista off={t * v} />
          <group position={[0, alt, 0]}><U2Model /></group>
          <group position={[-17, 0, 3]}><CarroModel t={t} giro={t * v / 0.36} /></group>
        <Pos /></ThreeCanvas>
      </AbsoluteFill>
    );
  }
  const a = (t - 3) * 0.12 + 0.35;
  return (
    <AbsoluteFill>
      <ThreeCanvas width={1920} height={1080} gl={{ antialias: true }} shadows>
        <Ambiente estudio />
        <Estudio />
        <Camera p={[Math.cos(a) * 34, 3.2, Math.sin(a) * 34]} alvo={[0.5, 1.8, 0]} fov={30} />
        <U2Model pogos={1} />
      <Pos /></ThreeCanvas>
    </AbsoluteFill>
  );
};
