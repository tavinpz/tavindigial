#!/usr/bin/env python3
# Alinha a locução com o roteiro pelo silêncio entre frases. Uso: python3 alinhar.py voz/x.wav saida.json
import sys, json, subprocess, re
import numpy as np
FRASES = [  # (cena, texto falado, texto na tela)
 ('s1', 'Para.', 'Para.'), ('s1', 'Não joga mais cloro nessa piscina verde.', 'Não joga mais cloro nessa piscina verde.'),
 ('s2', 'Você já jogou ontem, anteontem... e ela continua verde.', 'Você já jogou ontem, anteontem… e ela continua verde.'),
 ('s3', 'O cloro tá aí.', 'O cloro tá aí.'), ('s3', 'Só não tá trabalhando.', 'Só não tá trabalhando.'),
 ('s4', 'Com o pê-agá alto, de cada quatro medidas, só uma funciona.', 'Com o pH alto, de cada quatro medidas, só uma funciona.'), ('s4', 'As outras três vão pro ralo.', 'As outras três vão pro ralo.'),
 ('s5', 'Tá no rótulo: antes do cloro, acerta a alcalinidade e o pê-agá.', 'Tá no rótulo: antes do cloro, acerta a alcalinidade e o pH.'),
 ('s6', 'Só que quanto de cada um, pra sua piscina?', 'Só que quanto de cada um, pra sua piscina?'),
 ('s7', 'No app, você toca na cor da água, coloca o tamanho, e recebe a dose em gramas.', 'No app, você toca na cor da água, coloca o tamanho, e recebe a dose em gramas.'),
 ('s8', 'Na ordem certa, a água volta.', 'Na ordem certa, a água volta.'),
 ('s9', 'Custa dezessete e noventa, uma vez só.', 'Custa dezessete e noventa, uma vez só.'), ('s9', 'Menos que um frasco de algicida.', 'Menos que um frasco de algicida.'),
 ('s10', 'Faz o teste grátis da sua piscina.', ''), ('s10', 'Toca em Saiba mais.', ''),
]
TOPO = dict(s1=1300, s2=1300, s3=1300, s4=1330, s5=1300, s6=1300, s7=196, s8=1300, s9=1330)
wav, sai = sys.argv[1], sys.argv[2]
raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
B = 160; k = len(a) // B
db = 20 * np.log10(np.sqrt((a[:k * B].reshape(k, B) ** 2).mean(1)) + 1e-6)
fala = db > max(-45.0, float(db.max()) - 38)
ini = int(np.argmax(fala)); fim = k - int(np.argmax(fala[::-1]))
sil = []; silf = []; i = ini
while i < fim:
    if not fala[i]:
        j = i
        while j < fim and not fala[j]: j += 1
        if j - i >= 6: sil.append((i * .01, j * .01))
        if j - i >= 3: silf.append((i * .01, j * .01))
        i = j
    else: i += 1
n = len(FRASES)
# escolhe as n-1 pausas que deixam cada frase com a duração esperada pelo tamanho do texto (programação dinâmica)
chars = [len(f[1]) for f in FRASES]; t_ini, t_fim = ini * .01, fim * .01
taxa = (t_fim - t_ini) * .9 / sum(chars)
m = len(sil); INF = 1e18
custo = [[INF] * (m + 1) for _ in range(n + 1)]; ant = [[-1] * (m + 1) for _ in range(n + 1)]
def c_frase(i, a0, a1): e = chars[i] * taxa; d = a1 - a0; return ((d - e) / e) ** 2
for j in range(m):  # frase 0 termina na pausa j
    custo[1][j] = c_frase(0, t_ini, sil[j][0]) - .25 * (sil[j][1] - sil[j][0])
for i in range(2, n):
    for j in range(i - 1, m):
        for p in range(i - 2, j):
            if custo[i - 1][p] >= INF: continue
            v = custo[i - 1][p] + c_frase(i - 1, sil[p][1], sil[j][0]) - .25 * (sil[j][1] - sil[j][0])
            if v < custo[i][j]: custo[i][j] = v; ant[i][j] = p
melhor = min(range(n - 2, m), key=lambda j: custo[n - 1][j] + c_frase(n - 1, sil[j][1], t_fim))
esc = [melhor]; i = n - 1
while i > 1: esc.append(ant[i][esc[-1]]); i -= 1
maiores = [sil[j] for j in sorted(esc)]
assert len(maiores) == n - 1, ('pausas', len(sil))
lim = [ini * .01] + [x for s in maiores for x in s] + [fim * .01]
frases = [(lim[2 * i], lim[2 * i + 1]) for i in range(n)]
def dividir(t0, t1, pesos, cands):
    """corta [t0,t1] em len(pesos) partes nas pausas que melhor batem com o tamanho de cada parte"""
    q = len(pesos); cands = [c for c in cands if c[0] > t0 + .04 and c[1] < t1 - .04]; tx = (t1 - t0) * .93 / sum(pesos)
    if q == 1: return [(t0, t1)]
    if len(cands) < q - 1:
        ac = t0; out = []
        for p in pesos: d = (t1 - t0) * p / sum(pesos); out.append((ac, ac + d)); ac += d
        return out
    mm = len(cands); INF = 1e18; cu = [[INF] * mm for _ in range(q)]; an = [[-1] * mm for _ in range(q)]
    cf = lambda i, a0, a1: ((a1 - a0 - pesos[i] * tx) / (pesos[i] * tx)) ** 2
    for j in range(mm): cu[1][j] = cf(0, t0, cands[j][0]) - .2 * (cands[j][1] - cands[j][0])
    for i in range(2, q):
        for j in range(i - 1, mm):
            for p in range(i - 2, j):
                if cu[i - 1][p] < INF:
                    v = cu[i - 1][p] + cf(i - 1, cands[p][1], cands[j][0]) - .2 * (cands[j][1] - cands[j][0])
                    if v < cu[i][j]: cu[i][j] = v; an[i][j] = p
    bj = min(range(q - 2, mm), key=lambda j: cu[q - 1][j] + cf(q - 1, cands[j][1], t1)); es = [bj]; i = q - 1
    while i > 1: es.append(an[i][es[-1]]); i -= 1
    es = sorted(es); lim = [t0] + [x for j in es for x in cands[j]] + [t1]
    return [(lim[2 * i], lim[2 * i + 1]) for i in range(q)]
def paginas(txt, t0, t1, pausas):
    clausulas = [c.strip() for c in re.split(r'(?<=[,:…])\s+', txt) if c.strip()]
    ints = dividir(t0, t1, [len(c) for c in clausulas], pausas)
    out = []
    for c, (a0, a1) in zip(clausulas, ints):
        pal = c.split(); grupos = []; g = []
        for w in pal:
            if g and (len(g) >= 4 or len(' '.join(g + [w])) > 22): grupos.append(g); g = []
            g.append(w)
        if g: grupos.append(g)
        if len(grupos) > 1 and len(grupos[-1]) == 1 and len(grupos[-2]) > 2: grupos[-1].insert(0, grupos[-2].pop())
        tot = sum(len(' '.join(g)) for g in grupos); ac = a0
        for g in grupos:
            d = (a1 - a0) * len(' '.join(g)) / tot; t = ' '.join(g)
            if len(g) >= 3 or len(t) > 13:
                m = min(range(1, len(g)), key=lambda q: abs(len(' '.join(g[:q])) - len(' '.join(g[q:])))) if len(g) > 1 else 0
                t = ' '.join(g[:m]) + '|' + ' '.join(g[m:]) if m else t
            out.append([ac, ac + d, t]); ac += d
    return out, ints
LEG = []; T = {}; clau = {}
for (cena, falado, tela), (t0, t1) in zip(FRASES, frases):
    T.setdefault(cena, max(0.0, t0 - .15))
    pg, ints = paginas(tela or falado, t0, t1, silf)
    clau.setdefault(cena, []).extend(ints)
    if tela:
        for p in pg: LEG.append([round(p[0] - .04, 2), round(p[1], 2), p[2], TOPO[cena]])
for i in range(len(LEG) - 1):
    if LEG[i + 1][0] - LEG[i][1] < .35: LEG[i][1] = LEG[i + 1][0]
    else: LEG[i][1] = round(LEG[i][1] + .18, 2)
LEG[-1][1] = round(LEG[-1][1] + .2, 2)
T['s1'] = 0.0; T['fim'] = round(frases[-1][1] + 1.9, 2)
T = {k_: round(v, 2) for k_, v in T.items()}
json.dump({'T': T, 'LEG': LEG, 'clausulas': {c: [[round(x, 2), round(y, 2)] for x, y in v] for c, v in clau.items()}, 'frases': [[round(x, 2), round(y, 2)] for x, y in frases]}, open(sai, 'w'), ensure_ascii=False)
print(wav, 'dur', round(len(a) / 16000, 2), 'fala', round(ini * .01, 2), round(fim * .01, 2), 'pausas', len(sil))
for (c, f, _), (t0, t1) in zip(FRASES, frases): print('  %-4s %5.2f %5.2f  %4.1f c/s  %s' % (c, t0, t1, len(f) / (t1 - t0), f[:44]))
print('  T', T)
