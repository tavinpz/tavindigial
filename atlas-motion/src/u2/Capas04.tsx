import React from 'react';
import { AbsoluteFill } from 'remotion';
import '@fontsource/anton/400.css';
import { Mundo } from './Video3D';

// Capas do Crosswind #04 (1280x720). Molde Airspeed: avião 3D grande, luz de estúdio/pôr do sol, quase sem texto.
const TX: React.FC<{ x: number; y: number; s: number; cor?: string; a?: 'start' | 'end' | 'middle'; children: React.ReactNode }> = ({ x, y, s, cor = '#fff', a = 'start', children }) => (
  <text x={x} y={y} textAnchor={a} fill={cor} fontFamily='"Anton", sans-serif' fontSize={s} letterSpacing={1} style={{ paintOrder: 'stroke' }} stroke="#000" strokeWidth={s * 0.1} strokeLinejoin="round">{children}</text>
);
export const CapaU2: React.FC<{ v: 'a' | 'b' | 'c' }> = ({ v }) => {
  if (v === 'a') return (
    <AbsoluteFill>
      <Mundo g={12} w={1280} h={720} amb="pista" cam={[[-17, 1.2, 14], [0, 2.1, 0], 38]} av={{ p: [0, 0.6, 0] }} car={{ p: [-11, 0, 3.0] }} bloom={0.9} />
    </AbsoluteFill>
  );
  if (v === 'b') return (
    <AbsoluteFill>
      <Mundo g={12} w={1280} h={720} amb="pista" cam={[[-5, 2.0, 21], [-5, 1.6, 0], 34]} av={{ p: [0, 0.6, 0] }} car={{ p: [-12.5, 0, 3.0] }} bloom={0.9} />
      <AbsoluteFill><svg viewBox="0 0 1280 720" width={1280} height={720}>
                <TX x={40} y={150} s={130} cor="#ffd23f">2 FEET</TX>
        <TX x={44} y={232} s={64}>CAN'T SEE IT</TX>
      </svg></AbsoluteFill>
    </AbsoluteFill>
  );
  return (
    <AbsoluteFill>
      <Mundo g={12} w={1280} h={720} amb="estudio" cam={[[-15, 1.6, 15], [-1, 1.7, 0], 36]} av={{}} car={{ p: [-8.5, 0, 6], ry: 0.3 }} bloom={1.0} />
      <AbsoluteFill><svg viewBox="0 0 1280 720" width={1280} height={720}>
        <TX x={1240} y={150} s={120} a="end" cor="#ff8a2a">WHY?</TX>
      </svg></AbsoluteFill>
    </AbsoluteFill>
  );
};
