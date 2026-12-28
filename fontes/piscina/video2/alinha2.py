#!/usr/bin/env python3
# Alinha uma locução com o roteiro: frases pelo silêncio (programação dinâmica), orações por proporção e silêncio próximo.
# Encurta pausas longas e grava um WAV por corpo + JSON com os tempos (no tempo do corpo).
import sys, json, subprocess, wave, os
import numpy as np
aqui = os.path.dirname(os.path.abspath(__file__)); os.chdir(aqui)
from cortar import frases_de
SR = 48000
def le(arq): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', arq, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, dtype=np.float32).astype(np.float64)
def alinha(wav, corpos, pausa_max=0.40, pausa=0.32, ini=0.12, cauda=1.6):
    """corpos = {nome: [frase, ...]} com '/' separando orações. Devolve {nome: {'frases': [[t0,t1,[[texto,t0,t1],...]],...], 'dur': s}} e grava voz/corpo-<nome>.wav."""
    todas = [f for fs in corpos.values() for f in fs]
    fr, dur, cands = frases_de(wav, [f.replace('/', ' ') for f in todas]); x = le(wav); sai = {}; k = 0
    for nome, fs in corpos.items():
        pedacos = []; t = ini; res = []; ant = None
        for f in fs:
            a, b = fr[k]; k += 1
            if ant is not None:
                gap = a - ant; g = min(gap, pausa) if gap > pausa_max else gap; t += g
                pedacos.append(('sil', g))
            # orações
            ors = f.split('/'); tot = sum(len(o) for o in ors); cortes = [a]; ac = 0
            for o in ors[:-1]:
                ac += len(o); alvo = a + (b - a) * ac / tot
                perto = [((c0 + c1) / 2) for c0, c1 in cands if a + .15 < (c0 + c1) / 2 < b - .15 and abs((c0 + c1) / 2 - alvo) < .32]
                cortes.append(min(perto, key=lambda c: abs(c - alvo)) if perto else alvo)
            cortes.append(b); cortes = sorted(cortes)
            res.append([round(t, 3), round(t + b - a, 3), [[o.strip(), round(t + cortes[i] - a, 3), round(t + cortes[i + 1] - a, 3)] for i, o in enumerate(ors)]])
            pedacos.append(('voz', a, b)); t += b - a; ant = b
        y = [np.zeros(int(ini * SR))]
        for p in pedacos:
            if p[0] == 'sil': y.append(np.zeros(int(round(p[1] * SR))))
            else:
                i0 = max(0, int((p[1] - .02) * SR)); pre = int(p[1] * SR) - i0
                s = x[i0:int((p[2] + .03) * SR)].copy(); n = int(.012 * SR); r = np.linspace(0, 1, n); s[:n] *= r; s[-n:] *= r[::-1]
                y.append(s[pre:pre + int(round((p[2] - p[1]) * SR))])
        y.append(np.zeros(int(cauda * SR))); y = np.concatenate(y)
        with wave.open('voz/corpo-%s.wav' % nome, 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
        sai[nome] = {'frases': res, 'dur': round(len(y) / SR, 3)}
    return sai
B = ["Eu achava que era falta de cloro.", "Aí fui ler o pote.", "Tá escrito:/antes do cloro,/acerta a alcalinidade e o pê-agá.", "Com o pê-agá alto,/o cloro fica lá,/parado.",
     "Era dinheiro indo pro ralo.", "O difícil é saber quanto de cada produto/vai na sua piscina.", "Esse app faz a conta.",
     "Você toca na cor da água,/coloca o tamanho,/e ele mostra a dose,/na ordem certa.", "Custa dezessete e noventa,/uma vez só.", "Testa na sua piscina,/é grátis.", "Toca em Saiba mais."]
C = ["Piscina verde tem três caminhos.", "Um:/jogar mais cloro e torcer.", "Já viu que não adianta.", "Dois:/chamar o piscineiro.", "De cem a duzentos reais a visita.",
     "Três:/seguir a ordem que tá no rótulo.", "Alcalinidade,/pê-agá,/e só depois o cloro.", "O app te dá a dose de cada um,/pro tamanho da sua piscina.", "Dezessete e noventa,/uma vez só.",
     "Faz o teste grátis.", "Toca em Saiba mais."]
if __name__ == '__main__':
    r = alinha('voz/corpos-bc.wav', {'B': B, 'C': C}); json.dump(r, open('voz/corpos-bc.json', 'w'), ensure_ascii=False)
    for n, d in r.items():
        print(n, 'dur', d['dur'])
        for a, b, ors in d['frases']: print('  %5.2f %5.2f  %s' % (a, b, ' | '.join('%s [%.2f-%.2f]' % (o, x, y) for o, x, y in ors)))
