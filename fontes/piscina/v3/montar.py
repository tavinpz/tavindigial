#!/usr/bin/env python3
"""Monta a página de vendas v3 a partir da v2 (cabeçalho, CSS e script base) + corpo novo."""
import re, sys, pathlib
aqui = pathlib.Path(__file__).parent
velha = (aqui.parent / 'v2' / 'index.html').read_text(encoding='utf-8')

# cabeçalho
i_style = velha.find('<style>')
cab = velha[:i_style]
cab = cab.replace('<meta property="og:title" content="Água verde? Saiba o que colocar, quanto e em que ordem.">',
                  '<meta property="og:title" content="Jogou cloro e a água continua verde? Quase nunca é falta de cloro.">')
cab = cab.replace('<meta property="og:description" content="Toque em como está a água, informe o tamanho da piscina e veja o passo a passo com a dose de cada produto.">',
                  '<meta property="og:description" content="É o pH travando o cloro. O app mostra o que colocar, quanto e em que ordem para a sua piscina. Pagamento único, garantia de 7 dias.">')
cab += '<link rel="preload" href="img/tela-inicio.webp" as="image" type="image/webp">\n<link rel="preload" href="img/topo-a.webp" as="image" type="image/webp">\n<link rel="preload" href="img/topo-d.webp" as="image" type="image/webp">\n'
cab += "<script>document.documentElement.className='js'</script>\n"

css = velha[i_style + len('<style>'):velha.find('</style>')]
css += (aqui / 'extra.css').read_text(encoding='utf-8')

# script base da v2
i_sc = velha.rfind('<script>')
f_sc = velha.find('</script>', i_sc)
js = velha[i_sc + len('<script>'):f_sc]
resto = velha[f_sc + len('</script>'):]            # noscript + fecha body/html
js2 = (aqui / 'extra.js').read_text(encoding='utf-8')

corpo = (aqui / 'corpo.html').read_text(encoding='utf-8')

def svg_de(ancora):
    a = velha.find(ancora)
    if a < 0:
        sys.exit('âncora não encontrada: ' + ancora)
    s = velha.rfind('<svg', 0, a)
    e = velha.find('</svg>', s) + len('</svg>')
    if s < 0 or e > a + 2:
        sys.exit('svg não está logo antes de: ' + ancora)
    return velha[s:e]

usou_marca = [0]
def troca(m):
    svg = svg_de(m.group(1))
    return svg
corpo = re.sub(r'\{\{svg:(.+?)\}\}', troca, corpo)
if '{{' in corpo:
    sys.exit('sobrou marcador')

saida = cab + '<style>' + css + '</style>\n</head>\n' + corpo + '<script>' + js + '</script>\n<script>\n' + js2 + '</script>' + resto
(aqui / 'index.html').write_text(saida, encoding='utf-8')
print('ok', len(saida), 'bytes')
