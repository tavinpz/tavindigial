import React from 'react';
import { AbsoluteFill, random } from 'remotion';
import { C, Carimbo, CenaProps, Cota, Grade, Ilustracao, Item, L, MONO, Painel, Riscos, Rot, SANS, Seta, T, janela, mix, pop } from './lib';
import { Cam, Carro, PistaLado, Radio, SPAN, SVG, U, U2Frente, U2Lado, U2Topo, Velocimetro, clamp01, lin, marca } from './lib';

const PE = 4.76; // unidades do U2Lado por pé

// ---------- 1. gancho: o carro atrás do U-2 ----------
export const CenaPista: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('pista', i, p);
  const tTwo = m(3, 'Two feet'), tOne = m(3, 'One foot'), tLeft = m(3, 'Left rudder'), tIn = m(3, 'Inches'), tGamble = m(4, 'gamble'), tRazao = m(5, 'And the reason');
  const ES = 3.2, SOLO = 760;
  const off = g * 26;
  // altura das rodas em pés
  let h = L(g, [0, tTwo], [7, 2.4], lin) + 0.25 * Math.sin(g / 11);
  if (g >= tTwo) h = L(g, [tTwo, tOne, tLeft, tIn, tIn + 30], [2.4, 1.2, 1.0, 0.35, 0.1]);
  if (g > tIn + 30) h = 0.1 + 0.05 * Math.sin(g / 9);
  const z = 1 + 0.18 * L(g, [tRazao - 10, D], [0, 1]);
  const xAv = 1180, yAv = SOLO - 30 * ES - h * PE * ES;
  const dxCarro = L(g, [ts[1] - 30, ts[1] + 30], [-500, 0]);
  const v = L(g, [ts[2], ts[2] + 50], [0, 118]) + Math.sin(g / 6) * 1.5;
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        <Cam z={z} cx={1180} cy={560} dy={-60 * L(g, [tRazao, D], [0, 1])}>
          <PistaLado g={g} off={off} solo={SOLO} />
          <ellipse cx={xAv - 40} cy={SOLO + 6} rx={430 - h * 20} ry={10} fill="#000" opacity={0.35 - h * 0.03} />
          <g transform={`translate(${xAv},${yAv}) scale(${ES})`}><U2Lado id="p1" rodas={0} /></g>
          <g transform={`translate(${330 + dxCarro},${SOLO + 14}) scale(1.18)`}><Carro g={g} rodas={g * 40} /></g>
          {/* cota da altura das rodas */}
          {g > tTwo - 10 && g < tIn + 60 && <g opacity={janela(g, tTwo - 10, tIn + 60)}>
            <line x1={xAv + 58 * ES + 40} y1={SOLO} x2={xAv + 58 * ES + 40} y2={yAv + 30 * ES} stroke={U.amarelo} strokeWidth={4} />
            <T x={xAv + 58 * ES + 60} y={SOLO - 10} s={40} mono cor={U.amarelo}>{h.toFixed(1)} FT</T>
          </g>}
        </Cam>
        <Rot x={110} y={110} txt="LOCKHEED U-2S" sub="'DRAGON LADY' · STILL FLYING" op={janela(g, 6, ts[1])} tam={44} />
        <T x={1812} y={110} s={40} w={900} a="end" op={janela(g, m(0, 'ten hours'), ts[1])}>10 HOURS AT THE <tspan fill={C.laranja}>EDGE OF SPACE</tspan></T>
        <g opacity={janela(g, ts[1] + 30, ts[3])}><Seta x1={250} y1={560} x2={300} y2={680} cor={C.laranja} w={5} /><T x={110} y={540} s={54} w={900}>A <tspan fill={C.laranja}>SPORTS CAR?</tspan></T></g>
        <Velocimetro x={1720} y={300} v={v} op={janela(g, ts[2], ts[4])} />
        <Radio x={140} y={300} txt="TWO FEET" op={janela(g, tTwo, tOne + 4, 6)} />
        <Radio x={140} y={300} txt="ONE" op={janela(g, tOne, tLeft + 2, 6)} />
        <Radio x={140} y={300} txt="LEFT RUDDER" op={janela(g, tLeft, tIn + 2, 6)} />
        <Radio x={140} y={300} txt="INCHES" op={janela(g, tIn, ts[4], 6)} cor={C.verde} />
        <Carimbo g={g} ini={ts[4] + 4} txt="EVERY SINGLE LANDING" x={960} y={300} fim={tGamble + 6} tam={60} />
        <g opacity={janela(g, tGamble, ts[5] + 10)}><T x={960} y={330} s={90} w={900} a="middle">NO CAR = <tspan fill={C.vermelho}>A GAMBLE</tspan></T></g>
        <g opacity={L(g, [tRazao + 20, tRazao + 40], [0, 1])}><T x={960} y={250} s={70} w={900} a="middle">WHY?</T></g>
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 2. título ----------
export const CenaTitulo: React.FC<CenaProps> = ({ g }) => {
  const s = pop(g, 2);
  return (
    <AbsoluteFill>
      <SVG><Grade /><g transform={`translate(${880 + (g - 90) * 1.2},560) rotate(-10) scale(2.6)`} opacity={0.18}><U2Topo id="tt" /></g></SVG>
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', transform: `scale(${0.94 + 0.06 * s})`, opacity: s }}>
        <div style={{ fontFamily: MONO, color: C.laranja, fontSize: 30, letterSpacing: 10, marginBottom: 20 }}>CROSSWIND</div>
        <div style={{ fontFamily: SANS, fontWeight: 900, color: C.texto, fontSize: 112, letterSpacing: -3, textAlign: 'center', lineHeight: 1 }}>WHY A CAR<br />CHASES THE U-2</div>
        <div style={{ height: 7, width: 760 * L(g, [10, 40], [0, 1]), background: C.laranja, marginTop: 30, borderRadius: 4 }} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- 3. 70 mil pés ----------
export const CenaAltitude: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('altitude', i, p);
  const subir = L(g, [0, ts[1]], [0, 1]);
  const ceu = mix(subir, '#17385a', '#03060c');
  const yAlt = (ft: number) => 900 - ft * 0.0105; // 70 mil -> 165
  const A = janela(g, -10, ts[3] + 4, 12), B = janela(g, ts[3] - 4, 1e9, 12);
  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg,#000 0%,${ceu} 70%,#2a4a6c 100%)` }}>
      <SVG>
        {A > 0 && <g opacity={A}>
          {Array.from({ length: 70 }, (_, i) => <circle key={i} cx={random(`a${i}`) * 1920} cy={random(`b${i}`) * 600} r={1 + random(`c${i}`) * 1.4} fill="#fff" opacity={subir * (0.3 + 0.4 * Math.sin(g / 15 + i))} />)}
          {/* curvatura da Terra */}
          <path d={`M-200,${1180 - 120 * subir} Q960,${880 - 160 * subir} 2120,${1180 - 120 * subir} L2120,1300 L-200,1300 Z`} fill="#1b4c7a" opacity={0.95} />
          <path d={`M-200,${1180 - 120 * subir} Q960,${880 - 160 * subir} 2120,${1180 - 120 * subir}`} fill="none" stroke="#7fd0ff" strokeWidth={6} opacity={0.7} style={{ filter: 'blur(3px)' }} />
          {/* régua de altitude */}
          <line x1={300} y1={900} x2={300} y2={140} stroke="#8f99a5" strokeWidth={3} />
          {[0, 20, 40, 60, 70].map((k) => <g key={k}><line x1={280} y1={yAlt(k * 1000)} x2={300} y2={yAlt(k * 1000)} stroke="#8f99a5" strokeWidth={3} /><T x={268} y={yAlt(k * 1000) + 10} s={26} mono a="end" cor={C.cinza}>{k ? `${k},000` : '0'}</T></g>)}
          <g opacity={L(g, [10, 30], [0, 1])}><line x1={300} y1={yAlt(35000)} x2={1700} y2={yAlt(35000)} stroke={C.azul} strokeWidth={3} strokeDasharray="14 10" /><T x={330} y={yAlt(35000) - 14} s={34} mono cor={C.azul}>AIRLINERS · 35,000 FT</T></g>
          <g opacity={L(g, [24, 44], [0, 1])}>
            <line x1={300} y1={yAlt(70000)} x2={1700} y2={yAlt(70000)} stroke={C.laranja} strokeWidth={4} />
            <T x={330} y={yAlt(70000) - 16} s={44} w={900} cor={C.laranja}>U-2 · 70,000+ FT</T>
            <g transform={`translate(${1250 + Math.sin(g / 30) * 20},${yAlt(70000) + 60}) scale(1.1)`}><U2Lado id="al1" trem={0} /></g>
          </g>
          <Seta x1={1540} y1={yAlt(35000) - 20} x2={1540} y2={yAlt(70000) + 30} cor={C.texto} w={5} op={L(g, [m(0, 'twice'), m(0, 'twice') + 10], [0, 1])} />
          <T x={1570} y={(yAlt(35000) + yAlt(70000)) / 2} s={60} w={900} op={L(g, [m(0, 'twice'), m(0, 'twice') + 10], [0, 1])}>×2</T>
          <g opacity={janela(g, ts[2], ts[3] + 4)}>
            <Painel x={560} y={560} w={800} h={210} cor={C.vermelho}>
              <T x={960} y={650} s={50} w={900} a="middle" cor={C.vermelho}>LOSE PRESSURE HERE</T>
              <T x={960} y={725} s={40} w={800} a="middle">BLOOD STARTS TO <tspan fill={C.vermelho}>BOIL</tspan></T>
            </Painel>
          </g>
        </g>}
        {B > 0 && <g opacity={B}>
          <Grade />
          {/* capacete do traje pressurizado */}
          <g transform={`translate(960,520) scale(${1.6 + 0.08 * L(g, [ts[3], D], [0, 1], lin)})`}>
            <ellipse cx={0} cy={60} rx={170} ry={60} fill="#c9a24a" opacity={0.9} />
            <rect x={-170} y={40} width={340} height={140} rx={60} fill="#b8913d" />
            <circle cx={0} cy={-30} r={150} fill="#d9b75c" stroke="#6b5520" strokeWidth={6} />
            <path d="M-110,-70 Q0,-150 110,-70 L110,30 Q0,90 -110,30 Z" fill="#162330" stroke="#0b0d10" strokeWidth={5} />
            <path d="M-80,-60 Q-30,-100 30,-90" stroke="#9fd2ff" strokeWidth={10} fill="none" opacity={0.45} strokeLinecap="round" />
            <circle cx={135} cy={-10} r={18} fill="#8a6a26" /><circle cx={-135} cy={-10} r={18} fill="#8a6a26" />
            <path d="M-40,110 Q0,150 40,110" stroke="#6b5520" strokeWidth={8} fill="none" />
          </g>
          <Rot x={110} y={110} txt="FULL PRESSURE SUIT" sub="SAME IDEA AS AN ASTRONAUT'S" op={pop(g, ts[3] + 10)} tam={44} />
          <Item x={1300} y={300} txt="PURE OXYGEN" ok={true} op={L(g, [m(3, 'pure oxygen'), m(3, 'pure oxygen') + 8], [0, 1])} tam={40} />
          <Item x={1300} y={370} txt="10+ HOURS" ok={true} op={L(g, [m(3, 'whole mission'), m(3, 'whole mission') + 8], [0, 1])} tam={40} />
          <Carimbo g={g} ini={ts[4] + 4} txt="REMEMBER THE HELMET" cor={C.laranja} x={960} y={900} tam={56} />
        </g>}
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 4. a asa de planador ----------
export const CenaAsa: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('asa', i, p);
  const A = janela(g, -10, ts[4] + 4, 12), B = janela(g, ts[4] - 4, 1e9, 12);
  const es = 3.1;
  const tCorta = ts[3];
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        <Grade />
        {A > 0 && <g opacity={A}>
          <Cam z={1 + 0.05 * L(g, [0, ts[4]], [0, 1], lin)}>
            <g transform={`translate(960,500) rotate(-90) scale(${es})`}><U2Topo id="as1" brilhoAsa={janela(g, ts[2], ts[3]) * (0.6 + 0.4 * Math.sin(g / 5))} /></g>
          </Cam>
          <Rot x={110} y={110} txt="KELLY JOHNSON · LOCKHEED" sub="SKUNK WORKS · 1955" op={janela(g, 8, ts[1])} tam={40} />
          <T x={1812} y={120} s={54} w={900} a="end" op={janela(g, m(0, 'glider'), ts[1])}>A JET-POWERED <tspan fill={C.laranja}>GLIDER</tspan></T>
          <Cota x1={960 - (SPAN / 2) * es} x2={960 + (SPAN / 2) * es} y={240} txt="WINGSPAN · ~104 FT" cor={C.laranja} op={L(g, [m(1, 'Over a hundred'), m(1, 'Over a hundred') + 12], [0, 1])} s={36} />
          <g opacity={L(g, [m(1, 'Longer'), m(1, 'Longer') + 12], [0, 1])}>
            <line x1={1640} y1={500 - 150 * es} x2={1640} y2={500 + 152 * es} stroke={C.azul} strokeWidth={3} />
            <T x={1660} y={505} s={34} mono cor={C.azul}>LENGTH</T><T x={1660} y={548} s={34} mono cor={C.azul}>~63 FT</T>
          </g>
          {/* sustentação */}
          {janela(g, ts[2], ts[3]) > 0 && [-200, -120, -40, 40, 120, 200].map((k, i) => <Seta key={k} x1={960 + k * es * 0.9} y1={440} x2={960 + k * es * 0.9} y2={440 - 120 * L(g, [ts[2] + i * 4, ts[2] + 30 + i * 4], [0, 1])} cor={C.verde} w={6} op={janela(g, ts[2], ts[3])} />)}
          <g opacity={janela(g, ts[2] + 20, ts[3])}><T x={110} y={860} s={50} w={900}>HUGE <tspan fill={C.verde}>LIFT</tspan> · LITTLE <tspan fill={C.azul}>DRAG</tspan></T></g>
          <g opacity={janela(g, tCorta, ts[4] + 4)}>
            <Painel x={110} y={640} w={560} h={230} cor={C.vermelho}>
              {['ARMOR', 'EJECTION SEAT (EARLY)', 'NORMAL LANDING GEAR'].map((t, i) => <g key={t}>
                <T x={140} y={700 + i * 60} s={36} w={800} op={L(g, [tCorta + 10 + i * 12, tCorta + 18 + i * 12], [0, 1])}>{t}</T>
                <line x1={136} y1={688 + i * 60} x2={136 + 460 * L(g, [tCorta + 24 + i * 12, tCorta + 34 + i * 12], [0, 1])} y2={688 + i * 60} stroke={C.vermelho} strokeWidth={6} />
              </g>)}
            </Painel>
          </g>
        </g>}
        {B > 0 && <g opacity={B}>
          {/* plano original: carrinho para decolar, esqui para pousar */}
          <line x1={0} y1={760} x2={1920} y2={760} stroke="#59636e" strokeWidth={4} />
          {(() => {
            const k = L(g, [ts[4] + 30, ts[4] + 110], [0, 1]);
            const xa = 760 + 400 * k, ya = 640 - 160 * clamp01((k - 0.5) * 2);
            return <g>
              <g transform={`translate(${760 + 80 * k},752)`}><rect x={-160} y={-26} width={320} height={22} rx={6} fill="#8a5a2a" stroke="#3a2610" strokeWidth={3} />{[-120, -40, 40, 120].map((x) => <circle key={x} cx={x} cy={-2} r={12} fill="#111" stroke="#888" strokeWidth={3} />)}</g>
              <g transform={`translate(${xa},${ya}) scale(2.2)`}><U2Lado id="as2" trem={0} /></g>
              <T x={760} y={860} s={36} mono cor={C.laranja} op={L(g, [ts[4] + 10, ts[4] + 24], [0, 1])}>TAKE OFF FROM A CART</T>
            </g>;
          })()}
          <g opacity={L(g, [m(4, 'land on a skid'), m(4, 'land on a skid') + 12], [0, 1])}>
            <T x={1250} y={980} s={36} mono cor={C.laranja}>LAND ON A BELLY SKID</T>
          </g>
          <Rot x={110} y={110} txt="THE FIRST DESIGN" sub="NO LANDING GEAR AT ALL" op={pop(g, ts[4] + 6)} tam={44} />
        </g>}
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 5. coffin corner ----------
export const CenaCanto: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('canto', i, p);
  // eixo x = velocidade, eixo y = altitude
  const X0 = 360, X1 = 1560, Y0 = 860, Y1 = 290;
  const stall = (a: number) => X0 + 120 + 520 * Math.pow(a, 2.2); // sobe com a altitude
  const mach = (a: number) => X1 - 60 - 560 * Math.pow(a, 1.8);
  const pS = L(g, [ts[1] + 20, ts[2]], [0, 1]), pM = L(g, [ts[2] + 60, ts[3]], [0, 1]);
  const curva = (fn: (a: number) => number, p: number) => Array.from({ length: 41 }, (_, i) => { const a = (i / 40) * 0.93 * p; return `${i ? 'L' : 'M'}${fn(a)},${Y0 - a * (Y0 - Y1)}`; }).join(' ');
  const aTop = 0.93, yTop = Y0 - aTop * (Y0 - Y1);
  const treme = janela(g, ts[5], ts[6]) * 4 * Math.sin(g * 1.7);
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        <Grade />
        <T x={960} y={110} s={70} w={900} a="middle" op={pop(g, m(0, 'coffin') )}>THE <tspan fill={C.vermelho}>COFFIN CORNER</tspan></T>
        <g opacity={L(g, [ts[1] - 10, ts[1] + 10], [0, 1])}>
          <line x1={X0} y1={Y0} x2={X1} y2={Y0} stroke="#8f99a5" strokeWidth={3} /><line x1={X0} y1={Y0} x2={X0} y2={Y1 - 20} stroke="#8f99a5" strokeWidth={3} />
          <T x={X1} y={Y0 + 50} s={28} mono a="end" cor={C.cinza}>SPEED →</T>
          <T x={X0 - 20} y={Y1} s={28} mono a="end" cor={C.cinza}>ALTITUDE ↑</T>
          <path d={curva(stall, pS)} fill="none" stroke={C.azul} strokeWidth={8} strokeLinecap="round" />
          <T x={stall(0) - 10} y={Y0 - 30} s={32} mono a="end" cor={C.azul} op={pS}>STALL</T>
          <path d={curva(mach, pM)} fill="none" stroke={C.vermelho} strokeWidth={8} strokeLinecap="round" />
          <T x={mach(0) + 10} y={Y0 - 30} s={32} mono cor={C.vermelho} op={pM}>MACH BUFFET</T>
        </g>
        {/* faixa segura */}
        <g opacity={L(g, [ts[3], ts[3] + 20], [0, 1])}>
          <path d={`${curva(stall, 1)} ${Array.from({ length: 41 }, (_, i) => { const a = ((40 - i) / 40) * 0.93; return `L${mach(a)},${Y0 - a * (Y0 - Y1)}`; }).join(' ')} Z`} fill={C.verde} opacity={0.12} />
          <Seta x1={stall(0.5) - 120} y1={Y0 - 0.5 * (Y0 - Y1)} x2={stall(0.5) + 10} y2={Y0 - 0.5 * (Y0 - Y1)} cor={C.azul} w={5} />
          <Seta x1={mach(0.5) + 120} y1={Y0 - 0.5 * (Y0 - Y1)} x2={mach(0.5) - 10} y2={Y0 - 0.5 * (Y0 - Y1)} cor={C.vermelho} w={5} />
        </g>
        <g opacity={L(g, [ts[4], ts[4] + 20], [0, 1])}>
          <line x1={stall(aTop)} y1={yTop - 30} x2={mach(aTop)} y2={yTop - 30} stroke={U.amarelo} strokeWidth={4} />
          <T x={(stall(aTop) + mach(aTop)) / 2} y={yTop - 50} s={46} w={900} a="middle" cor={U.amarelo}>~5–6 KNOTS</T>
          <g transform={`translate(${(stall(aTop) + mach(aTop)) / 2 + treme},${yTop + 60}) scale(0.4)`}><U2Lado id="cc1" trem={0} /></g>
        </g>
        <g opacity={janela(g, ts[5], ts[6] + 4)}>
          <T x={1600} y={420} s={44} w={900} cor={C.azul} op={L(g, [ts[5], ts[5] + 10], [0, 1])}>TOO SLOW: STALL</T>
          <T x={1600} y={490} s={44} w={900} cor={C.vermelho} op={L(g, [m(5, 'Too fast'), m(5, 'Too fast') + 10], [0, 1])}>TOO FAST: BUFFET</T>
          <T x={1600} y={560} s={44} w={900} cor={U.amarelo} op={L(g, [m(5, 'for hours'), m(5, 'for hours') + 10], [0, 1])}>FOR HOURS</T>
        </g>
        <Carimbo g={g} ini={m(6, 'exactly the wing')} txt="SAME WING · HARD LANDING" cor={C.laranja} x={960} y={300} tam={52} />
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 6. a bicicleta ----------
export const CenaBicicleta: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('bicicleta', i, p);
  const A = janela(g, -10, ts[4] + 4, 12), B = janela(g, ts[4] - 4, ts[5] + 4, 12), Cc = janela(g, ts[5] - 4, 1e9, 12);
  const ES = 4.2, SOLO = 760;
  const tCaem = m(4, 'fall off');
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        {A > 0 && <g opacity={A}>
          <Grade />
          <line x1={0} y1={SOLO} x2={1920} y2={SOLO} stroke="#59636e" strokeWidth={4} />
          <Cam z={1 + 0.05 * L(g, [0, ts[4]], [0, 1], lin)} cy={SOLO}>
            <g transform={`translate(1000,${SOLO - 30 * ES}) scale(${ES})`}><U2Lado id="bc1" destaque={janela(g, ts[1], ts[3])} pogo={L(g, [ts[3] + 20, ts[3] + 40], [0, 1])} /></g>
          </Cam>
          <g opacity={janela(g, ts[1] + 30, ts[3])}>
            <Seta x1={1243} y1={480} x2={1243} y2={700} cor={C.laranja} w={5} />
            <Seta x1={546} y1={480} x2={546} y2={720} cor={C.laranja} w={5} />
            <T x={1243} y={460} s={34} mono a="middle" cor={C.laranja}>MAIN WHEELS</T>
            <T x={546} y={460} s={34} mono a="middle" cor={C.laranja}>TAIL WHEELS</T>
          </g>
          <g opacity={janela(g, ts[2], ts[3])}>
            {/* bicicleta */}
            <g transform="translate(220,180) scale(1.1)" stroke={C.texto} strokeWidth={6} fill="none" strokeLinecap="round">
              <circle cx={0} cy={60} r={50} /><circle cx={200} cy={60} r={50} />
              <path d="M0,60 L70,-10 L160,-10 L200,60 M70,-10 L100,60 L160,-10 M150,-30 L170,-30 M100,60 L0,60" />
            </g>
            <T x={600} y={250} s={70} w={900}>A <tspan fill={C.laranja}>BICYCLE</tspan></T>
          </g>
          <g opacity={L(g, [ts[3] + 30, ts[3] + 50], [0, 1]) * janela(g, ts[3], ts[4])}><Rot x={1060} y={260} txt="POGOS" sub="SMALL WHEELS ON LONG LEGS" tam={48} /></g>
        </g>}
        {B > 0 && <g opacity={B}>
          <PistaLado g={g} off={L(g, [ts[4], ts[5]], [0, 1], lin) * 4000} />
          {(() => {
            const k = L(g, [tCaem - 20, tCaem + 40], [0, 1]);
            const yA = 760 - 30 * 3 - 260 * k;
            return <g>
              <g transform={`translate(1100,${yA}) rotate(${-6 * k}) scale(3)`}><U2Lado id="bc2" pogo={1 - k} /></g>
              {k > 0.05 && <g>
                <g transform={`translate(${1142 - 1200 * clamp01(k - 0.05)},${Math.min(760 - 12, yA + 20 + 200 * k)})`}><line x1={0} y1={-60} x2={0} y2={0} stroke="#c9d0d7" strokeWidth={6} /><circle cx={0} cy={0} r={12} fill="#111" stroke="#9aa4af" strokeWidth={3} /></g>
              </g>}
            </g>;
          })()}
          <T x={110} y={150} s={64} w={900} op={L(g, [tCaem, tCaem + 10], [0, 1])}>THE POGOS <tspan fill={C.vermelho}>FALL OFF</tspan></T>
          <T x={110} y={220} s={34} mono cor={C.cinza} op={L(g, [m(4, 'a truck'), m(4, 'a truck') + 10], [0, 1])}>A TRUCK PICKS THEM UP</T>
        </g>}
        {Cc > 0 && <g opacity={Cc}>
          <Grade />
          <line x1={0} y1={820} x2={1920} y2={820} stroke="#59636e" strokeWidth={4} />
          <U2Frente cx={960} solo={820} esc={3.4} alt={80 - 60 * L(g, [ts[5], D], [0, 1])} />
          {[-1, 1].map((s) => <g key={s} opacity={L(g, [ts[5] + 30, ts[5] + 50], [0, 1])}><T x={960 + s * 510} y={760} s={90} w={900} a="middle" cor={C.vermelho}>?</T></g>)}
          <T x={960} y={150} s={60} w={900} a="middle" op={L(g, [m(5, 'nothing under'), m(5, 'nothing under') + 10], [0, 1])}>NOTHING UNDER <tspan fill={C.vermelho}>THE WINGS</tspan></T>
        </g>}
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};
