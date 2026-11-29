"""Recorta as poses de uma folha do Gemini (fundo preto) em PNGs separados.
Uso: python3 recorta.py folha.jpg saida_prefixo [n_esperado] [--paineis N]
- Modo normal: acha os blocos de desenho por colunas (projeção vertical com folga) e corta cada um com margem.
- --paineis N: divide em N colunas iguais (folhas com linhas separando os quadros), removendo a borda branca do separador.
Saída: PNG com fundo preto puro, 2x maior (Lanczos + nitidez leve) para caber em 1080p sem borrar.
"""
import sys
import numpy as np
from PIL import Image, ImageFilter

arq, pref = sys.argv[1], sys.argv[2]
paineis = int(sys.argv[sys.argv.index('--paineis') + 1]) if '--paineis' in sys.argv else 0
im = Image.open(arq).convert('RGB')
a = np.asarray(im).astype(np.int16)
lum = a.max(axis=2)
W, H = im.size


def salva(box, nome):
    x0, y0, x1, y1 = box
    c = im.crop(box)
    c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=3))
    # preto do fundo vira preto puro (some o "quase preto" do JPEG)
    arr = np.asarray(c).astype(np.int16)
    m = arr.max(axis=2) < 22
    arr[m] = 0
    Image.fromarray(arr.astype(np.uint8)).save(nome)
    print(nome, box)


if paineis:
    w = W / paineis
    for i in range(paineis):
        x0, x1 = int(i * w), int((i + 1) * w)
        sub = lum[:, x0:x1].copy()
        # tira as linhas brancas verticais (separadores) nas bordas do painel
        col = (sub > 200).mean(axis=0)
        l, r = 0, sub.shape[1]
        while l < 30 and col[l] > 0.6: l += 1
        while r > sub.shape[1] - 30 and col[r - 1] > 0.6: r -= 1
        # procura de novo um separador perto das bordas
        for k in range(0, 30):
            if col[k] > 0.6: l = k + 1
            if col[-1 - k] > 0.6: r = sub.shape[1] - k - 1
        salva((x0 + l + 2, 0, x0 + r - 2, H), f'{pref}{i + 1}.png')
    sys.exit()

from scipy import ndimage
# componentes ligados (2D): desenho = pixel claro; fecha buracos pequenos para cada boneco virar um bloco só
m = ndimage.binary_closing(lum > 40, structure=np.ones((9, 9)))
lab, n = ndimage.label(m)
caixas = []
for i, sl in enumerate(ndimage.find_objects(lab)):
    ys, xs = sl
    area = (lab[sl] == i + 1).sum()
    if area < 0.004 * W * H: continue
    caixas.append([xs.start, ys.start, xs.stop, ys.stop])
# ordem de leitura: linha (por centro y em faixas de 1/3 da altura) e depois x
caixas.sort(key=lambda b: (int(((b[1] + b[3]) / 2) // (H / 2.2)), b[0]))
dil = {}
for i, sl in enumerate(ndimage.find_objects(lab)):
    dil[(sl[1].start, sl[0].start, sl[1].stop, sl[0].stop)] = i + 1
apaga = lab.copy()
for i, (x0, y0, x1, y1) in enumerate(caixas):
    # só o boneco desta caixa: o resto (pedaços do vizinho) vira preto
    lid = dil[(x0, y0, x1, y1)]
    keep = ndimage.binary_dilation(lab == lid, iterations=6)
    a2 = np.asarray(Image.open(arq).convert('RGB')).copy(); a2[~keep] = 0
    im = Image.fromarray(a2)
    salva((max(0, x0 - 10), max(0, y0 - 10), min(W, x1 + 10), min(H, y1 + 10)), f'{pref}{i + 1}.png')
