#!/usr/bin/env python3
"""Capa no estilo POVY: imagem pintada + número/frase grande (branco/amarelo, contorno preto) no canto + pílula vermelha.
uso: python3 capa_povy.py base.png saida.jpg "LINHA1" ["LINHA2"] ["PILULA"] [--lado esq|dir] [--cor2 amarelo|branco|azul] [--crop x0,y0,x1,y1]
"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

AN = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
CORES = {"amarelo": (255, 214, 40), "branco": (255, 255, 255), "azul": (140, 215, 255), "laranja": (255, 160, 40)}


def texto(d, xy, t, fs, cor, ancora, contorno):
    f = ImageFont.truetype(AN, fs)
    d.text(xy, t, font=f, fill=cor, anchor=ancora, stroke_width=contorno, stroke_fill=(0, 0, 0))
    return d.textbbox(xy, t, font=f, anchor=ancora, stroke_width=contorno)


def caber(t, fs, largura):
    while fs > 40 and ImageFont.truetype(AN, fs).getlength(t) > largura:
        fs -= 4
    return fs


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    op = {sys.argv[i][2:]: sys.argv[i + 1] for i in range(len(sys.argv) - 1) if sys.argv[i].startswith("--")}
    a = [x for x in a if x not in op.values()]
    base, saida = a[0], a[1]
    l1 = a[2] if len(a) > 2 else ""
    l2 = a[3] if len(a) > 3 else ""
    pil = a[4] if len(a) > 4 else ""
    im = Image.open(base).convert("RGB")
    if "crop" in op:
        im = im.crop(tuple(int(v) for v in op["crop"].split(",")))
    im = im.resize((1280, 720), Image.LANCZOS)
    if "realce" in op:
        k = float(op["realce"])
        im = ImageEnhance.Brightness(im).enhance(1 + 0.12 * k); im = ImageEnhance.Color(im).enhance(1 + 0.25 * k); im = ImageEnhance.Contrast(im).enhance(1 + 0.1 * k)
    # vinheta leve no canto do texto para garantir leitura
    lado = op.get("lado", "esq")
    m = Image.new("L", (1280, 720), 0)
    md = ImageDraw.Draw(m)
    cx = 0 if lado == "esq" else 1280
    yy = int(op.get("y", 18))
    md.ellipse((cx - 760, yy - 440, cx + 760, yy + 360), fill=150)
    m = m.filter(ImageFilter.GaussianBlur(90))
    im = Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, m)
    d = ImageDraw.Draw(im)
    x = 34 if lado == "esq" else 1246
    anc = "la" if lado == "esq" else "ra"
    larg = 760
    y = int(op.get("y", 18))
    if l1:
        fs = caber(l1, int(op.get("fs1", 150)), larg)
        bb = texto(d, (x, y), l1, fs, (255, 255, 255), anc, max(6, fs // 14))
        y = bb[3] - 6
    if l2:
        fs = caber(l2, int(op.get("fs2", 96)), larg)
        bb = texto(d, (x, y), l2, fs, CORES[op.get("cor2", "amarelo")], anc, max(5, fs // 14))
        y = bb[3] + 8
    if pil and not l2:
        y += 16
    if pil:
        f = ImageFont.truetype(AN, int(op.get("fsp", 46)))
        w = f.getlength(pil)
        x0 = x if lado == "esq" else x - w - 44
        d.rounded_rectangle((x0, y, x0 + w + 44, y + 66), radius=33, fill=(214, 40, 34), outline=(0, 0, 0), width=5)
        d.text((x0 + 22, y + 33), pil, font=f, fill=(255, 255, 255), anchor="lm")
    im.save(saida, quality=92)
    print("ok", saida)


if __name__ == "__main__":
    main()
