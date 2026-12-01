import React from 'react';
import { AbsoluteFill } from 'remotion';
import '@fontsource/anton/400.css';
import { Mundo } from './Video';

// Capas do Crosswind #06 (1280x720). Template único: escuro e técnico, 1 avião grande, a peça que falhou em vermelho, ≤3 palavras, sem a resposta.
const TX: React.FC<{ x: number; y: number; s: number; cor?: string; a?: 'start' | 'end' | 'middle'; children: React.ReactNode }> = ({ x, y, s, cor = '#fff', a = 'start', children }) => (
  <text x={x} y={y} textAnchor={a} fill={cor} fontFamily='"Anton", sans-serif' fontSize={s} letterSpacing={1} style={{ paintOrder: 'stroke' }} stroke="#000" strokeWidth={s * 0.1} strokeLinejoin="round">{children}</text>
);
const Vin: React.FC<{ k?: number }> = ({ k = 0.65 }) => <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 40%, rgba(0,0,0,${k}) 100%)` }} />;
const S: React.FC<{ children: React.ReactNode }> = ({ children }) => <AbsoluteFill><svg viewBox="0 0 1280 720" width={1280} height={720}>{children}</svg></AbsoluteFill>;
export const CapaLJ: React.FC<{ v: 'a' | 'b' | 'c' }> = ({ v }) => {
  if (v === 'a') return (
    <AbsoluteFill style={{ background: '#05080c' }}>
      <Mundo w={1280} h={720} amb="ceu" tempo={0.85} cam={[[-6, 4, -21], [-3.6, 1.9, 0], 40]} av={{ p: [0, 0, 0], r: [0.35, 0, -0.3], destaque: { elevEsq: 1 }, solta: 0.16 }} bloom={1.0} />
      <Vin />
      <S>
        <TX x={1240} y={640} s={150} a="end" cor="#ffd23f">3.8 MILES</TX>
      </S>
    </AbsoluteFill>
  );
  if (v === 'b') return (
    <AbsoluteFill style={{ background: '#05080c' }}>
      <Mundo w={1280} h={720} amb="estudio" cam={[[-20, 7.5, -15], [-6.5, 3.8, -1.2], 34]} av={{ destaque: { elevEsq: 1 }, solta: 0.3 }} bloom={1.1} />
      <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(3,5,8,0) 55%, rgba(3,5,8,.85) 100%)' }} />
      <Vin k={0.85} />
      <S>
        <TX x={60} y={180} s={170} cor="#ff8a2a">WHY?</TX>
      </S>
    </AbsoluteFill>
  );
  return (
    <AbsoluteFill style={{ background: '#05080c' }}>
      <Mundo w={1280} h={720} amb="ceu" tempo={0.6} cam={[[-1, 2, -30], [-0.5, 1.4, 0], 40]} av={{ p: [0, 0, 0], r: [0.15, 0, -0.72], destaque: { elevEsq: 1 }, solta: 0.1 }} bloom={1.0} />
      <Vin />
      <S>
        <TX x={50} y={170} s={140}>27,000 FT</TX>
        <g transform="translate(160,240)"><rect x={-22} y={0} width={44} height={250} fill="#ff2a1f" stroke="#000" strokeWidth={8} /><path d="M-70,240 L70,240 L0,350 Z" fill="#ff2a1f" stroke="#000" strokeWidth={8} strokeLinejoin="round" /></g>
      </S>
    </AbsoluteFill>
  );
};
