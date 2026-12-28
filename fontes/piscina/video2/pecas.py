#!/usr/bin/env python3
# Peças dos anúncios "3 corpos x 3 ganchos": ganchos com o Beto (boca só na fala original) e corpos B e C remontados
# com as cenas 2D aprovadas (quadros sem legenda em g/va, g/vb, g/app, no tempo da locução da Cleo).
import json, os
aqui = os.path.dirname(os.path.abspath(__file__))
FR = 30.0
def q(t): return round(t * FR) / FR
V1 = 'voz/dub-beto.wav'; V2 = 'voz/dub-beto2.wav'; V3 = 'voz/dub-beto3.wav'
F = {'tresdias': (V1, 0.00, 1.33), 'olhacor0': (V1, 1.53, 2.58),
     'churrasco': (V2, 0.01, 1.40), 'nota': (V2, 3.17, 4.52), 'choveu': (V2, 6.24, 7.68),
     'vizinho': (V3, 0.01, 1.03), 'azulzinha': (V3, 1.24, 1.93), 'criancada': (V3, 3.69, 4.82), 'virada': (V3, 7.18, 8.29)}
def dur(f): return F[f][2] - F[f][1]
LG = 1142   # legenda de uma linha, logo abaixo do queixo e dentro da área segura
def uma(t0, t1, texto):  # divide a frase em páginas de uma linha, pelo tamanho do texto
    ps = texto.split(';'); tot = sum(len(p) for p in ps); r = []; a = t0
    for p in ps:
        b = a + (t1 - t0) * len(p) / tot; r.append([round(a, 3), round(b, 3), p, LG, 'uma']); a = b
    r[-1][1] = round(t1 + .12, 3); return r
ORIG = [('tresdias', 1.35, 'Três dias;jogando cloro.'), ('olhacor0', 1.15, 'Olha a cor;disso aqui.')]

def rosto_primeiro(tarja, extra=None, tinta=1):
    """Beto fala a frase original (boca casa), gira para a piscina e a frase nova entra em cima da água."""
    a1 = q(3.1167); b1 = q(a1 + 0.55); falas = [('tresdias', 0.0667, 1.35), ('olhacor0', 1.8667, 1.15)]
    leg = uma(0.0, 1.4167, ORIG[0][2]) + uma(1.84, 3.0167, ORIG[1][2]); fim = b1 + 0.50
    for f, texto in (extra or []):
        t0 = max(b1 - 0.22, fim - 0.50 + 0.0) if f == extra[0][0] else fim + 0.10
        falas.append((f, t0, None)); leg += uma(t0 - .02, t0 + dur(f), texto); fim = t0 + dur(f) + 0.30
    C = q(fim); H = q(C + 0.3667)
    seg = [dict(t0=0, t1=a1, src='b1', a=0.3333, b=3.45, z=[1.0, 1.03, 'lin'], o=[50, 0]),
           dict(t0=a1, t1=b1, src='b1', a=3.45, b=4.0, z=[1.03, 1.0, 'out'], o=[50, 0]),
           dict(t0=b1, t1=H, src='b1', a=4.0, b=min(6.0, 4.0 + H - b1), z=[1.0, 1.05, 'lin'], o=[50, 55])]
    return dict(H=H, C=C, seg=seg, leg=leg, falas=falas, tarja=tarja, tarja_fim=q(C - 0.10), merg=[q(C - 0.10), H], tinta=tinta, ia=[[0, C - 0.10]], sfx=[('sopro', a1 + 0.26), ('sopro', C - 0.04)])

def piscina_primeiro(tarja, linhas, tinta=1):
    """Abre na água verde com a frase nova na voz dele, vira a câmera para o rosto e ele fala a frase original."""
    falas = []; leg = []; t = 0.10
    for f, texto in linhas:
        falas.append((f, t, None)); leg += uma(t - .04 if t > .2 else 0.0, t + dur(f), texto); t += dur(f) + 0.14
    a1 = q(max(1.0, t + 0.02)); b1 = q(a1 + 0.5833); w1 = b1 + 0.10; w2 = b1 + 1.90; C = q(w2 + 1.15 + 0.14); H = q(C + 0.3667)
    falas += [('tresdias', w1, 1.35), ('olhacor0', w2, 1.15)]
    leg += uma(w1 - .03, w1 + 1.35, ORIG[0][2]) + uma(w2 - .03, w2 + 1.15, ORIG[1][2])
    seg = [dict(t0=0, t1=a1, src='b1', a=4.0 + min(2.0, a1), b=4.0, z=[1.06, 1.0, 'lin'], o=[50, 55]),
           dict(t0=a1, t1=b1, src='b1', a=4.0, b=3.4167, z=[1.0, 1.0, 'lin'], o=[50, 0]),
           dict(t0=b1, t1=H, src='b1', a=0.30, b=0.30 + (H - b1), z=[1.0, 1.035, 'lin'], o=[50, 0])]
    return dict(H=H, C=C, seg=seg, leg=leg, falas=falas, tarja=tarja, tarja_fim=q(C - 0.10), merg=[q(C - 0.10), H], tinta=tinta, ia=[[0, C - 0.10]], sfx=[('sopro', a1 + 0.28), ('sopro', C - 0.04)])

def para_2d():
    """Abertura em animação já aprovada: 'Para. Não joga mais cloro nessa piscina verde.' (narração Finn)."""
    C = q(2.85); H = q(C + 0.3667)
    leg = [[0.0, 0.57, 'Para.', 1300, ''], [0.57, 1.52, 'Não joga|mais cloro', 1300, ''], [1.52, 2.74, 'nessa piscina|verde.', 1300, '']]
    return dict(H=H, C=C, seg=[dict(t0=0, t1=H, src='va', a=0.40, b=0.40 + 2.65 * H / 2.85)], leg=leg, falas=[], narr=[(0.0, 2.72, 0.0)], tarja=None, tarja_fim=0, merg=None, tinta=0, ia=[], sfx=[])

G = {
 'A1': rosto_primeiro('3 dias de cloro e piscina verde?'),
 'A2': piscina_primeiro('Cloro caro e a água não muda?', [('nota', 'Gastei uma nota;em cloro.')]),
 'B1': piscina_primeiro('Choveu e a piscina ficou verde?', [('choveu', 'Choveu dois dias;seguidos.')], tinta=0),
 'B2': rosto_primeiro('Visita no sábado e piscina verde?', [('churrasco', 'Sábado tem;churrasco.')], tinta=0),
 'B3': piscina_primeiro('Virada do ano com piscina verde?', [('virada', 'A virada é;aqui em casa.')], tinta=0),
 'C1': piscina_primeiro('A do vizinho azul. A sua, verde?', [('vizinho', 'A piscina;do vizinho?'), ('azulzinha', 'Azulzinha.')], tinta=0),
 'C2': rosto_primeiro('Férias com a piscina verde?', [('criancada', 'Criançada;de férias.')], tinta=0),
 'C3': para_2d(),
}

# ---------- corpos B e C ----------
AL = json.load(open(os.path.join(aqui, 'voz/corpos-bc.json')))
def paginas(al, marc, tops):
    r = []
    for (a, b, ors), ms, top in zip(al, marc, tops):
        if not ms: continue
        for (txt, t0, t1), m in zip(ors, ms):
            ps = m.split(';'); tot = sum(len(p) for p in ps); x = t0
            for p in ps:
                y = x + (t1 - t0) * len(p) / tot; r.append([round(x - .03, 3), round(y, 3), p, top, '']); x = y
            r[-1][1] = round(t1 + .1, 3)
    return r
def trechos(al, mapa, fim):
    """mapa: [(frase, oração | None, fonte, a, b | None, extras)] -> cada imagem começa 80 ms antes da fala e vai até a próxima."""
    ini = []
    for fi, oi, src, a, b, ex in mapa:
        t0 = al[fi][0] if oi is None else al[fi][2][oi][1]; ini.append(max(0.0, t0 - .08))
    ini[0] = 0.0; seg = []
    for i, (fi, oi, src, a, b, ex) in enumerate(mapa):
        d = dict(t0=round(ini[i], 3), t1=round(ini[i + 1] if i + 1 < len(mapa) else fim, 3), src=src); d.update(ex or {})
        if a is not None: d['a'] = a; d['b'] = b
        seg.append(d)
    return seg
MB = [["Eu achava|que era;falta|de cloro."], ["Aí fui|ler o pote."], ["Tá escrito:", "antes|do cloro,", "acerta a|alcalinidade;e o pH."], ["Com o|pH alto,", "o cloro|fica lá,", "parado."],
      ["Era dinheiro;indo|pro ralo."], ["O difícil|é saber;quanto de|cada produto", "vai na sua|piscina."], ["Esse app|faz a conta."],
      ["Você toca|na cor da água,", "coloca o|tamanho,", "e ele mostra|a dose,", "na ordem|certa."], ["Custa|dezessete;e noventa,", "uma|vez só."], None, None]
TB = [1300, 1300, 1300, 1330, 1330, 1300, 196, 196, 1330, 0, 0]
VB = [(0, None, 'va', 4.30, 6.85, None), (1, None, 'va', 16.78, 17.45, None), (2, 0, 'va', 17.45, 17.78, None), (2, 1, 'va', 17.78, 18.85, None), (2, 2, 'va', 18.85, 21.25, None),
      (3, 0, 'va', 10.52, 11.70, None), (3, 1, 'va', 7.40, 10.20, None), (4, None, 'va', 14.60, 16.50, None), (5, None, 'va', 21.50, 23.70, None),
      (6, None, 'app', 0.0, 0.40, None), (7, 0, 'app', 0.40, 1.10, None), (7, 1, 'app', 1.10, 2.50, None), (7, 2, 'app', 2.50, 6.0, None),
      (8, None, 'vb', 1.75, 3.90, None), (9, None, 'vb', 6.24, 11.6, None)]
MC = [["Piscina verde;tem três|caminhos."], ["Um:", "jogar|mais cloro;e torcer."], ["Já viu que|não adianta."], ["Dois:", "chamar o|piscineiro."], ["De cem a|duzentos reais;a visita."],
      ["Três:", "seguir a ordem;que tá|no rótulo."], ["Alcalinidade,", "pH,", "e só depois|o cloro."], ["O app te dá|a dose;de cada um,", "pro tamanho|da sua piscina."],
      ["Dezessete|e noventa,", "uma|vez só."], None, None]
TC = [1300, 1330, 1330, 1300, 1300, 1300, 1300, 196, 1330, 0, 0]
c = AL['C']['frases']
VC = [(0, None, 'c1', None, None, None), (1, None, 'va', 11.70, 13.90, None), (2, None, 'va', 14.60, 16.50, None),
      (3, None, 'c3', None, None, dict(k1=round(c[4][0] - (c[3][0] - .08) - .05, 3))), (5, None, 'va', 16.78, 18.85, None), (6, None, 'va', 18.85, 21.25, None),
      (7, None, 'app', 0.0, 6.0, None), (8, None, 'vb', 1.75, 3.90, None), (9, None, 'vb', 6.24, 11.6, None)]
def corpo(nome, marc, tops, mapa, marcas=()):
    al = AL[nome]['frases']; H = q(AL[nome]['dur'])
    return dict(H=H, C=None, seg=trechos(al, mapa, H), leg=paginas(al, marc, tops), falas=[], tarja=None, tarja_fim=0, merg=None, tinta=0, ia=[], sfx=[],
                marcas=[[round(al[fi][0] - .08, 3), n, tx] for fi, n, tx in marcas])
G['corpoB'] = corpo('B', MB, TB, VB)
G['corpoC'] = corpo('C', MC, TC, VC, marcas=[(1, '1', 'Mais cloro'), (5, '3', 'Ordem do rótulo')])
ADS = {  # anúncio: (gancho, corpo)
 'A1': ('A1', 'A'), 'A2': ('A2', 'A'), 'B1': ('B1', 'B'), 'B2': ('B2', 'B'), 'B3': ('B3', 'B'), 'C1': ('C1', 'C'), 'C2': ('C2', 'C'), 'C3': ('C3', 'C')}
if __name__ == '__main__':
    for k, g in G.items():
        print('%-7s H %.2f  C %s  trechos %d  legendas %d' % (k, g['H'], g['C'], len(g['seg']), len(g['leg'])))
        for f, t, d in g['falas']: print('      %-10s em %.2f  %.2f -> %.2f' % (f, t, dur(f), d or dur(f)))
