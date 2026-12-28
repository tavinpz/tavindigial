#!/usr/bin/env python3
# Ganchos novos do Beto: linha do tempo de cada abertura (imagem, falas, legenda, sons).
# Clipe B1 (24 q/s, 6 s): rosto 0 a 3,4 s (boca mexe em 0,40-1,75 e 2,20-3,35), giro 3,4 a 4,0 s, piscina verde 4,0 a 6,0 s.
FR = 30.0
def q(t): return round(t * FR) / FR
V2 = 'voz/dub-beto2.wav'; V3 = 'voz/dub-beto3.wav'
F = {  # frase: (arquivo, início, fim) medidos pelo silêncio
 'churrasco': (V2, 0.01, 1.40), 'assim1': (V2, 1.58, 2.66), 'nota': (V2, 3.17, 4.52), 'continua': (V2, 4.67, 5.70),
 'choveu': (V2, 6.24, 7.68), 'olhacomo': (V2, 7.81, 9.07), 'denovo': (V2, 9.50, 10.98), 'enada': (V2, 11.22, 11.86), 'olhaisso': (V2, 12.09, 12.52),
 'vizinho': (V3, 0.01, 1.03), 'azulzinha': (V3, 1.24, 1.93), 'minha': (V3, 2.30, 3.19), 'criancada': (V3, 3.69, 4.82), 'dessejeito': (V3, 5.07, 6.51),
 'virada': (V3, 7.18, 8.29), 'assim2': (V3, 8.55, 9.52), 'olhacor': (V3, 9.77, 10.57)}
def dur(f): return F[f][2] - F[f][1]
ZA, ZB = 1.16, 1.21      # zoom do rosto, preso no topo, para a tarja caber acima do cabelo
LT = 1330                # altura da legenda (uma linha só desce mais 36)
S3 = 6.41                # onde começa "O cloro tá aí" na narração aprovada (voz Finn)
PARA = [['Para.', -0.04, 0.57], ['Não joga|mais cloro', 0.57, 1.52], ['nessa piscina|verde.', 1.52, 2.74]]

def fecha(g, C, tarja_fim):
    for l in g['leg']:
        if '|' not in l[2]: l[3] += 36
    g['C'] = C; g['H'] = q(C + 0.3667); g['merg'] = [q(C - 0.10), g['H']]; g['tarja_fim'] = tarja_fim
    g['sfx'].append(('sopro', C - 0.04))
    return g

def rosto_piscina(tarja, s1, d1, l1, s2, l2, s2ini=1.70, s15=None):
    """Rosto fala a 1ª frase, gira, a 2ª frase cai sobre a piscina; no 'Para.' a imagem congela."""
    if s15:  # duas frases no rosto e a 3ª sobre a piscina
        a1 = q(3.1167); giro = (3.45, 4.0); b1 = q(a1 + 0.55)
        falas = [(s1, 0.0667, d1), (s15[0], 1.8667, s15[1]), (s2, s2ini, None)]
        leg = [[0.0, 0.0667 + d1 + 0.14, l1, LT], [1.84, 1.8667 + s15[1] + 0.1, s15[2], LT], [s2ini - 0.02, s2ini + dur(s2) + 0.1, l2, LT]]
    else:
        a1 = q(1.5833); giro = (3.375, 4.0); b1 = q(a1 + 0.625)
        falas = [(s1, 0.0667, d1), (s2, s2ini, None)]
        leg = [[0.0, 0.0667 + d1 + 0.14, l1, LT], [s2ini - 0.02, s2ini + dur(s2) + 0.1, l2, LT]]
    P = q(max(b1 + 0.55, s2ini + dur(s2) + 0.22)); Lc = P - b1; C = q(P + 2.80)
    g = dict(tarja=tarja, falas=falas, P=P, sfx=[('sopro', a1 + 0.30), ('baque', P - 0.05)])
    g['seg'] = [dict(t0=0, t1=a1, a=0.3333, b=0.3333 + a1, z=[ZA, ZB, 'lin'], o=[50, 0]),
                dict(t0=a1, t1=b1, a=giro[0], b=giro[1], z=[ZB, 1.0, 'out'], o=[50, 0]),
                dict(t0=b1, t1=P, a=4.0, b=4.0 + Lc, z=[1.0, 1.03, 'lin'], o=[50, 55]),
                dict(t0=P, t1=q(C + 0.3667), fr=4.0 + Lc, z=[1.10, 1.19, 'lin'], o=[50, 55], soco=1, frio=1)]
    g['leg'] = leg + [[P + a, P + b, tx, LT] for tx, a, b in PARA]
    g['narr'] = [(0.0, 2.72, P), (S3, None, C)]
    return fecha(g, C, P)

def rosto_rosto(tarja, s1, d1, l1, s2, d2, l2):
    """As duas frases no rosto, com a câmera chegando perto; gira, mostra a piscina e mergulha."""
    a1 = q(3.1167); b1 = q(a1 + 0.55); C = q(b1 + 0.50); H = q(C + 0.3667)
    g = dict(tarja=tarja, falas=[(s1, 0.0667, d1), (s2, 1.8667, d2)], P=None, sfx=[('sopro', a1 + 0.26)])
    g['seg'] = [dict(t0=0, t1=a1, a=0.3333, b=3.45, z=[ZA, 1.22, 'lin'], o=[50, 0]),
                dict(t0=a1, t1=b1, a=3.45, b=4.0, z=[1.22, 1.0, 'out'], o=[50, 0]),
                dict(t0=b1, t1=H, a=4.0, b=4.0 + (H - b1), z=[1.0, 1.05, 'lin'], o=[50, 55])]
    g['leg'] = [[0.0, 0.0667 + d1 + 0.14, l1, LT], [1.84, 1.8667 + d2 + 0.12, l2, LT + 16]]
    g['narr'] = [(S3, None, C)]
    return fecha(g, C, q(C - 0.10))

def piscina_rosto(tarja, s0, l0, s1, d1, l1, s2, d2, l2):
    """Abre na água verde com a voz dele, vira para o rosto, fala e volta para a água antes do mergulho."""
    a1 = 1.0; b1 = q(1.5833); c1 = q(b1 + 2.80); C = q(c1 + 0.40); H = q(C + 0.3667)
    w1 = b1 + 0.10; w2 = b1 + 1.90
    g = dict(tarja=tarja, falas=[(s0, 0.10, None), (s1, w1, d1), (s2, w2, d2)], P=None, sfx=[('sopro', 1.28)])
    g['seg'] = [dict(t0=0, t1=a1, a=5.0, b=4.0, z=[1.07, 1.0, 'lin'], o=[50, 55]),
                dict(t0=a1, t1=b1, a=4.0, b=3.4167, z=[1.0, ZA, 'in'], o=[50, 0]),
                dict(t0=b1, t1=c1, a=0.30, b=3.10, z=[ZA, ZB, 'lin'], o=[50, 0]),
                dict(t0=c1, t1=H, a=4.25, b=4.25 + (H - c1), z=[1.10, 1.16, 'lin'], o=[50, 55], soco=1)]
    g['leg'] = [[0.0, 0.10 + dur(s0) + 0.1, l0, LT], [w1 - 0.03, w1 + d1 + 0.12, l1, LT], [w2 - 0.03, w2 + d2 + 0.14, l2, LT]]
    g['narr'] = [(S3, None, C)]
    return fecha(g, C, q(C - 0.10))

G = {
 'churrasco': rosto_piscina('Visita no sábado e piscina verde?', 'churrasco', 1.35, 'Sábado tem|churrasco.', 'assim1', 'E a piscina|tá assim, ó.'),
 'dinheiro': rosto_rosto('Cloro caro e a água não muda?', 'nota', 1.35, 'Gastei uma nota|em cloro.', 'continua', 1.13, 'E a água|continua verde.'),
 'chuva': rosto_piscina('Choveu e a piscina ficou verde?', 'choveu', 1.35, 'Choveu dois dias|seguidos.', 'olhacomo', 'Olha como ficou|a piscina.'),
 'de-novo': piscina_rosto('Jogou cloro e nada mudou?', 'olhacor', 'Olha a cor|dessa água.', 'denovo', 1.35, 'Joguei cloro|de novo.', 'enada', 0.72, 'E nada.'),
 'vizinho': rosto_piscina('A do vizinho azul. A sua, verde?', 'vizinho', 1.20, 'A piscina|do vizinho?', 'minha', 'E a minha|tá assim, ó.', s2ini=2.80, s15=('azulzinha', 0.80, 'Azulzinha.')),
 'ferias': rosto_piscina('Férias com a piscina verde?', 'criancada', 1.30, 'Criançada|de férias.', 'dessejeito', 'E a piscina|desse jeito.'),
 'virada': rosto_piscina('Virada do ano com piscina verde?', 'virada', 1.28, 'A virada é|aqui em casa.', 'assim2', 'E a piscina|tá assim, ó.'),
}
if __name__ == '__main__':
    for k, g in G.items():
        print('%-10s corte %.2f  gancho %.2f  total %.1f s  P=%s' % (k, g['C'], g['H'], g['C'] + 38.1 - S3, g['P']))
        for f, t, d in g['falas']: print('     %-10s em %.2f  %.2f -> %.2f s (x%.2f)' % (f, t, dur(f), d or dur(f), dur(f) / (d or dur(f))))
