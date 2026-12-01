import React from 'react';

/* Pick Pals v5 (28/11/2026): Bo redesenhado (skill desenho-infantil-ecoom).
   Regras: braços SEMPRE atrás da cabeça e com o ombro abaixo do queixo (nunca cruzam o rosto);
   ângulo do braço limitado para a mão ficar fora do contorno da cabeça; traço fino e macio (4,5 px, ameixa);
   volume com gradiente suave + luz de borda, sem preto. Pés em y = 0. Cabeça: centro em y = -330, raio ~122. */
export type Face = { mouth?: number; viseme?: 'smile' | 'grin' | 'o' | 'frown' | 'sick' | 'wow'; look?: [number, number]; blink?: number; brow?: number; happyEyes?: boolean };
export type BoT = Face & { suit?: string; hands?: string; x: number; y: number; s?: number; t: number; armL?: number; armR?: number; walk?: number; headTilt?: number; bounce?: number; sick?: number; holdR?: React.ReactNode; flip?: boolean };

const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const BO_HEAD_Y = 330;
const LINE = '#6E4A66';
const LW = 4.5;

const Arm: React.FC<{ side: 1 | -1; a: number; fill: string; hand: string; hold?: React.ReactNode }> = ({ side, a, fill, hand, hold }) => {
  // a 0..1 -> 10° (caído) a 118° (para cima e para fora). Nunca passa por cima da cabeça.
  const ang = ((10 + cl(a) * 108) * Math.PI) / 180;
  const sx = side * 56, sy = -196, L = 84;
  const ex = sx + side * Math.sin(ang) * L, ey = sy + Math.cos(ang) * L;
  const mx = (sx + ex) / 2 + side * Math.cos(ang) * 16, my = (sy + ey) / 2 - Math.sin(ang) * 16;
  const d = `M${sx} ${sy} Q ${mx} ${my} ${ex} ${ey}`;
  return (
    <g>
      <path d={d} stroke={LINE} strokeWidth={26 + LW * 2} fill="none" strokeLinecap="round" />
      <path d={d} stroke={fill} strokeWidth={26} fill="none" strokeLinecap="round" />
      <g transform={`translate(${ex} ${ey})`}>
        {hold && <g transform={`translate(${side * 22} -6)`}>{hold}</g>}
        <circle r={18} fill={hand} stroke={LINE} strokeWidth={LW} />
        <circle cx={-5} cy={-6} r={5} fill="#fff" opacity={0.6} />
      </g>
    </g>
  );
};

const Eyes: React.FC<Face & { dx: number; y: number; r: number }> = ({ dx, y, r, look = [0, 0], blink = 1, brow = 0, happyEyes, viseme }) => (
  <g>
    {[-1, 1].map((sd) => (
      <g key={sd} transform={`translate(${sd * dx} ${y})`}>
        {happyEyes ? (
          <path d={`M${-r * 0.8} ${r * 0.25} Q 0 ${-r * 0.85} ${r * 0.8} ${r * 0.25}`} stroke="#3B2B4A" strokeWidth={r * 0.28} fill="none" strokeLinecap="round" />
        ) : (
          <g transform={`scale(1 ${Math.max(0.08, blink)})`}>
            <ellipse rx={r * (viseme === 'wow' ? 0.92 : 0.8)} ry={r * (viseme === 'wow' ? 1.12 : 0.98)} fill="#33263F" />
            <ellipse cx={look[0] * r * 0.16} cy={look[1] * r * 0.16 + r * 0.25} rx={r * 0.55} ry={r * 0.5} fill="#6A4C8C" opacity={0.55} />
            <circle cx={look[0] * r * 0.22 + r * 0.24} cy={look[1] * r * 0.22 - r * 0.3} r={r * 0.3} fill="#fff" />
            <circle cx={look[0] * r * 0.22 - r * 0.26} cy={look[1] * r * 0.22 + r * 0.36} r={r * 0.12} fill="#fff" opacity={0.85} />
          </g>
        )}
        <path d={`M${-r * 0.6} ${-r * 1.4 - brow * 8} Q 0 ${-r * 1.66 - brow * 12} ${r * 0.6} ${-r * 1.4 - brow * 8}`}
          transform={`rotate(${sd * (viseme === 'frown' || viseme === 'sick' ? -14 : 4)})`} stroke="#8A6478" strokeWidth={r * 0.16} fill="none" strokeLinecap="round" />
      </g>
    ))}
  </g>
);

const Mouth: React.FC<{ y: number; w: number; f: Face }> = ({ y, w, f }) => {
  const m = cl(f.mouth || 0);
  const v = f.viseme || 'smile';
  const ln = '#6E3A52';
  if (m > 0.08 || v === 'o' || v === 'wow') {
    const ow = v === 'o' || v === 'wow' ? w * 0.4 : w * (0.5 + m * 0.25);
    const oh = v === 'o' || v === 'wow' ? w * 0.46 : w * (0.16 + m * 0.46);
    return (
      <g transform={`translate(0 ${y})`}>
        <path d={`M${-ow / 2} 0 Q 0 ${-oh * 0.22} ${ow / 2} 0 Q ${ow * 0.45} ${oh} 0 ${oh} Q ${-ow * 0.45} ${oh} ${-ow / 2} 0 Z`} fill="#8E3450" stroke={ln} strokeWidth={3.5} strokeLinejoin="round" />
        <ellipse cy={oh * 0.72} rx={ow * 0.26} ry={oh * 0.18} fill="#FF9DB3" />
      </g>
    );
  }
  if (v === 'grin') return (
    <g transform={`translate(0 ${y})`}>
      <path d={`M${-w / 2} 0 Q 0 ${w * 0.55} ${w / 2} 0 Q 0 ${w * 0.16} ${-w / 2} 0 Z`} fill="#8E3450" stroke={ln} strokeWidth={3.5} strokeLinejoin="round" />
      <ellipse cy={w * 0.3} rx={w * 0.16} ry={w * 0.08} fill="#FF9DB3" />
    </g>);
  if (v === 'frown') return <path transform={`translate(0 ${y + 10})`} d={`M${-w * 0.3} 0 Q 0 ${-w * 0.22} ${w * 0.3} 0`} stroke={ln} strokeWidth={5} fill="none" strokeLinecap="round" />;
  return <path transform={`translate(0 ${y})`} d={`M${-w * 0.34} 0 Q 0 ${w * 0.3} ${w * 0.34} 0`} stroke={ln} strokeWidth={5} fill="none" strokeLinecap="round" />;
};

let _uid = 0;
export const BoBunny: React.FC<BoT> = (p) => {
  const { x, y, s = 1, t, armL = 0, armR = 0, walk = 0, headTilt = 0, bounce = 0, holdR, flip } = p;
  const id = React.useMemo(() => `bo${_uid++}`, []);
  const fur = '#FFF6EA', furShade = '#F3DCC8';
  const shirt = '#FFD465', suit = p.suit || '#5E92F0', suitShade = '#4677D6';
  const breathe = Math.sin(t * 2.4) * 0.012;
  const step = Math.sin(walk * Math.PI * 2);
  const tk = cl(p.mouth || 0);
  const earW = Math.sin(t * 3.1) * 3 + bounce * 8 + tk * 4 * Math.sin(t * 8) + Math.sin(t * 1.3) * 2;
  const hand = p.hands || fur;
  const hy = -BO_HEAD_Y + 196; // cabeça relativa ao tronco (tronco em -196)
  return (
    <g transform={`translate(${x} ${y - Math.abs(step) * 12 * (walk ? 1 : 0)}) scale(${flip ? -s : s} ${s})`}>
      <defs>
        <radialGradient id={`${id}h`} cx="0.38" cy="0.3" r="0.75"><stop offset="0" stopColor="#FFFFFF" /><stop offset="0.55" stopColor={fur} /><stop offset="1" stopColor={furShade} /></radialGradient>
        <linearGradient id={`${id}s`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={suit} /><stop offset="1" stopColor={suitShade} /></linearGradient>
      </defs>
      <ellipse cy={4} rx={92} ry={14} fill="#3A2340" opacity={0.12} />
      {/* pernas curtas */}
      {[-1, 1].map((sd) => (
        <g key={sd} transform={`translate(${sd * 30} -92) rotate(${sd * step * 16})`}>
          <rect x={-19} y={0} width={38} height={78} rx={19} fill={`url(#${id}s)`} stroke={LINE} strokeWidth={LW} />
          <ellipse cx={sd * 6} cy={82} rx={32} ry={17} fill="#FF7B6B" stroke={LINE} strokeWidth={LW} />
          <ellipse cx={sd * 6 - 8} cy={76} rx={12} ry={5} fill="#fff" opacity={0.45} />
        </g>
      ))}
      <g transform={`translate(0 -196) scale(${1 + breathe} ${1 - breathe})`}>
        {/* braços ATRÁS do corpo e da cabeça */}
        <g transform="translate(0 196)">
          <Arm side={-1} a={armL} fill={fur} hand={hand} />
          <Arm side={1} a={armR} fill={fur} hand={hand} hold={holdR} />
        </g>
        {/* tronco: camiseta + macacão */}
        <path d="M-58 -6 Q -76 80 -54 108 L 54 108 Q 76 80 58 -6 Q 0 -22 -58 -6 Z" fill={shirt} stroke={LINE} strokeWidth={LW} strokeLinejoin="round" />
        <path d="M-60 40 L 60 40 Q 72 90 54 108 L -54 108 Q -72 90 -60 40 Z" fill={`url(#${id}s)`} stroke={LINE} strokeWidth={LW} strokeLinejoin="round" />
        <path d="M-42 42 L -36 2 M42 42 L 36 2" stroke={suit} strokeWidth={12} strokeLinecap="round" />
        <circle cx={-38} cy={36} r={6} fill={shirt} stroke={LINE} strokeWidth={2.5} /><circle cx={38} cy={36} r={6} fill={shirt} stroke={LINE} strokeWidth={2.5} />
        <rect x={-22} y={56} width={44} height={32} rx={9} fill="#7BA9F7" stroke={LINE} strokeWidth={3} />
        <path d="M0 82 C -2 70 4 64 12 61 C 12 73 7 80 0 82 Z" fill="#4FD1A5" />
        {/* sombra do queixo no tronco */}
        <ellipse cy={4} rx={60} ry={16} fill="#B9785B" opacity={0.18} />
        {/* cabeça */}
        <g transform={`translate(0 ${hy - tk * 3 * Math.abs(Math.sin(t * 7))}) rotate(${headTilt + tk * 2.5 * Math.sin(t * 6.5) + Math.sin(t * 1.7) * 1.2})`}>
          <g transform={`rotate(${-10 - earW}) translate(-40 -100) scale(0.8) translate(40 100)`}>
            <path d="M-54 -96 C -86 -214 -34 -250 -22 -180 C -16 -148 -24 -122 -26 -96 Z" fill={fur} stroke={LINE} strokeWidth={LW} strokeLinejoin="round" />
            <path d="M-46 -108 C -64 -190 -40 -212 -33 -170 C -29 -148 -33 -128 -35 -108 Z" fill="#FFC2D1" />
          </g>
          <g transform={`rotate(${12 + earW * 0.8}) translate(40 -100) scale(0.8) translate(-40 100)`}>
            <path d="M54 -96 C 86 -214 34 -250 22 -180 C 16 -148 24 -122 26 -96 Z" fill={fur} stroke={LINE} strokeWidth={LW} strokeLinejoin="round" />
            <path d="M46 -108 C 64 -190 40 -212 33 -170 C 29 -148 33 -128 35 -108 Z" fill="#FFC2D1" />
          </g>
          <path d="M0 -122 C 84 -122 124 -64 122 -6 C 120 58 70 90 0 90 C -70 90 -120 58 -122 -6 C -124 -64 -84 -122 0 -122 Z" fill={`url(#${id}h)`} stroke={LINE} strokeWidth={LW} />
          <path d="M-12 -121 C -8 -142 10 -146 16 -132 C 8 -135 2 -129 -2 -121 Z" fill={fur} stroke={LINE} strokeWidth={3.5} strokeLinejoin="round" />
          <ellipse cx={-72} cy={30} rx={22} ry={13} fill="#FF9DBA" opacity={0.5} />
          <ellipse cx={72} cy={30} rx={22} ry={13} fill="#FF9DBA" opacity={0.5} />
          <Eyes {...p} dx={42} y={-8} r={27} />
          <path d="M-7 22 Q 0 17 7 22 Q 3 30 0 30 Q -3 30 -7 22 Z" fill="#FF8AA6" />
          <Mouth y={40} w={50} f={p} />
        </g>
      </g>
    </g>
  );
};
