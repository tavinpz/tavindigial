"""Compositor de capas do Strong Not Big (1280x720).
Arte (Gemini ou pose do canal) + texto Nunito 900 (branco, palavras *entre asteriscos* em vermelho) + seta vermelha curva.
Uso: from capa import capa; capa(arte, saida, linhas=[(x,y,'texto *verm*',tam)], setas=[(x1,y1,x2,y2,c)], crop=(cx,cy,zoom))
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

W, H = 1280, 720
VERM = (232, 40, 40)
F = '/home/claude/snb/fonts/Nunito-900.ttf'
SS = 2  # supersampling para a seta e o texto


def _fit(arte, crop):
    im = Image.open(arte).convert('RGB')
    cx, cy, z = crop  # centro relativo (0-1) e zoom (1 = preenche)
    s = max(W / im.width, H / im.height) * z
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0 = min(max(round(cx * im.width - W / 2), 0), im.width - W)
    y0 = min(max(round(cy * im.height - H / 2), 0), im.height - H)
    return im.crop((x0, y0, x0 + W, y0 + H))


def _txt(d, x, y, t, tam, anc):
    f = ImageFont.truetype(F, tam * SS)
    palavras = t.split(' ')
    larg = [d.textlength(p.replace('*', '') + ' ', font=f) for p in palavras]
    tot = sum(larg) - d.textlength(' ', font=f)
    xx = x * SS - (tot / 2 if anc == 'm' else tot if anc == 'r' else 0)
    for p, l in zip(palavras, larg):
        cor = VERM if p.startswith('*') else (255, 255, 255)
        d.text((xx, y * SS), p.replace('*', ''), font=f, fill=cor, anchor='ls',
               stroke_width=int(tam * SS * 0.07), stroke_fill=(0, 0, 0))
        xx += l


def _seta(d, x1, y1, x2, y2, c=0.3, larg=15):
    x1, y1, x2, y2 = [v * SS for v in (x1, y1, x2, y2)]
    mx = (x1 + x2) / 2 - (y2 - y1) * c
    my = (y1 + y2) / 2 + (x2 - x1) * c
    pts = [((1 - t) ** 2 * x1 + 2 * (1 - t) * t * mx + t * t * x2,
            (1 - t) ** 2 * y1 + 2 * (1 - t) * t * my + t * t * y2) for t in [i / 60 for i in range(61)]]
    w = larg * SS
    for cor, ww in (((0, 0, 0), w + 12 * SS), (VERM, w)):
        d.line(pts, fill=cor, width=ww, joint='curve')
        for p in (pts[0], pts[-1]):
            d.ellipse((p[0] - ww / 2, p[1] - ww / 2, p[0] + ww / 2, p[1] + ww / 2), fill=cor)
        ang = math.atan2(y2 - my, x2 - mx)
        L = 50 * SS
        for dd in (0.55, -0.55):
            q = (x2 - L * math.cos(ang + dd), y2 - L * math.sin(ang + dd))
            d.line([q, (x2, y2)], fill=cor, width=ww)
            d.ellipse((q[0] - ww / 2, q[1] - ww / 2, q[0] + ww / 2, q[1] + ww / 2), fill=cor)


def capa(arte, saida, linhas=(), setas=(), crop=(0.5, 0.5, 1.0), escurecer_topo=0, base=None):
    fundo = base if base is not None else _fit(arte, crop)
    if escurecer_topo:
        g = Image.new('L', (W, H), 0)
        gd = ImageDraw.Draw(g)
        for y in range(escurecer_topo):
            gd.line([(0, y), (W, y)], fill=int(230 * (1 - y / escurecer_topo)))
        fundo = Image.composite(Image.new('RGB', (W, H), 0), fundo, g)
    cam = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    for s in setas:
        _seta(d, *s)
    for l in linhas:
        x, y, t, tam = l[:4]
        _txt(d, x, y, t, tam, l[4] if len(l) > 4 else 'm')
    cam = cam.resize((W, H), Image.LANCZOS)
    out = fundo.convert('RGBA')
    out.alpha_composite(cam)
    out = out.convert('RGB')
    out.save(saida, quality=92)
    # teste de 120 px (tamanho no celular)
    out.resize((214, 120), Image.LANCZOS).save(saida.replace('.jpg', '_120.png'))
    return out
