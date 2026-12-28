#!/usr/bin/env python3
# Corta uma locução em frases pelo silêncio: python3 cortar.py arquivo.wav "frase 1" "frase 2" ...
import sys, json, subprocess
import numpy as np
def frases_de(wav, textos):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
    B = 160; k = len(a) // B
    db = 20 * np.log10(np.sqrt((a[:k * B].reshape(k, B) ** 2).mean(1)) + 1e-6)
    fala = db > max(-45.0, float(db.max()) - 38)
    ini = int(np.argmax(fala)); fim = k - int(np.argmax(fala[::-1]))
    cands = []; i = ini
    while i < fim:
        if not fala[i]:
            j = i
            while j < fim and not fala[j]: j += 1
            if j - i >= 5: cands.append((i * .01, j * .01))
            i = j
        else: i += 1
    t0, t1 = ini * .01, fim * .01; pesos = [len(t) for t in textos]; q = len(pesos); tx = (t1 - t0) * .85 / sum(pesos)
    mm = len(cands); INF = 1e18; cu = [[INF] * mm for _ in range(q)]; an = [[-1] * mm for _ in range(q)]
    cf = lambda i, a0, a1: ((a1 - a0 - pesos[i] * tx) / (pesos[i] * tx)) ** 2
    for j in range(mm): cu[1][j] = cf(0, t0, cands[j][0]) - .6 * (cands[j][1] - cands[j][0])
    for i in range(2, q):
        for j in range(i - 1, mm):
            for p in range(i - 2, j):
                if cu[i - 1][p] < INF:
                    v = cu[i - 1][p] + cf(i - 1, cands[p][1], cands[j][0]) - .6 * (cands[j][1] - cands[j][0])
                    if v < cu[i][j]: cu[i][j] = v; an[i][j] = p
    bj = min(range(q - 2, mm), key=lambda j: cu[q - 1][j] + cf(q - 1, cands[j][1], t1)); es = [bj]; i = q - 1
    while i > 1: es.append(an[i][es[-1]]); i -= 1
    es = sorted(es); lim = [t0] + [x for j in es for x in cands[j]] + [t1]
    return [(round(lim[2 * i], 2), round(lim[2 * i + 1], 2)) for i in range(q)], round(len(a) / 16000, 2), cands
if __name__ == '__main__':
    fr, dur, cands = frases_de(sys.argv[1], sys.argv[2:])
    print('dur', dur, 'pausas', [(round(a, 2), round(b, 2)) for a, b in cands])
    for t, (a, b) in zip(sys.argv[2:], fr): print('  %5.2f %5.2f  %.2fs  %4.1f c/s  %s' % (a, b, b - a, len(t) / (b - a), t))
