#!/usr/bin/env python3
# Anúncio narrado em 2D (modelado nos vencedores do nicho): gera v3.html.
# ?c=cenas (tudo menos legenda) | ?c=leg (só legenda, fundo transparente). Tempo global em segundos.
import json, math, random, pathlib
aqui = pathlib.Path(__file__).parent
random.seed(7)

# ---- tempos de cada cena (trocar aqui quando a locução chegar) ----
T = dict(s1=0.0, s2=3.8, s3=8.4, s4=11.6, s5=19.0, s6=24.4, s7=27.6, s8=34.0, s9=37.6, s10=43.6, fim=48.6)
LEG = [  # [inicio, fim, "linha 1|linha 2", topo]
 [0.10, 0.85, "Para.", 1300], [0.95, 2.30, "Não joga|mais cloro", 1300], [2.30, 3.65, "nessa piscina|verde.", 1300],
 [3.90, 5.30, "Você já jogou|ontem,", 1300], [5.30, 6.40, "anteontem…", 1300], [6.50, 8.25, "e ela continua|verde.", 1300],
 [8.50, 9.70, "O cloro|tá aí.", 1300], [9.80, 11.45, "Só não tá|trabalhando.", 1300],
 [11.70, 12.90, "Com o|pH alto,", 1330], [12.90, 14.40, "de cada|quatro medidas,", 1330], [14.40, 15.80, "só uma|funciona.", 1330],
 [16.00, 17.00, "As outras|três", 1330], [17.00, 18.70, "vão pro ralo.", 1330],
 [19.10, 20.20, "Tá no rótulo:", 1300], [20.30, 21.40, "antes do cloro,", 1300], [21.50, 22.90, "acerta a|alcalinidade", 1300], [22.90, 24.10, "e o pH.", 1300],
 [24.50, 26.00, "Só que quanto|de cada um,", 1300], [26.00, 27.40, "pra sua|piscina?", 1300],
 [27.70, 28.90, "No app|você toca", 196], [28.90, 29.90, "na cor|da água,", 196], [29.90, 31.20, "coloca|o tamanho", 196], [31.20, 32.40, "e recebe|a dose", 196], [32.40, 33.70, "em gramas.", 196],
 [34.10, 35.30, "Na ordem|certa,", 1300], [35.30, 37.00, "a água volta.", 1300],
 [37.70, 39.60, "Custa dezessete|e noventa,", 1330], [39.60, 40.70, "uma vez só.", 1330], [40.90, 42.20, "Menos que|um frasco", 1330], [42.20, 43.40, "de algicida.", 1330],
]

EST = dict(s1=3.8, s2=4.6, s3=3.2, s4=7.4, s5=5.4, s6=3.2, s7=6.4, s8=3.6, s9=6.0, s10=5.0)
CLAU = {}
import sys
if len(sys.argv) > 1:
    _d = json.load(open(sys.argv[1])); T = _d['T']; LEG = _d['LEG']; CLAU = _d.get('clausulas', {})
_ord = ['s1', 's2', 's3', 's4', 's5', 's6', 's7', 's8', 's9', 's10', 'fim']
# a tela do app fica até a hora de "a água volta": o corte para a piscina azul acontece na segunda parte da frase
T['s8v'] = (CLAU['s8'][1][0] - .4) if len(CLAU.get('s8', [])) > 1 else T['s8']
for _p in LEG:
    if T['s7'] <= _p[0] < T['s8v'] - .05: _p[3] = 196
K = {c: max(.55, min(1.3, (T[_ord[i + 1]] - T[c]) / EST[c])) for i, c in enumerate(_ord[:-1])}
K['s8'] = max(.55, min(1.3, (T['s9'] - T['s8v']) / EST['s8']))
def CL(cena, i, padrao):
    v = CLAU.get(cena, [])
    return v[i][0] if i < len(v) else padrao
def CLD(cena, i, padrao):
    v = CLAU.get(cena, [])
    return (v[i][1] - v[i][0]) if i < len(v) else padrao

def A(*tr):  # trilhas: [prop, de, para, t0, t1, ease]
    return " data-a='%s'" % json.dumps([[p, a, b, round(t0, 3), round(t1, 3), e] for p, a, b, t0, t1, e in tr])
def cena(k, k2, inner, cls=''):
    return '<section class="cn %s" data-de="%.2f" data-ate="%.2f">%s</section>' % (cls, T[k], T[k2], inner)

# ---------- peças ----------
def planta(x, y, s, rot=0):
    fol = ''.join('<ellipse rx="60" ry="17" cx="46" transform="rotate(%.1f)" fill="%s"/><line x1="6" x2="98" stroke="#1F5C3A" stroke-width="2" opacity=".35" transform="rotate(%.1f)"/>' % (i * 32.7 + rot, ['#2E8B57', '#3FA96B', '#247A49'][i % 3], i * 32.7 + rot) for i in range(11))
    return '<svg class="pl" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx" viewBox="-110 -110 220 220"><circle r="92" fill="rgba(60,45,20,.16)" cx="10" cy="14"/>%s<circle r="13" fill="#1F5C3A"/></svg>' % (x, y, s, s, fol)
def espreg(x, y, rot):
    return '<div class="esp" style="left:%dpx;top:%dpx;transform:rotate(%ddeg)"><i></i></div>' % (x, y, rot)
POTE_CIMA = '<div class="potec"><b>CLORO</b></div>'
def quintal(agua_limpa_trilha='', extra='', dentro=''):
    return ('<div class="deck"></div><div class="guarda"><i></i></div><div class="toalha"></div>' + planta(40, 196, 250) + planta(828, 1090, 270, 14) + planta(22, 980, 180, 40) + espreg(56, 520, -4)
            + '<div class="borda"><div class="agua" data-deriva="9,5"><div class="luz" data-deriva="-14,8"></div></div>'
            + '<div class="agua limpa" data-deriva="9,5"%s><div class="luz" data-deriva="-14,8"></div></div>' % agua_limpa_trilha
            + '<div class="sombra-b"></div><div class="degraus"></div>' + dentro + '</div><div class="escada"><i></i><i></i></div><div class="lugar-pote">' + POTE_CIMA + '</div>' + extra)
def colher_cima(tr, extra=''):
    return '<div class="colc"%s><i class="cabo"></i><i class="copo"><i class="po"%s></i></i></div>' % (tr, extra)
def graos(cx, cy, t0, n=16, raio=150):
    h = ''
    for i in range(n):
        a = random.uniform(0, 6.283); r = random.uniform(.3, 1) * raio; d = random.uniform(0, .25); s = random.randint(11, 19)
        h += '<i class="grao" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"%s></i>' % (cx, cy, s, s, A(
            ['o', 0, 1, t0 + d, t0 + d + .08, 'lin'], ['x', 0, r * math.cos(a), t0 + d, t0 + d + .7, 'out'], ['y', 0, r * math.sin(a), t0 + d, t0 + d + .7, 'out'],
            ['o', 1, 0, t0 + d + .7, t0 + d + 1.5, 'lin'], ['s', 1, .3, t0 + d + .7, t0 + d + 1.5, 'lin']))
    return h
COLHER = '<svg viewBox="0 0 200 200"><path class="mo" d="M36 92 Q92 14 148 92 Z"/><circle class="mo" cx="60" cy="74" r="7"/><circle class="mo" cx="126" cy="72" r="6"/><path class="cp" d="M26 90 H158 L146 168 Q144 182 130 182 H54 Q40 182 38 168 Z"/><rect class="cp" x="150" y="92" width="46" height="20" rx="10"/></svg>'
MARCA = '<svg class="mk" viewBox="0 0 64 64"><defs><linearGradient id="mgZ" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#18A0E8"/><stop offset="1" stop-color="#075A96"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#mgZ)"/><circle cx="46" cy="17" r="6" fill="#FFC83A"/><path d="M10 34q7-7 14 0t14 0 14 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M10 47q7-7 14 0t14 0 14 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/></svg>'

# ---------- S1 + S2: não joga mais cloro / três dias ----------
s = T['s1']; s2 = T['s2']; k = K['s1']; k2 = K['s2']
pare = '<div class="pare"%s><i></i></div>' % A(['s', .2, 1, s + k * .42, s + k * .78, 'back'], ['o', 0, 1, s + k * .42, s + k * .55, 'lin'], ['o', 1, 0, s2 - .1, s2 + k2 * .2, 'lin'], ['s', 1, 1.25, s2 - .1, s2 + k2 * .2, 'in'])
colher1 = colher_cima(A(['x', 250, 0, s, s + k * .5, 'out'], ['y', 40, 0, s, s + k * .5, 'out'], ['r', 0, -24, s + k * .1, s + k * .5, 'out'], ['r', -24, -19, s + k * .5, s + k * .62, 'io'], ['r', -19, -26, s + k * .62, s + k * .74, 'io'], ['r', -26, -24, s + k * .74, s + k * .86, 'io'],
                         ['x', 0, 330, s2 - .05, s2 + k2 * .35, 'in'], ['o', 1, 0, s2 + k2 * .1, s2 + k2 * .35, 'lin']))
dias = ''
for i, (nome, t0) in enumerate([('Anteontem', s2 + k2 * .25), ('Ontem', s2 + k2 * 1.05), ('Hoje', s2 + k2 * 1.85)]):
    x = 36 + i * 175
    dias += '<div class="dia" style="left:%dpx"%s>%s</div>' % (x, A(['y', -30, 0, t0, t0 + .3, 'back'], ['o', 0, 1, t0, t0 + .15, 'lin']), nome)
    dias += '<div class="colc mini" style="left:%dpx;top:150px"%s><i class="cabo"></i><i class="copo"><i class="po"%s></i></i></div>' % (x + 22, A(['o', 0, 1, t0 + .05, t0 + .2, 'lin'], ['r', 0, -70, t0 + .2, t0 + .5, 'io'], ['o', 1, 0, t0 + 1.0, t0 + 1.3, 'lin']), A(['s', 1, 0, t0 + .3, t0 + .55, 'in']))
    dias += graos(x + 75, 300 + i * 46, t0 + .4, 14, 130)
tres = '<div class="tresd"%s><b>3 dias</b> de cloro</div>' % A(['s', .6, 1, s2 + k2 * 2.75, s2 + k2 * 3.1, 'back'], ['o', 0, 1, s2 + k2 * 2.75, s2 + k2 * 2.9, 'lin'])
S12 = cena('s1', 's3', quintal(dentro=dias + tres, extra='<div class="lugar-colher">' + colher1 + pare + '</div><div class="faixa1"%s>Não jogue mais cloro<br>na piscina verde</div>' % A(['s', .5, 1, T['s1'] + .05, T['s1'] + .4, 'back'], ['o', 0, 1, T['s1'] + .05, T['s1'] + .2, 'lin'], ['r', -2, -2, 0, 0.01, 'lin'])), 'quintal')

# ---------- S3: o cloro tá aí, só não tá trabalhando ----------
s = T['s3']; k = K['s3']; gr = ''
for i in range(9):
    x = random.randint(110, 900); y = random.randint(420, 1180); w = random.randint(46, 78)
    gr += '<div class="gsub" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx" data-flut="%d,%d,%.1f,%.2f"%s><i>z</i><i>z</i></div>' % (
        x, y, w, w, random.randint(8, 18), random.randint(10, 22), random.uniform(3.2, 5), random.random(), A(['o', 0, 1, s + k * .1 + i * .06, s + k * .4 + i * .06, 'lin'], ['s', .5, 1, s + k * .1 + i * .06, s + k * .5 + i * .06, 'back']))
S3 = cena('s3', 's4', '<div class="fundo-sub"><div class="luz2" data-deriva="-20,6"></div></div>' + gr
          + '<div class="etq"%s><i></i>cloro parado</div>' % A(['y', -40, 0, s + k * .5, s + k * .85, 'back'], ['o', 0, 1, s + k * .5, s + k * .7, 'lin']), 'subm')

# ---------- S4: pH alto, de 4 medidas só 1 funciona, 3 vão pro ralo ----------
s = T['s4']; k = K['s4']
ang = lambda p: (p - 6.8) * 112.5
rot = lambda p: ang(p) - 90
rot_l = ''
for p, txt in [(6.8, '6,8'), (7.4, '7,4'), (8.0, '8,0')]:
    a = math.radians(180 - ang(p)); rot_l += '<span style="left:%dpx;top:%dpx">%s</span>' % (350 + 352 * math.cos(a) - 40, 350 - 352 * math.sin(a) - 22, txt)
medidor = ('<div class="med"%s><div class="arco"></div>%s<div class="pont"%s><i></i></div><div class="eixo"></div>'
           '<div class="leit">pH <b data-num="7.4,8.0,%.2f,%.2f,1"></b></div><div class="zona"%s>cloro fraco</div></div>') % (
    A(['s', .8, 1, s, s + k * .35, 'back'], ['o', 0, 1, s, s + k * .2, 'lin']), rot_l, A(['r', rot(7.4), rot(8.0), s + k * .45, s + k * 1.25, 'back']), s + k * .45, s + k * 1.2,
    A(['s', 0, 1, s + k * 1.25, s + k * 1.55, 'back']))
cols = ''
for i in range(4):
    x = 96 + i * 228; t0 = CL('s4', 1, s + k * 1.4) - .12 + i * .1
    if i == 0:
        cols += '<div class="col4" style="left:%dpx"%s><div class="anel"%s>%s</div><b%s>trabalha</b></div>' % (x, A(['y', 50, 0, t0, t0 + .3, 'back'], ['o', 0, 1, t0, t0 + .15, 'lin']), A(['--g', 0, 1, CL('s4', 2, s + k * 2.9) + .05, CL('s4', 2, s + k * 2.9) + .4, 'out']), COLHER, A(['o', 0, 1, CL('s4', 2, s + k * 2.9) + .1, CL('s4', 2, s + k * 2.9) + .4, 'lin']))
    else:
        tq = CL('s4', 3, s + k * 4.5) - .05 + (i - 1) * .14; tc = tq + .55
        cols += '<div class="col4" style="left:%dpx"%s><div%s>%s</div><div class="moeda"%s>R$</div></div>' % (
            x, A(['y', 50, 0, t0, t0 + .3, 'back'], ['o', 0, 1, t0, t0 + .15, 'lin']),
            A(['o', 1, 0, tq, tq + .3, 'lin'], ['s', 1, .7, tq, tq + .3, 'in']),
            COLHER, A(['o', 0, 1, tq + .05, tq + .3, 'lin'], ['s', .4, 1, tq + .05, tq + .4, 'back'], ['y', 0, 330, tc, tc + .7, 'in'], ['x', 0, (1 - i) * 150 + 84, tc, tc + .7, 'io'], ['r', 0, 200 + i * 40, tc, tc + .7, 'lin'], ['s', 1, .35, tc + .45, tc + .75, 'in'], ['o', 1, 0, tc + .6, tc + .78, 'lin']))
ralo = '<div class="ralo"%s><i></i><i></i><i></i><i></i><i></i></div>' % A(['o', 0, 1, CL('s4', 3, s + k * 4.5) - .3, CL('s4', 3, s + k * 4.5), 'lin'], ['y', 30, 0, CL('s4', 3, s + k * 4.5) - .3, CL('s4', 3, s + k * 4.5), 'out'])
S4 = cena('s4', 's5', medidor + '<div class="fila4">' + cols + '</div>' + ralo, 'azul')

# ---------- S5: tá no rótulo ----------
s = T['s5']; k = K['s5']
pote = ('<div class="potel"%s><div class="tampa"></div><div class="corpo"><div class="rot"><div class="faixa-r">Cloro granulado</div>'
        '<div class="modo"><b>Modo de usar</b><p><mark%s>1. Meça e ajuste a alcalinidade e o pH.</mark></p><p>2. Com o filtro ligado, aplique o produto.</p><p>3. Dose em gramas por 1.000 litros.</p></div></div></div></div>') % (
    A(['y', 120, 0, s, s + k * .45, 'out'], ['o', 0, 1, s, s + k * .2, 'lin'], ['s', 1, 1.12, s + k * .5, s + k * 1.4, 'io'], ['y', 0, -70, CL('s5', 2, s + k * 2.5) - .3, CL('s5', 2, s + k * 2.5) + .1, 'io'], ['s', 1.12, .86, CL('s5', 2, s + k * 2.5) - .3, CL('s5', 2, s + k * 2.5) + .1, 'io']),
    A(['--w', 0, 100, CL('s5', 1, s + k * .9), CL('s5', 1, s + k * .9) + .8, 'io']))
ordem = ''
for i, (n, cor, t0) in enumerate([('Alcalinidade', '#075A96', CL('s5', 2, s + k * 2.6)), ('pH', '#075A96', CL('s5', 2, s + k * 2.6) + CLD('s5', 2, 1.8) * .62), ('Cloro', '#FFC83A', CL('s5', 2, s + k * 2.6) + CLD('s5', 2, 1.8) + .12)]):
    ordem += '<div class="passo%s" style="left:%dpx"%s><i>%d</i><b>%s</b></div>' % (' sol' if i == 2 else '', 60 + i * 330, A(['y', 60, 0, t0, t0 + .32, 'back'], ['o', 0, 1, t0, t0 + .15, 'lin'], ['--on', 0, 1, t0 + .25, t0 + .5, 'out']), i + 1, n)
S5 = cena('s5', 's6', pote + '<div class="passos">' + ordem + '</div>', 'claro')

# ---------- S6: quanto de cada um, pra sua piscina? ----------
s = T['s6']; k = K['s6']
dims = ('<div class="dim h"%s><span>3 m</span></div><div class="dim v"%s><span>6 m</span></div>' % (A(['--k', 0, 1, s + k * .15, s + k * .6, 'out'], ['o', 0, 1, s + k * .15, s + k * .3, 'lin']), A(['--k', 0, 1, s + k * .3, s + k * .75, 'out'], ['o', 0, 1, s + k * .3, s + k * .45, 'lin']))
        + '<div class="vol"%s><b data-num="0,23400,%.2f,%.2f,0"></b> litros</div>' % (A(['s', .6, 1, s + k * .6, s + k * .95, 'back'], ['o', 0, 1, s + k * .6, s + k * .75, 'lin']), s + k * .65, s + k * 1.45))
tags = ''
for i, (n, u) in enumerate([('Alcalinidade', 'g'), ('pH', 'mL'), ('Cloro', 'g')]):
    t0 = CL('s6', 1, s + k * 1.6) - .1 + i * .2
    tags += '<div class="tag" style="top:%dpx"%s>%s <b data-flut="0,5,1.1,%.2f">?</b> %s</div>' % (556 + i * 120, A(['x', -80, 0, t0, t0 + .3, 'back'], ['o', 0, 1, t0, t0 + .15, 'lin']), n, i * .3, u)
S6 = cena('s6', 's7', quintal(dentro=tags, extra=dims), 'quintal')

# ---------- S8: na ordem certa, a água volta ----------
s = T['s8v']; k = K['s8']
brilhos = ''
for i in range(14):
    x = random.randint(40, 470); y = random.randint(60, 860); t0 = s + k * .9 + random.uniform(0, 1.6); z = random.randint(26, 52)
    brilhos += '<i class="brilho" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"%s></i>' % (x, y, z, z, A(['s', 0, 1, t0, t0 + .25, 'out'], ['s', 1, 0, t0 + .35, t0 + .8, 'in'], ['r', 0, 90, t0, t0 + .8, 'lin']))
boia = '<div class="boia" data-flut="10,14,5,0.2"%s></div>' % A(['s', 0, 1, s + k * 1.5, s + k * 1.9, 'back'])
nota = '<div class="nota8"%s>Água muito verde pode levar de 2 a 3 dias.</div>' % A(['o', 0, 1, s + k * 1.7, s + k * 2.0, 'lin'], ['y', 20, 0, s + k * 1.7, s + k * 2.0, 'out'])
S8 = cena('s8v', 's9', quintal(agua_limpa_trilha=A(['--r', 0, 1150, CL('s8', 1, s + k * .9) - .3, CL('s8', 1, s + k * .9) + 1.0, 'io']), dentro=brilhos + boia, extra=nota + planta(830, 250, 210, 60)), 'quintal volta')

# ---------- S9: preço ----------
s = T['s9']; k = K['s9']
S9 = cena('s9', 's10', '''<div class="precos">
 <div class="lin-p"%s><span>Um frasco de algicida de choque</span><div class="trilho"><i class="b1"%s></i><i class="b1b"%s></i></div><em>R$ 28 a R$ 48</em></div>
 <div class="lin-p nos"%s><span>%s Piscina no Ponto</span><div class="trilho"><i class="b2"%s></i></div><em><b>R$ 17,90</b></em><u%s>pagamento único</u><u%s>sem mensalidade</u></div>
</div>''' % (A(['y', 60, 0, CL('s9', 2, s + k * 3.0) - .1, CL('s9', 2, s + k * 3.0) + .25, 'out'], ['o', 0, 1, CL('s9', 2, s + k * 3.0) - .1, CL('s9', 2, s + k * 3.0) + .1, 'lin']), A(['--k', 0, 1, CL('s9', 2, s + k * 3.0) + .2, CL('s9', 2, s + k * 3.0) + .8, 'out']), A(['--k', 0, 1, CL('s9', 2, s + k * 3.0) + .5, CL('s9', 2, s + k * 3.0) + 1.0, 'out']),
              A(['y', 60, 0, s + k * .1, s + k * .45, 'out'], ['o', 0, 1, s + k * .1, s + k * .3, 'lin']), MARCA, A(['--k', 0, 1, s + k * .4, s + k * 1.0, 'out']),
              A(['s', 0, 1, s + k * 1.9, s + k * 2.2, 'back']), A(['s', 0, 1, s + k * 2.1, s + k * 2.4, 'back'])), 'azul')

# ---------- S10: cartão final ----------
s = T['s10']; k = K['s10']
def ent(d): return A(['y', 34, 0, s + k * d, s + k * d + .35, 'out'], ['o', 0, 1, s + k * d, s + k * d + .25, 'lin'])
S10 = cena('s10', 'fim', '''<div class="mrc"%s>%s<b>Piscina no Ponto</b></div>
 <h1%s>Teste grátis<br>da sua piscina</h1>
 <p class="sub"%s>Toque em como está a água, informe o tamanho e veja a dose.</p>
 <div class="preco"%s>App completo: R$ 17,90</div>
 <p class="mini"%s>Pagamento único. Garantia de 7 dias.</p>
 <div class="saiba"%s>Toque em <b>Saiba mais</b><svg viewBox="0 0 80 80" data-flut="0,10,0.9,0"><path d="M16 22l24 22 24-22M16 44l24 22 24-22" fill="none" stroke="#FFC83A" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
 <div class="fone"%s><div class="tela"><img src="telas/a.png"></div></div>''' % (ent(0), MARCA, ent(.1), ent(.3), ent(.5), ent(.7), ent(2.4), A(['y', 460, 0, s + k * .2, s + k * .95, 'out'])), 'azul fimc')

CSS = r'''
@font-face{font-family:"Bric";font-weight:600 800;src:url(../v3/f/bric.woff2) format("woff2")}
@font-face{font-family:"Fig";font-weight:400 800;src:url(../v3/f/fig.woff2) format("woff2")}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#000;overflow:hidden}
body{width:1080px;height:1920px;font-family:"Fig",sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
.cn{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;display:none}
.cn i{font-style:normal}
.azul{background:radial-gradient(1200px 900px at 50% 10%,#0B6FB3 0%,#053A66 46%,#04284A 100%)}
.claro{background:linear-gradient(180deg,#F4FAFD,#DDEEF7)}
/* quintal visto de cima */
.deck{position:absolute;inset:0;background:#E9DDC8;background-image:linear-gradient(transparent calc(100% - 3px),rgba(120,96,60,.16) 0),linear-gradient(90deg,transparent calc(100% - 3px),rgba(120,96,60,.16) 0),radial-gradient(900px 1300px at 50% 40%,rgba(255,255,255,.35),rgba(140,110,70,.22));background-size:180px 180px,180px 180px,100% 100%}
.borda{position:absolute;left:244px;top:274px;width:592px;height:992px;border-radius:88px;background:#F6F1E8;box-shadow:0 22px 0 -2px rgba(110,84,48,.2),0 40px 60px -10px rgba(80,60,30,.35),inset 0 0 0 3px rgba(255,255,255,.9)}
.agua{position:absolute;left:26px;top:26px;width:540px;height:940px;border-radius:64px;overflow:hidden;background:url(../v3/img/agua-verde.webp) 0 0/560px auto}
.agua.limpa{background-image:url(../v3/img/agua-limpa.webp);clip-path:circle(calc(var(--r,0)*1px) at 50% 48%)}
.luz{position:absolute;inset:0;background:url(../v3/img/luz.webp) 0 0/620px;mix-blend-mode:soft-light;opacity:.7}
.sombra-b{position:absolute;left:26px;top:26px;width:540px;height:940px;border-radius:64px;box-shadow:inset 0 26px 50px rgba(8,40,30,.5),inset 0 0 0 5px rgba(255,255,255,.35);pointer-events:none}
.degraus{position:absolute;left:26px;top:26px;width:190px;height:190px;border-radius:64px 0 190px 0;background:rgba(255,255,255,.16);box-shadow:inset -10px -10px 0 rgba(255,255,255,.14)}
.escada{position:absolute;left:800px;top:900px;width:74px;height:120px}
.escada i{position:absolute;left:0;width:74px;height:14px;border-radius:7px;background:linear-gradient(#fff,#B9C7D1);box-shadow:0 6px 6px rgba(60,50,30,.3)}
.escada i+i{top:70px}
.pl{position:absolute;filter:drop-shadow(0 10px 10px rgba(60,45,20,.25))}
.esp{position:absolute;width:150px;height:340px;border-radius:30px;background:repeating-linear-gradient(180deg,#fff 0 36px,#D9E5EC 36px 42px);box-shadow:14px 20px 0 rgba(90,68,36,.2)}
.esp i{position:absolute;left:20px;top:16px;width:110px;height:62px;border-radius:22px;background:#8CCBF0}
.lugar-pote{position:absolute;left:868px;top:770px}
.potec{width:170px;height:170px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#2A9DEB,#0A64AB 70%);border:14px solid #F2F5F7;box-shadow:12px 16px 0 rgba(90,68,36,.22),inset 0 0 0 3px rgba(255,255,255,.3);display:grid;place-items:center}
.potec b{font:800 26px "Fig";letter-spacing:.06em;color:#fff;transform:rotate(-16deg)}
.lugar-colher{position:absolute;left:560px;top:700px;width:10px;height:10px}
.colc{position:absolute;left:-60px;top:-60px;width:210px;height:120px;transform-origin:60px 60px;filter:drop-shadow(10px 16px 6px rgba(20,50,30,.35))}
.colc .cabo{position:absolute;left:104px;top:46px;width:106px;height:28px;border-radius:14px;background:linear-gradient(#9AD9FA,#5BB8EA)}
.colc .copo{position:absolute;left:0;top:0;width:120px;height:120px;border-radius:50%;background:#7CCBF2;border:9px solid #BFE9FD;display:grid;place-items:center}
.colc .po{width:84px;height:84px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#fff,#E4EEF4);box-shadow:inset 0 0 0 3px #fff, inset -6px -8px 10px rgba(120,150,170,.35)}
.colc.mini{left:auto;width:150px;height:86px;transform-origin:43px 43px;z-index:3}
.colc.mini .copo{width:86px;height:86px;border-width:7px}.colc.mini .po{width:60px;height:60px}.colc.mini .cabo{left:76px;top:32px;width:74px;height:22px}
.pare{position:absolute;left:-150px;top:-150px;width:300px;height:300px;border-radius:50%;border:30px solid #E5391F;box-shadow:0 0 0 8px rgba(255,255,255,.9),0 20px 40px rgba(120,20,10,.35)}
.pare i{position:absolute;left:50%;top:50%;width:270px;height:30px;margin:-15px 0 0 -135px;background:#E5391F;transform:rotate(45deg);border-radius:4px}
.dia{position:absolute;top:70px;width:150px;padding:13px 0 15px;border-radius:999px;background:#fff;color:#062C47;font:700 25px "Fig";text-align:center;box-shadow:0 8px 16px rgba(10,40,30,.3);z-index:4}
.grao{position:absolute;border-radius:50%;background:#fff;box-shadow:0 2px 3px rgba(20,60,40,.35);z-index:2}
.tresd{position:absolute;left:0;right:0;top:560px;text-align:center;font:700 44px "Fig";color:#fff;text-shadow:0 4px 14px rgba(10,40,20,.7);z-index:5}
.tresd b{display:block;font:800 128px/1 "Bric";letter-spacing:-.03em}
.guarda{position:absolute;left:36px;top:1530px;width:350px;height:350px;border-radius:50%;background:repeating-conic-gradient(#fff 0 45deg,#2A9DEB 45deg 90deg);box-shadow:18px 24px 0 rgba(90,68,36,.2),inset 0 0 0 6px rgba(255,255,255,.6)}
.guarda i{position:absolute;left:50%;top:50%;width:34px;height:34px;margin:-17px;border-radius:50%;background:#fff;box-shadow:0 0 0 6px #0A64AB}
.toalha{position:absolute;left:720px;top:1560px;width:210px;height:330px;border-radius:18px;background:repeating-linear-gradient(90deg,#FFC83A 0 30px,#fff 30px 60px);transform:rotate(8deg);box-shadow:12px 16px 0 rgba(90,68,36,.18)}
.faixa1{position:absolute;left:130px;top:96px;width:820px;padding:20px 0 26px;border-radius:30px;background:#E5391F;color:#fff;font:800 52px/1.08 "Bric";letter-spacing:-.02em;text-align:center;box-shadow:0 0 0 7px #fff,0 22px 40px -10px rgba(120,20,10,.5);z-index:9}
/* debaixo d'água */
.subm{background:linear-gradient(180deg,#6FA234 0%,#3E7426 38%,#1E4A1D 100%)}
.fundo-sub{position:absolute;inset:0}
.luz2{position:absolute;inset:0;background:url(../v3/img/luz.webp) 0 0/900px;mix-blend-mode:soft-light;opacity:.9;-webkit-mask:linear-gradient(#000,transparent 75%)}
.gsub{position:absolute;border-radius:28%;background:linear-gradient(145deg,#fff,#D8E4DC);box-shadow:0 14px 24px rgba(10,30,10,.35),inset -6px -8px 12px rgba(120,150,130,.35)}
.gsub i{position:absolute;right:-18px;top:-34px;font:800 34px "Bric";color:rgba(255,255,255,.85)}
.gsub i+i{right:-44px;top:-66px;font-size:24px;opacity:.6}
.etq{position:absolute;left:50%;top:290px;margin-left:-210px;width:420px;padding:20px 0 24px;border-radius:999px;background:rgba(4,30,12,.55);font:700 44px "Fig";text-align:center;backdrop-filter:blur(6px)}
.etq i{display:inline-block;width:22px;height:22px;border-radius:50%;background:#B8C4BC;margin-right:16px;vertical-align:4px}
/* medidor */
.med{position:absolute;left:190px;top:300px;width:700px;height:470px;transform-origin:50% 75%}
.arco{position:absolute;left:0;top:0;width:700px;height:350px;overflow:hidden}
.arco::before{content:"";position:absolute;left:0;top:0;width:700px;height:700px;border-radius:50%;background:conic-gradient(from 270deg,#F2994A 0 45deg,#2DBE7E 45deg 90deg,#FFC83A 90deg 112.5deg,#E5484D 112.5deg 180deg,transparent 180deg);-webkit-mask:radial-gradient(circle,transparent 0 246px,#000 248px 320px,transparent 322px)}
.med span{position:absolute;width:80px;text-align:center;font:700 30px "Fig";color:#CFEBFA}
.pont{position:absolute;left:350px;top:350px;width:0;height:0}
.pont i{position:absolute;left:-9px;top:-250px;width:18px;height:262px;border-radius:9px 9px 4px 4px;background:#fff;box-shadow:0 6px 14px rgba(0,20,40,.5)}
.eixo{position:absolute;left:318px;top:318px;width:64px;height:64px;border-radius:50%;background:#fff;box-shadow:0 0 0 12px #053A66}
.leit{position:absolute;left:0;right:0;top:392px;text-align:center;font:800 96px/1 "Bric";letter-spacing:-.03em}
.zona{position:absolute;left:468px;top:150px;padding:10px 22px 13px;border-radius:999px;background:#E5484D;font:800 30px "Fig";white-space:nowrap;transform-origin:0 50%}
.fila4{position:absolute;left:0;top:800px;width:1080px;height:330px}
.col4{position:absolute;top:0;width:204px;text-align:center}
.col4 svg{display:block;width:204px}
.col4 .mo{fill:#fff}.col4 .cp{fill:#7CCBF2}
.col4 .anel{border-radius:40px;box-shadow:0 0 0 calc(var(--g,0)*9px) #FFC83A,0 0 calc(var(--g,0)*70px) calc(var(--g,0)*8px) rgba(255,200,58,.6)}
.col4 b{display:block;margin-top:14px;font:800 36px "Fig";color:#FFC83A}
.moeda{position:absolute;left:32px;top:34px;width:140px;height:140px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE58A,#F5B301 70%);border:8px solid #D99400;display:grid;place-items:center;font:800 50px "Bric";color:#8A5A00;box-shadow:0 12px 20px rgba(0,20,40,.4)}
.ralo{position:absolute;left:330px;top:1170px;width:420px;height:70px;border-radius:22px;background:#021A30;box-shadow:inset 0 8px 14px rgba(0,0,0,.6),0 0 0 4px rgba(255,255,255,.12);display:flex;justify-content:center;align-items:center;gap:26px}
.ralo i{width:36px;height:12px;border-radius:6px;background:#000}
/* pote de lado */
.potel{position:absolute;left:250px;top:330px;width:580px;height:640px;transform-origin:50% 40%}
.tampa{position:absolute;left:0;top:0;width:580px;height:96px;border-radius:40px 40px 18px 18px;background:linear-gradient(#2A9DEB,#0A64AB);box-shadow:inset 0 -10px 0 rgba(0,40,80,.25),0 10px 14px rgba(6,44,71,.25)}
.corpo{position:absolute;left:24px;top:84px;width:532px;height:548px;border-radius:14px 14px 56px 56px;background:linear-gradient(90deg,#D5DEE5,#fff 20%,#fff 68%,#CBD6DE);box-shadow:0 30px 50px -18px rgba(6,44,71,.45)}
.rot{position:absolute;left:36px;top:52px;width:460px;border-radius:20px;overflow:hidden;background:#fff;box-shadow:0 0 0 4px #0A86CC}
.faixa-r{padding:16px 24px 20px;background:#0A86CC;font:800 38px "Bric";color:#fff}
.modo{padding:20px 24px 26px;color:#062C47;font:500 27px/1.36 "Fig"}
.modo b{display:block;font:800 25px "Fig";color:#075A96;margin-bottom:8px}
.modo p{margin-top:9px}
.modo mark{color:inherit;font-weight:700;padding:2px 4px;border-radius:5px;background:linear-gradient(#FFDD70,#FFDD70) 0 50%/calc(var(--w,0)*1%) 100% no-repeat}
.passos{position:absolute;left:0;top:1010px;width:1080px;height:230px}
.passo{position:absolute;top:0;width:300px;height:210px;border-radius:40px;background:color-mix(in srgb,#075A96 calc(var(--on,0)*100%),#fff);color:color-mix(in srgb,#fff calc(var(--on,0)*100%),#062C47);box-shadow:0 0 0 3px #C9DDEA,0 18px 30px -14px rgba(6,44,71,.4);text-align:center}
.passo.sol{background:color-mix(in srgb,#FFC83A calc(var(--on,0)*100%),#fff);color:#062C47}
.passo i{display:grid;place-items:center;width:78px;height:78px;margin:24px auto 12px;border-radius:50%;background:#EAF3F9;color:#075A96;font:800 46px "Bric"}
.passo b{font:800 40px "Bric";letter-spacing:-.02em}
/* medidas */
.dim{position:absolute;color:#062C47;font:800 40px "Bric"}
.dim span{position:absolute;padding:8px 24px 12px;border-radius:999px;background:#fff;box-shadow:0 8px 16px rgba(60,45,20,.25);white-space:nowrap}
.dim.h{left:244px;top:226px;width:592px;height:6px;background:#062C47;border-radius:3px;transform:scaleX(var(--k,0))}
.dim.h span{left:50%;top:-34px;transform:translateX(-50%) scaleX(calc(1/max(var(--k,0),.05)))}
.dim.v{left:196px;top:274px;width:6px;height:992px;background:#062C47;border-radius:3px;transform:scaleY(var(--k,0))}
.dim.v span{left:-58px;top:50%;transform:translateY(-50%) scaleY(calc(1/max(var(--k,0),.05)))}
.vol{position:absolute;left:0;right:0;top:420px;text-align:center;font:700 44px "Fig";color:#fff;text-shadow:0 4px 14px rgba(10,40,20,.7)}
.vol b{display:block;font:800 132px/1 "Bric";letter-spacing:-.03em}
.tag{position:absolute;left:96px;width:400px;padding:22px 0 26px;border-radius:26px;background:#fff;color:#062C47;font:700 38px "Fig";text-align:center;box-shadow:0 12px 22px rgba(10,40,30,.35)}
.tag b{display:inline-block;font:800 46px "Bric";color:#E5391F;margin:0 6px}
/* água volta */
.brilho{position:absolute;background:#fff;clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%);filter:drop-shadow(0 0 10px #fff);z-index:3}
.boia{position:absolute;left:300px;top:560px;width:170px;height:170px;border-radius:50%;background:repeating-conic-gradient(#FF6F9C 0 30deg,#fff 30deg 60deg);-webkit-mask:radial-gradient(circle,transparent 0 44px,#000 45px);filter:drop-shadow(8px 14px 8px rgba(0,60,90,.35));z-index:4}
.nota8{position:absolute;left:170px;width:740px;top:150px;padding:16px 0 19px;border-radius:999px;background:rgba(255,255,255,.9);text-align:center;font:600 31px "Fig";color:#3D3320;box-shadow:0 10px 20px rgba(90,68,36,.2)}
/* preço */
.precos{position:absolute;left:70px;top:330px;width:940px;display:grid;gap:44px}
.lin-p{padding:34px 36px 38px;border-radius:40px;background:rgba(255,255,255,.08);box-shadow:inset 0 0 0 2px rgba(255,255,255,.16)}
.lin-p span{display:flex;align-items:center;gap:16px;font:700 38px "Fig";color:#DFF1FB}
.lin-p .mk{width:62px;height:62px}
.trilho{position:relative;margin-top:22px;height:44px;border-radius:22px;background:rgba(255,255,255,.1)}
.trilho i{position:absolute;left:0;top:0;height:44px;border-radius:22px;transform-origin:0 50%;transform:scaleX(var(--k,0))}
.b1{width:505px;background:#6FB7E0}.b1b{left:505px!important;width:363px;background:repeating-linear-gradient(90deg,#6FB7E0 0 14px,rgba(111,183,224,.35) 14px 26px);border-radius:0 22px 22px 0!important}
.b2{width:324px;background:#FFC83A}
.lin-p em{display:block;margin-top:18px;font:800 62px/1 "Bric";font-style:normal;letter-spacing:-.02em}
.lin-p.nos{background:#fff;color:#062C47;box-shadow:0 0 0 6px #FFC83A,0 30px 60px -20px rgba(0,20,40,.6)}
.lin-p.nos span{color:#062C47}.lin-p.nos .trilho{background:#EAF3F9}
.lin-p.nos em b{font-size:124px;letter-spacing:-.035em}
.lin-p u{display:inline-block;margin:22px 12px 0 0;padding:12px 26px 15px;border-radius:999px;background:#075A96;color:#fff;font:700 32px "Fig";text-decoration:none;transform-origin:0 50%}
/* cartão final */
.fimc{text-align:center}
.fimc .mrc{position:absolute;left:0;right:0;top:290px;display:flex;justify-content:center;align-items:center;gap:24px;font:700 54px "Bric"}
.fimc .mk{width:104px;height:104px}
.fimc h1{position:absolute;left:40px;right:40px;top:450px;font:800 132px/1 "Bric";letter-spacing:-.035em}
.fimc .sub{position:absolute;left:110px;right:110px;top:742px;font:500 44px/1.25 "Fig";color:#CFEBFA}
.fimc .preco{position:absolute;left:50%;top:890px;margin-left:-360px;width:720px;background:#FFC83A;color:#062C47;font:800 60px "Bric";padding:22px 0 28px;border-radius:999px}
.fimc .mini{position:absolute;left:0;right:0;top:1030px;font:500 38px "Fig";color:#A9D3EA}
.fimc .saiba{position:absolute;left:0;right:0;top:1105px;font:700 44px "Fig";color:#fff}
.fimc .saiba b{color:#FFC83A}
.fimc .saiba svg{display:block;width:72px;height:72px;margin:10px auto 0}
.fone{position:absolute;left:90px;top:1330px;width:900px;height:1700px;border-radius:98px;background:#0A1B28;box-shadow:0 0 0 3px rgba(255,255,255,.16),0 50px 120px rgba(0,16,34,.6)}
.tela{position:absolute;left:20px;top:20px;width:390px;height:760px;transform:scale(2.20513);transform-origin:0 0;border-radius:36px;overflow:hidden;background:#EEF5F9}
.tela img{display:block;width:390px}
/* legenda */
.leg{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:50;font-family:"Bric",sans-serif;font-weight:800;font-size:92px;line-height:1.04;letter-spacing:-.02em;text-align:center}
.leg div{position:absolute;left:40px;right:40px;display:none}
.leg div.on{display:block}
.leg span{display:inline-block;padding:0 .11em;color:#fff;text-shadow:0 4px 0 rgba(3,24,44,.55),0 10px 34px rgba(3,24,44,.75);-webkit-text-stroke:10px rgba(3,24,44,.92);paint-order:stroke fill}
.leg span.at{color:#FFC83A}
'''
JS = r'''
var q=new URLSearchParams(location.search), C=q.get('c')||'cenas';
var LEG=%s, FIM=%s;
var ez={lin:function(k){return k},out:function(k){return 1-Math.pow(1-k,3)},'in':function(k){return k*k*k},io:function(k){return k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2},back:function(k){var c=1.70158;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)}};
var els=[].map.call(document.querySelectorAll('[data-a],[data-flut]'),function(e){var a=e.dataset.a?JSON.parse(e.dataset.a):[],f=e.dataset.flut?e.dataset.flut.split(',').map(Number):null;return {e:e,a:a,f:f,mov:!!f||a.some(function(k){return k[0].length===1&&'xyrs'.indexOf(k[0])>=0})}});
var der=[].map.call(document.querySelectorAll('[data-deriva]'),function(e){return {e:e,v:e.dataset.deriva.split(',').map(Number)}});
var nums=[].map.call(document.querySelectorAll('[data-num]'),function(e){return {e:e,v:e.dataset.num.split(',').map(Number)}});
var cns=[].slice.call(document.querySelectorAll('.cn'));
var leg=document.querySelector('.leg'), pags=[];
LEG.forEach(function(p){var d=document.createElement('div'), pal=[]; d.style.top=p[3]+'px';
  p[2].split('|').forEach(function(l,i){ if(i) d.appendChild(document.createElement('br')); l.split(' ').forEach(function(w){var s=document.createElement('span'); s.textContent=w; d.appendChild(s); pal.push(s)})});
  leg.appendChild(d); pags.push({d:d,t0:p[0],t1:p[1],pal:pal})});
if(C==='leg'){document.documentElement.style.background='transparent';document.body.style.background='transparent';cns.forEach(function(c){c.remove()});cns=[]}
else leg.remove();
function fmt(v,dec){return dec?v.toFixed(dec).replace('.',','):Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')}
window.vaiPara=function(t){
  cns.forEach(function(c){var a=+c.dataset.de,b=+c.dataset.ate,on=t>=a&&t<b+.2; c.style.display=on?'block':'none'; if(on) c.style.opacity=(a>0?Math.min(1,(t-a)/.18):1)});
  els.forEach(function(o){var x=0,y=0,r=0,s=1,op=null,vis={};
    var val={};
    o.a.forEach(function(k){var p=k[0],v;
      if(t<k[3]){ if(!(p in val)) val[p]=k[1]; return }
      v=t>=k[4]?k[2]:k[1]+(k[2]-k[1])*ez[k[5]]((t-k[3])/(k[4]-k[3])); val[p]=v});
    for(var p in val){var v=val[p]; if(p==='x')x=v; else if(p==='y')y=v; else if(p==='r')r=v; else if(p==='s')s=v; else if(p==='o')op=v; else o.e.style.setProperty(p,v)}
    if(o.f){var w=6.2832*(t/o.f[2]+o.f[3]); x+=o.f[0]*Math.sin(w); y+=o.f[1]*Math.cos(w)}
    if(o.mov) o.e.style.transform='translate('+x.toFixed(2)+'px,'+y.toFixed(2)+'px) rotate('+r.toFixed(2)+'deg) scale('+s.toFixed(4)+')';
    if(op!==null) o.e.style.opacity=op});
  der.forEach(function(o){o.e.style.backgroundPosition=(o.v[0]*t).toFixed(1)+'px '+(o.v[1]*t).toFixed(1)+'px'});
  nums.forEach(function(o){var v=o.v,k=Math.max(0,Math.min(1,(t-v[2])/(v[3]-v[2]))); o.e.textContent=fmt(v[0]+(v[1]-v[0])*ez.out(k),v[4])});
  pags.forEach(function(g){var on=t>=g.t0&&t<g.t1; g.d.classList.toggle('on',on); if(!on) return;
    var k=Math.min(1,(t-g.t0)/.12); g.d.style.transform='scale('+(.88+.12*ez.out(k))+')';
    var n=g.pal.length, passo=(g.t1-g.t0-.1)/n, i=Math.min(n-1,Math.floor((t-g.t0)/passo)); g.pal.forEach(function(s,j){s.classList.toggle('at',j===i)})});
};
vaiPara(+(q.get('t')||0));
''' % (json.dumps(LEG, ensure_ascii=False), T['fim'])
HTML = '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>v3</title><style>' + CSS + '</style><body>' + S12 + S3 + S4 + S5 + S6 + S8 + S9 + S10 + '<div class="leg"></div><script>' + JS + '</script></body></html>'
(aqui / 'v3.html').write_text(HTML, encoding='utf-8')
json.dump(T, open(aqui / 'v3-tempos.json', 'w'))
print('ok', len(HTML))
