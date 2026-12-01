import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import { Ambiente, Camera, Estudio, Pos } from '../u2/tres';
import { LearjetModel } from './tres';
const VISTAS: [number, number, number][] = [[18, 4, 16], [-16, 6, 12], [0, 26, 0.01], [-4, 5, -14], [26, 2, 0.01]];
export const LJTeste: React.FC = () => {
  const f = useCurrentFrame();
  const v = VISTAS[f % VISTAS.length];
  return (<AbsoluteFill style={{ background: '#05080c' }}><ThreeCanvas width={1920} height={1080} gl={{ antialias: true }} shadows>
    <Ambiente estudio /><Camera p={v} alvo={[-0.5, 2.0, 0]} fov={36} /><Estudio />
    <group position={[0, 2.2, 0]}><LearjetModel elev={f === 3 ? 0.3 : 0} destaque={{ elevEsq: f === 3 ? 1 : 0, gelo: f === 0 ? 1 : 0 }} solta={f === 3 ? 0.4 : 0} /></group>
    <Pos bloom={0.6} /></ThreeCanvas></AbsoluteFill>);
};
