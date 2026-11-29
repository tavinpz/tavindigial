import React from 'react';
import { AbsoluteFill, random } from 'remotion';
import { C, Carimbo, CenaProps, Grade, Ilustracao, Item, L, MONO, Painel, Rot, SANS, Seta, T, janela, mix, pop } from './lib';
import { Cam, Carro, PistaLado, ROLL_TOCA, Radio, Regua, SVG, U, U2Frente, U2Lado, U2Topo, Velocimetro, clamp01, lin, marca } from './lib';
import { SR71Lado } from '../sr71/lib';

const PE = 4.76;

// ---------- 7. efeito solo: flutua ----------
export const CenaFlutua: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('flutua', i, p);
  const SOLO = 800, ES = 1.2;
  const perto = L(g, [ts[1], ts[1] + 80], [0, 1]);
  const h = 10 - 8 * perto; // pés
  const k = L(g, [ts[3], ts[4]], [0, 1], lin);
  const xA = 1100 - 0 * k;
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        <Grade />
        <rect x={0} y={SOLO} width={1920} height={280} fill="#2a2f36" />
        {Array.from({ length: 12 }, (_, i) => { const x = ((i * 220 - g * 9 * (1 + k)) % 2640 + 2640) % 2640 - 360; return <rect key={i} x={x} y={SOLO + 30} width={110} height={8} fill="#e8ecef" opacity={0.8} />; })}
        {/* fim da pista */}
        <g opacity={k}><rect x={1920 - 900 * k} y={SOLO} width={1200} height={280} fill="#2d3b22" /><T x={1920 - 900 * k + 20} y={SOLO + 120} s={34} mono cor={C.vermelho}>END OF RUNWAY</T></g>
        {/* U-2 de frente, asa longa perto do chão */}
        <U2Frente cx={xA} solo={SOLO} esc={ES * 2.6} alt={h * 4.77 * ES * 2.6 + 3 * Math.sin(g / 10) * (1 - perto * 0.7)} />
        {/* ar espremido */}
        {perto > 0.1 && Array.from({ length: 18 }, (_, i) => {
          const x = xA - 640 + i * 75, fase = ((g * 3 + i * 13) % 60) / 60;
          return <path key={i} d={`M${x},${SOLO - 20} q20,${-30 * fase} 40,0`} stroke={C.azul} strokeWidth={4} fill="none" opacity={perto * (1 - fase) * 0.8} />;
        })}
        <g opacity={L(g, [m(1, 'lift goes up'), m(1, 'lift goes up') + 12], [0, 1])}>
          <Seta x1={xA} y1={SOLO - 260} x2={xA} y2={SOLO - 260 - 140 - 60 * Math.sin(g / 8) ** 2} cor={C.verde} w={10} />
          <T x={xA + 40} y={SOLO - 400} s={44} w={900} cor={C.verde}>MORE LIFT</T>
        </g>
        <T x={110} y={150} s={64} w={900} op={L(g, [ts[2], ts[2] + 10], [0, 1])}>GROUND <tspan fill={C.azul}>EFFECT</tspan></T>
        <g opacity={janela(g, m(2, 'But on a wing'), ts[3])}>
          <T x={110} y={230} s={36} mono cor={C.cinza}>LONGER WING → STRONGER EFFECT</T>
        </g>
        <Carimbo g={g} ini={m(3, 'It floats')} txt="IT FLOATS" cor={C.laranja} x={600} y={420} fim={ts[4]} tam={70} />
        <g opacity={L(g, [ts[4], ts[4] + 12], [0, 1])}><T x={960} y={330} s={60} w={900} a="middle">WAIT FOR THE WING <tspan fill={C.laranja}>TO GIVE UP</tspan></T></g>
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 8. o piloto quase não vê ----------
export const CenaCego: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('cego', i, p);
  const A = janela(g, -10, ts[4] + 4, 12), B = janela(g, ts[4] - 4, 1e9, 12);
  const SOLO = 820, ES = 3.6;
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        {A > 0 && <g opacity={A}>
          <PistaLado g={g} off={g * 20} solo={SOLO} />
          <Cam z={1 + 0.06 * L(g, [0, ts[4]], [0, 1], lin)} cx={1250} cy={500}>
            <g transform={`translate(900,${SOLO - 30 * ES - 2 * PE * ES}) scale(${ES})`}><U2Lado id="cg1" /></g>
            {/* linha de visão do piloto */}
            <g opacity={L(g, [ts[2], ts[2] + 20], [0, 1])}>
              <path d={`M${900 + 76 * ES},${SOLO - 30 * ES - 2 * PE * ES - 13 * ES} L1920,${SOLO - 40} L1920,${SOLO - 400} Z`} fill={C.verde} opacity={0.12} />
              <path d={`M${900 + 76 * ES},${SOLO - 30 * ES - 2 * PE * ES - 13 * ES} L1920,${SOLO - 40}`} stroke={C.verde} strokeWidth={3} strokeDasharray="12 10" />
              <rect x={900 - 300} y={SOLO} width={1300 * L(g, [m(2, "can't see"), m(2, "can't see") + 20], [0, 1])} height={70} fill={C.vermelho} opacity={0.35} />
              <T x={1050} y={SOLO - 330} s={44} w={900} cor={C.vermelho} op={L(g, [m(2, "can't see"), m(2, "can't see") + 20], [0, 1])}>BLIND SPOT: THE LAST FEW FEET</T>
            </g>
          </Cam>
          <g opacity={janela(g, ts[1], ts[2] + 10)}>
            <Item x={110} y={180} txt="PRESSURE SUIT" ok={null} op={L(g, [m(1, 'pressure suit'), m(1, 'pressure suit') + 8], [0, 1])} tam={42} />
            <Item x={110} y={250} txt="BIG HELMET" ok={null} op={L(g, [m(1, 'big helmet'), m(1, 'big helmet') + 8], [0, 1])} tam={42} />
            <Item x={110} y={320} txt="10 HOURS IN THE AIR" ok={null} op={L(g, [m(1, 'ten hours'), m(1, 'ten hours') + 8], [0, 1])} tam={42} />
          </g>
          <g opacity={janela(g, ts[3], ts[4] + 4)}>
            <Painel x={560} y={140} w={1240} h={200} cor={C.azul}>
              <T x={600} y={210} s={30} mono cor={C.azul}>U.S. AIR FORCE, 99TH RECONNAISSANCE SQ.</T>
              <T x={600} y={290} s={48} w={800}>"You can't see very well, and you need a wingman to help you land."</T>
            </Painel>
          </g>
        </g>}
        {B > 0 && <g opacity={B}>
          <Grade />
          <g transform={`translate(560,${600 + 6 * Math.sin(g / 14)}) scale(2.2)`}><U2Lado id="cg2" /></g>
          <g transform="translate(600,330) scale(1.1)" opacity={L(g, [m(4, 'chase plane'), m(4, 'chase plane') + 10], [0, 1])}><U2Lado id="cg3" trem={0} /></g>
          <Carimbo g={g} ini={m(4, 'in the way')} txt="CHASE PLANE ✗" x={600} y={250} tam={50} />
          <g transform={`translate(${1500 + 30 * Math.sin(g / 12)},700)`} opacity={L(g, [m(4, 'on the ground'), m(4, 'on the ground') + 12], [0, 1])}><g transform="scale(1.6)"><Carro g={g} rodas={g * 30} /></g></g>
          <T x={1500} y={480} s={56} w={900} a="middle" cor={C.verde} op={L(g, [m(4, 'on the ground'), m(4, 'on the ground') + 12], [0, 1])}>WINGMAN ON THE GROUND</T>
        </g>}
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 9. o alvo: dois pés ----------
export const CenaDois: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('dois', i, p);
  const SOLO = 820, PX = 58; // px por pé
  // trajetória por fase
  let h = 12, drop = 0, bounce = 0;
  if (g < ts[2]) h = L(g, [ts[1], m(1, 'about two feet'), m(1, 'And wait')], [12, 2, 2]);
  else if (g < ts[3]) h = L(g, [ts[2] + 20, ts[2] + 60], [2, 0]);
  else if (g < ts[4]) { h = L(g, [ts[3], ts[3] + 20, ts[3] + 50], [3.6, 3.6, 0], lin); drop = g > ts[3] + 50 && g < ts[3] + 70 ? 1 : 0; }
  else { const t = g - ts[4] - 20; h = t < 0 ? 0.6 : Math.abs(Math.sin(t / 22)) * 2.6 * Math.exp(-t / 120); bounce = 1; }
  const ES = 2.6;
  const yA = SOLO - 30 * ES - h * PX + 12 * ES * 0;
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        <Grade />
        <rect x={0} y={SOLO} width={1920} height={260} fill="#2a2f36" />
        {Array.from({ length: 12 }, (_, i) => { const x = ((i * 220 - g * 10) % 2640 + 2640) % 2640 - 360; return <rect key={i} x={x} y={SOLO + 30} width={110} height={8} fill="#e8ecef" opacity={0.8} />; })}
        <Regua x={220} y0={SOLO} pxPorPe={PX} max={12} alvo={2} op={L(g, [ts[1], ts[1] + 10], [0, 1])} />
        <g transform={`translate(${1000 + (drop ? Math.sin(g * 3) * 6 : 0)},${yA}) scale(${ES})`}><U2Lado id="d1" /></g>
        <line x1={250} y1={SOLO - h * PX} x2={1000 + 58 * ES} y2={SOLO - h * PX} stroke={U.amarelo} strokeWidth={2} strokeDasharray="8 8" opacity={0.7} />
        <g opacity={janela(g, ts[1], ts[2])}>
          <Item x={1300} y={180} txt="BELOW 10 FT" ok={true} op={L(g, [m(1, 'below ten'), m(1, 'below ten') + 8], [0, 1])} tam={40} />
          <Item x={1300} y={240} txt="HOLD AT ~2 FT" ok={true} op={L(g, [m(1, 'about two'), m(1, 'about two') + 8], [0, 1])} tam={40} />
          <Item x={1300} y={300} txt="ENGINE AT IDLE" ok={true} op={L(g, [m(1, 'Engine at idle'), m(1, 'Engine at idle') + 8], [0, 1])} tam={40} />
          <Item x={1300} y={360} txt="WAIT FOR THE STALL" ok={true} op={L(g, [m(1, 'And wait'), m(1, 'And wait') + 8], [0, 1])} tam={40} />
        </g>
        <Carimbo g={g} ini={ts[2] + 40} txt="2 FT · GENTLE" cor={C.verde} x={1400} y={260} fim={ts[3]} tam={56} />
        <g opacity={janela(g, ts[3], ts[4])}><T x={1300} y={200} s={56} w={900} cor={C.vermelho}>3–4 FT: DROPS HARD</T><T x={1300} y={260} s={34} mono cor={C.cinza} op={L(g, [m(3, 'break the sensors'), m(3, 'break the sensors') + 10], [0, 1])}>ENOUGH TO BREAK SENSORS</T></g>
        <g opacity={janela(g, ts[4], ts[5])}><T x={1300} y={200} s={56} w={900} cor={C.vermelho}>TOO EARLY: BOUNCES</T><T x={1300} y={260} s={34} mono cor={C.cinza} op={L(g, [m(4, 'Or runs off'), m(4, 'Or runs off') + 10], [0, 1])}>OR RUNS OFF THE RUNWAY</T></g>
        <g opacity={L(g, [ts[5], ts[5] + 12], [0, 1])}>
          <T x={1300} y={210} s={120} w={900} cor={U.amarelo}>2 FT</T>
          <T x={1300} y={280} s={40} w={900} op={L(g, [m(5, "can't see"), m(5, "can't see") + 10], [0, 1])}>AND HE <tspan fill={C.vermelho}>CAN'T SEE IT</tspan></T>
        </g>
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 10. o carro: "mobile" ----------
export const CenaCarro: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('carro', i, p);
  const A = janela(g, -10, ts[3] + 4, 12), B = janela(g, ts[3] - 4, ts[5] + 4, 12), Cc = janela(g, ts[5] - 4, 1e9, 12);
  const tPassa = m(2, 'passes over'), tPisa = m(2, 'floors it');
  // vista de cima da pista
  const xJato = L(g, [ts[2] - 40, tPassa, ts[3]], [-600, 520, 1500], lin);
  const xCarro = g < tPisa ? 380 : 380 + L(g, [tPisa, ts[3]], [0, 1], (t) => t * t) * 860;
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        {A > 0 && <g opacity={A}>
          <Grade />
          <rect x={-100} y={420} width={2120} height={300} fill="#2a2f36" />
          {Array.from({ length: 12 }, (_, i) => <rect key={i} x={i * 180 - 40} y={566} width={100} height={8} fill="#e8ecef" opacity={0.8} />)}
          {[400, 740].map((y) => <rect key={y} x={-100} y={y} width={2120} height={20} fill="#26402a" />)}
          <g transform={`translate(${xJato},570) scale(1.15)`}><U2Topo id="cr1" /></g>
          <g transform={`translate(${xCarro},570) scale(1.8)`}>
            <rect x={-44} y={-20} width={88} height={40} rx={12} fill="#c8362b" stroke="#1a0807" strokeWidth={3} />
            <rect x={-6} y={-16} width={28} height={32} rx={6} fill="#162330" />
            <rect x={-2} y={-22} width={8} height={44} rx={3} fill={Math.sin(g / 2.2) > 0 ? '#ffb020' : '#6a4a10'} />
          </g>
          <Rot x={110} y={110} txt="THE 'MOBILE'" sub="AIR FORCE NAME FOR THE CAR" op={pop(g, ts[1] + 6)} tam={48} />
          <g opacity={janela(g, m(1, 'another qualified'), ts[2])}><Painel x={1100} y={120} w={720} h={140} cor={C.laranja}><T x={1130} y={180} s={30} mono cor={C.laranja}>THE DRIVER</T><T x={1130} y={232} s={44} w={900}>ANOTHER <tspan fill={C.laranja}>U-2 PILOT</tspan></T></Painel></g>
          <T x={xCarro} y={860} s={34} mono a="middle" cor={U.amarelo} op={L(g, [tPisa, tPisa + 8], [0, 1])}>FLOORS IT</T>
        </g>}
        {B > 0 && <g opacity={B}>
          <PistaLado g={g} off={g * 30} solo={780} />
          <g transform={`translate(700,${794}) scale(1.7)`}><Carro g={g} rodas={g * 45} cor={['#c8362b', '#e0e3e6', '#1f4fa8', '#2b2f36'][Math.min(3, Math.floor(L(g, [ts[3], ts[3] + 180], [0, 3.99], lin)))]} /></g>
          {['CAMARO', 'PONTIAC', 'MUSTANG', 'SUBARU'].map((n, i) => <g key={n} opacity={L(g, [ts[3] + 10 + i * 40, ts[3] + 20 + i * 40], [0, 1])}><T x={1300} y={250 + i * 80} s={52} w={900} cor={i === Math.min(3, Math.floor(L(g, [ts[3], ts[3] + 180], [0, 3.99], lin))) ? C.laranja : C.texto}>{n}</T></g>)}
          <Velocimetro x={1640} y={640} v={L(g, [ts[4], ts[4] + 40], [0, 100]) + (g > m(4, 'Sometimes more') ? L(g, [m(4, 'Sometimes more'), m(4, 'Sometimes more') + 20], [0, 18]) : 0)} op={L(g, [ts[4] - 10, ts[4] + 10], [0, 1])} />
          <T x={1640} y={480} s={34} mono a="middle" cor={C.cinza} op={L(g, [ts[4], ts[4] + 10], [0, 1])}>U-2 TOUCHDOWN</T>
        </g>}
        {Cc > 0 && <g opacity={Cc}>
          <Grade />
          {(() => {
            const tB = ts[5] + 60, cl = L(g, [m(5, 'Hit subscribe'), m(5, 'Hit subscribe') + 6], [0, 1]);
            return <g transform={`translate(960,520) scale(${1 + 0.06 * Math.sin(g / 6) * (1 - cl)})`}>
              <rect x={-300} y={-70} width={600} height={140} rx={70} fill={mix(cl, '#cc1f1f', '#333a42')} />
              <text x={0} y={22} textAnchor="middle" fill="#fff" fontFamily={SANS} fontWeight={900} fontSize={64}>{cl > 0.5 ? 'SUBSCRIBED ✓' : 'SUBSCRIBE'}</text>
              <g opacity={L(g, [tB - 20, tB], [0, 1])}><path d="M220,40 l0,80 l22,-20 l16,36 l14,-6 l-16,-36 l30,0 Z" fill="#fff" stroke="#000" strokeWidth={3} transform={`translate(${-120 * cl},${-60 * cl})`} /></g>
            </g>;
          })()}
          <T x={960} y={330} s={48} w={900} a="middle">THIS CHANNEL IS MADE <tspan fill={C.laranja}>FOR YOU</tspan></T>
          <g transform={`translate(${960 + (g % 400) * 4 - 800},860) scale(1.1)`}><Carro g={g} rodas={g * 40} /></g>
        </g>}
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 11. as chamadas no rádio ----------
export const CenaChamada: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('chamada', i, p);
  const calls: [string, string, number][] = [['Two feet', 'TWO FEET', 2], ['One and a half', 'ONE AND A HALF', 1.5], ['One.', 'ONE', 1], ['Left rudder', 'LEFT RUDDER', 0.9], ['Inches', 'INCHES', 0.3]];
  const tc = calls.map((c) => m(0, c[0]));
  let h = 2.6;
  tc.forEach((t, i) => { if (g >= t) h = L(g, [t, t + 14], [i ? calls[i - 1][2] : 2.6, calls[i][2]]); });
  if (g > ts[3] + 40) h = L(g, [ts[3] + 40, ts[3] + 80], [0.3, 0]);
  const SOLO = 760, ES = 3.0;
  const yA = SOLO - 30 * ES - h * PE * ES;
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        <Cam z={1.05 + 0.08 * L(g, [0, D], [0, 1], lin)} cx={900} cy={600}>
          <PistaLado g={g} off={g * 28} solo={SOLO} />
          <g transform={`translate(1150,${yA}) rotate(${g > tc[3] && g < tc[4] + 20 ? 1.2 * Math.sin(g / 5) : 0}) scale(${ES})`}><U2Lado id="ch1" /></g>
          <g transform={`translate(420,${SOLO + 14}) scale(1.15)`}><Carro g={g} rodas={g * 40} /></g>
          {/* linha de visão do carro até as rodas */}
          <g opacity={janela(g, ts[1], ts[2] + 20)}>
            <path d={`M450,${SOLO - 90} L${1150 + 58 * ES},${SOLO - h * PE * ES}`} stroke={C.verde} strokeWidth={4} strokeDasharray="14 10" />
            <path d={`M450,${SOLO - 90} L${1150 - 20 * ES},${yA - 5 * ES}`} stroke={C.verde} strokeWidth={4} strokeDasharray="14 10" />
            <T x={1180 + 58 * ES} y={SOLO - 20} s={36} mono cor={C.verde}>{h.toFixed(1)} FT</T>
          </g>
        </Cam>
        {calls.map((c, i) => <Radio key={c[1]} x={140} y={260} txt={c[1]} s={64} op={janela(g, tc[i], (tc[i + 1] ?? ts[1]) + 2, 5)} cor={i === 4 ? C.verde : U.amarelo} />)}
        <g opacity={janela(g, ts[2], ts[3] + 10)}>
          <Painel x={1160} y={130} w={660} h={190} cor={C.laranja}>
            <T x={1190} y={200} s={40} w={900}>PILOT 1 · <tspan fill={C.azul}>FLIES THE JET</tspan></T>
            <T x={1190} y={270} s={40} w={900} op={L(g, [m(2, 'The other one'), m(2, 'The other one') + 10], [0, 1])}>PILOT 2 · <tspan fill={C.laranja}>FROM THE CAR</tspan></T>
          </Painel>
        </g>
        <T x={960} y={300} s={56} w={900} a="middle" op={L(g, [m(3, 'still isn'), m(3, 'still isn') + 10], [0, 1])}>NOT OVER <tspan fill={C.vermelho}>YET</tspan></T>
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 12. tomba na ponta da asa ----------
export const CenaTombo: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('tombo', i, p);
  const tToca = m(2, 'and touches');
  const roll = g < ts[2] ? 1.5 * Math.sin(g / 9) : L(g, [ts[2] + 20, tToca + 6], [0, ROLL_TOCA], (t) => t * t);
  const pog = L(g, [m(4, 'pushes the pogos'), m(4, 'pushes the pogos') + 30], [0, 1]);
  const rollF = g > m(4, 'pushes') ? L(g, [m(4, 'pushes the pogos') + 20, m(4, 'pushes the pogos') + 50], [ROLL_TOCA, 0]) : roll;
  const SOLO = 840, ES = 3.4;
  const fa = g > tToca && g < tToca + 40;
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        <Grade />
        <rect x={0} y={SOLO} width={1920} height={240} fill="#2a2f36" />
        <Cam z={1 + 0.08 * L(g, [0, D], [0, 1], lin)} cx={960} cy={SOLO - 120}>
          <U2Frente cx={960} solo={SOLO} esc={ES} roll={rollF} pogos={pog} skid={janela(g, ts[3], ts[4])} />
          {fa && Array.from({ length: 16 }, (_, i) => { const a = random(`f${i}`) * Math.PI, r = 20 + ((g - tToca) * 6 + random(`r${i}`) * 40); return <circle key={i} cx={960 + 248 * ES * Math.cos((rollF * Math.PI) / 180) + r * Math.cos(a)} cy={SOLO - 10 - r * Math.sin(a) * 0.5} r={3} fill="#ffd27a" opacity={1 - (g - tToca) / 40} />; })}
          {/* pessoas do solo */}
          {pog > 0 && [-1, 1].map((s) => <g key={s} transform={`translate(${960 + s * (520 + 120 * (1 - pog))},${SOLO})`} opacity={L(g, [m(4, 'ground crew') - 10, m(4, 'ground crew') + 5], [0, 1])}><circle cx={0} cy={-120} r={14} fill="#ffb020" /><rect x={-14} y={-104} width={28} height={64} rx={10} fill="#ffb020" /><rect x={-12} y={-40} width={10} height={40} fill="#556" /><rect x={2} y={-40} width={10} height={40} fill="#556" /></g>)}
        </Cam>
        <T x={110} y={150} s={56} w={900} op={janela(g, ts[1], ts[2] + 10)}>WINGS LEVEL · <tspan fill={C.azul}>AS LONG AS POSSIBLE</tspan></T>
        <T x={110} y={150} s={56} w={900} op={janela(g, ts[2] + 12, ts[3])}>WALKING SPEED · <tspan fill={C.laranja}>ONE WING DOWN</tspan></T>
        <g opacity={janela(g, ts[3], ts[4] + 10)}>
          <Rot x={1240} y={430} txt="TITANIUM SKID PLATE" sub="BUILT FOR THIS" tam={40} cor={C.laranja} />
          <Seta x1={1500} y1={500} x2={1800} y2={SOLO - 30} cor={C.laranja} w={5} />
        </g>
        <Carimbo g={g} ini={ts[3] + 2} txt="ON PURPOSE" cor={C.verde} x={960} y={300} fim={ts[4]} tam={64} />
        <T x={960} y={220} s={48} w={900} a="middle" op={L(g, [m(4, 'ground crew'), m(4, 'ground crew') + 10], [0, 1])}>POGOS BACK IN · <tspan fill={C.laranja}>TAXI HOME</tspan></T>
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 13. por que não um trem normal ----------
export const CenaPorque: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('porque', i, p);
  const itens = [['LANDING GEAR', 'Landing gear'], ['STRONGER STRUCTURE', 'stronger structure'], ['EASIER WING', 'easier wing']];
  const nIt = itens.filter((it) => g >= m(3, it[1])).length;
  const teto = 70000 - nIt * 6000 * L(g, [ts[3], ts[3] + 120], [0, 1]);
  const yAlt = (ft: number) => 900 - ft * 0.0105;
  const A = janela(g, -10, ts[4] + 4, 12), B = janela(g, ts[4] - 4, 1e9, 12);
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        <Grade />
        {A > 0 && <g opacity={A}>
          <T x={110} y={150} s={64} w={900} op={pop(g, 4)}>WHY NOT <tspan fill={C.laranja}>NORMAL GEAR?</tspan></T>
          <T x={110} y={230} s={40} w={800} op={L(g, [m(1, 'every pound'), m(1, 'every pound') + 10], [0, 1])}>EVERY POUND <tspan fill={C.vermelho}>COSTS ALTITUDE</tspan></T>
          {/* altitude do U-2 e alcance das defesas */}
          <line x1={1300} y1={900} x2={1300} y2={150} stroke="#8f99a5" strokeWidth={3} />
          <g opacity={L(g, [ts[2], ts[2] + 20], [0, 1])}>
            <rect x={1310} y={yAlt(60000)} width={480} height={900 - yAlt(60000)} fill={C.vermelho} opacity={0.14} />
            <T x={1330} y={yAlt(60000) + 40} s={28} mono cor={C.vermelho}>WITHIN REACH (ILLUSTRATIVE)</T>
          </g>
          <g transform={`translate(1580,${yAlt(teto) - 30})`}><g transform="scale(0.7)"><U2Lado id="pq1" trem={0} /></g></g>
          <line x1={1300} y1={yAlt(teto)} x2={1790} y2={yAlt(teto)} stroke={teto < 61000 ? C.vermelho : C.laranja} strokeWidth={4} />
          <T x={1280} y={yAlt(teto) + 10} s={30} mono a="end" cor={teto < 61000 ? C.vermelho : C.laranja}>{Math.round(teto / 1000)},000 FT</T>
          {itens.map((it, i) => <g key={it[0]} opacity={L(g, [m(3, it[1]), m(3, it[1]) + 8], [0, 1])}><rect x={110} y={420 + i * 110} width={560} height={84} rx={14} fill="rgba(13,20,28,.92)" stroke={C.vermelho} strokeWidth={3} /><T x={140} y={476 + i * 110} s={38} w={800}>+ {it[0]}</T></g>)}
          <T x={110} y={820} s={44} w={900} cor={C.vermelho} op={L(g, [m(3, 'into reach'), m(3, 'into reach') + 10], [0, 1])}>= PULLED DOWN INTO REACH</T>
          <g opacity={janela(g, ts[2], ts[3])}><T x={110} y={420} s={46} w={900}>ITS ONLY DEFENSE:</T><T x={110} y={490} s={46} w={900} cor={C.laranja}>FLY HIGHER THAN EVERYTHING</T></g>
        </g>}
        {B > 0 && <g opacity={B}>
          {/* balança da troca */}
          {(() => {
            const inc = 8 * Math.sin(g / 40);
            return <g transform="translate(960,620)">
              <polygon points="-40,180 40,180 0,0" fill="#59636e" />
              <g transform={`rotate(${inc})`}>
                <rect x={-620} y={-10} width={1240} height={20} rx={10} fill="#8f99a5" />
                <g transform="translate(-480,-30)"><T x={0} y={-200} s={44} w={900} a="middle" cor={C.verde}>70,000 FT</T><T x={0} y={-150} s={40} w={800} a="middle">BRILLIANT</T><g transform="translate(0,-40) scale(0.6)"><U2Lado id="pq2" trem={0} /></g></g>
                <g transform="translate(480,-30)" opacity={L(g, [m(4, 'dangerous'), m(4, 'dangerous') + 10], [0, 1])}><T x={0} y={-200} s={44} w={900} a="middle" cor={C.vermelho}>2 FT</T><T x={0} y={-150} s={40} w={800} a="middle">DANGEROUS</T><g transform="translate(0,-40) scale(0.6)"><U2Lado id="pq3" /></g></g>
              </g>
            </g>;
          })()}
          <T x={960} y={170} s={70} w={900} a="middle" op={pop(g, ts[4] + 4)}>LOCKHEED'S <tspan fill={C.laranja}>TRADE</tspan></T>
        </g>}
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 14. resultado ----------
export const CenaResultado: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('resultado', i, p);
  const A = janela(g, -10, ts[2] + 4, 12), B = janela(g, ts[2] - 4, 1e9, 12);
  const k = L(g, [ts[1] + 10, ts[2]], [0, 1]);
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        <Grade />
        {A > 0 && <g opacity={A}>
          <T x={960} y={170} s={64} w={900} a="middle" op={pop(g, 4)}>THE CAR WAS <tspan fill={C.verde}>THE FIX</tspan></T>
          <line x1={360} y1={820} x2={1560} y2={820} stroke="#8f99a5" strokeWidth={3} />
          <T x={360} y={870} s={30} mono cor={C.cinza}>BEFORE CHASE CARS</T><T x={1560} y={870} s={30} mono a="end" cor={C.cinza}>AFTER</T>
          <rect x={460} y={820 - 420} width={300} height={420} rx={12} fill={C.vermelho} opacity={0.85} />
          <rect x={1160} y={820 - 420 + 380 * k} width={300} height={420 - 380 * k} rx={12} fill={C.verde} opacity={0.85} />
          <T x={960} y={320} s={40} w={900} a="middle" op={L(g, [ts[1] + 40, ts[1] + 60], [0, 1])}>SERIOUS LANDING ACCIDENTS: <tspan fill={C.verde}>NEARLY GONE</tspan></T>
          <T x={960} y={950} s={22} mono a="middle" cor={C.cinza}>ILLUSTRATIVE · NOT TO SCALE</T>
        </g>}
        {B > 0 && <g opacity={B}>
          <line x1={260} y1={560} x2={1660} y2={560} stroke="#8f99a5" strokeWidth={4} />
          {(() => {
            const p = L(g, [ts[2] + 10, ts[3] + 60], [0, 1]);
            return <g>
              <line x1={260} y1={560} x2={260 + 1400 * p} y2={560} stroke={C.laranja} strokeWidth={8} />
              <circle cx={260} cy={560} r={14} fill={C.laranja} /><T x={260} y={640} s={44} w={900} a="middle">1955</T><T x={260} y={500} s={28} mono a="middle" cor={C.cinza}>FIRST FLIGHT</T>
              <g opacity={L(g, [m(2, 'obsolete'), m(2, 'obsolete') + 10], [0, 1])}><line x1={560} y1={520} x2={560} y2={600} stroke={C.vermelho} strokeWidth={4} /><T x={560} y={660} s={28} mono a="middle" cor={C.vermelho}>"OBSOLETE IN A FEW YEARS"</T></g>
              <g opacity={L(g, [ts[3], ts[3] + 10], [0, 1])}><circle cx={1660} cy={560} r={14} fill={C.verde} /><T x={1660} y={640} s={44} w={900} a="middle">2025+</T><T x={1660} y={500} s={28} mono a="middle" cor={C.verde}>STILL FLYING</T></g>
              <T x={960} y={330} s={110} w={900} a="middle" cor={C.laranja} op={L(g, [ts[3], ts[3] + 10], [0, 1])}>{Math.round(L(g, [ts[3], ts[3] + 30], [0, 70]))} YEARS</T>
              <g transform={`translate(${260 + 1400 * p},450) scale(0.5)`}><U2Lado id="rs1" trem={0} /></g>
            </g>;
          })()}
        </g>}
      </SVG>
    </AbsoluteFill>
  );
};

// ---------- 15. final ----------
export const CenaFinal: React.FC<CenaProps> = ({ g, D, ts }) => {
  const m = (i: number, p: string) => marca('final', i, p);
  const A = janela(g, -10, ts[2] + 4, 12), B = janela(g, ts[2] - 4, 1e9, 12);
  const SOLO = 760, ES = 3.2;
  return (
    <AbsoluteFill style={{ background: C.fundo }}>
      <SVG>
        {A > 0 && <g opacity={A}>
          <Cam z={1.02 + 0.06 * L(g, [0, ts[2]], [0, 1], lin)} cx={900} cy={600}>
            <PistaLado g={g} off={g * 26} solo={SOLO} />
            <g transform={`translate(1180,${SOLO - 30 * ES - 0.4 * PE * ES}) scale(${ES})`}><U2Lado id="fn1" /></g>
            <g transform={`translate(330,${SOLO + 14}) scale(1.18)`}><Carro g={g} rodas={g * 40} /></g>
          </Cam>
          <T x={960} y={200} s={70} w={900} a="middle" op={L(g, [m(0, 'nobody is racing'), m(0, 'nobody is racing') + 10], [0, 1])}>NOBODY IS <tspan fill={C.laranja}>RACING</tspan></T>
          <T x={960} y={280} s={44} w={800} a="middle" op={L(g, [ts[1], ts[1] + 10], [0, 1])}>A SECOND PILOT · COUNTING DOWN <tspan fill={U.amarelo}>THE LAST 2 FEET</tspan></T>
        </g>}
        {B > 0 && <g opacity={B}>
          <Grade />
          <T x={960} y={200} s={36} mono a="middle" cor={C.laranja} op={pop(g, ts[2] + 4)}>NEXT ON CROSSWIND</T>
          <g transform={`translate(${960 - 40 * L(g, [ts[2], D], [0, 1], lin)},560) scale(3.6)`}><SR71Lado id="fn2" /></g>
          <T x={960} y={330} s={64} w={900} a="middle" op={L(g, [m(2, 'The fastest'), m(2, 'The fastest') + 10], [0, 1])}>THE SR-71 <tspan fill={C.vermelho}>COULDN'T START ITSELF</tspan></T>
          <g opacity={L(g, [m(2, 'two car engines'), m(2, 'two car engines') + 10], [0, 1])}>
            {[-1, 1].map((s) => <g key={s} transform={`translate(${960 + s * 260},830)`}>
              <rect x={-110} y={-60} width={220} height={120} rx={16} fill="#2c3743" stroke={C.laranja} strokeWidth={4} />
              <T x={0} y={18} s={56} w={900} a="middle" cor={C.laranja}>V8</T>
            </g>)}
          </g>
        </g>}
        <Ilustracao />
      </SVG>
    </AbsoluteFill>
  );
};
