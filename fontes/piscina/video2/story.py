#!/usr/bin/env python3
# Storyboard de uma tela: python3 story.py -> sai/storyboard.jpg
import subprocess, sys, time, os
from playwright.sync_api import sync_playwright
aqui=os.path.dirname(os.path.abspath(__file__)); raiz=os.path.dirname(aqui)
def vaga(img, quem, clipe, leg):
    return '<div class="q"><div class="t" style="background-image:linear-gradient(180deg,rgba(4,40,74,.15),rgba(4,40,74,.55)),url(../v3/img/%s)"><span class="vg">%s<small>clipe %s</small></span><b class="lg">%s</b></div>' % (img, quem, clipe, leg)
def meu(arq, leg=''):
    return '<div class="q"><div class="t" style="background-image:url(sai/%s)">%s</div>' % (arq, ('<b class="lg">%s</b>' % leg) if leg else '')
P=[(vaga('agua-verde.webp','Beto, selfie','B1','Três dias<br><i>jogando cloro</i>'),'0 a 3 s','Gancho caseiro','você gera'),
   (vaga('agua-limpa.webp','Lívia','L1','Para de<br><i>jogar cloro</i>'),'3 a 6 s','A virada','você gera'),
   (meu('p-medidas-360.jpg'),'6 a 10 s','De 4 medidas, 1 trabalha','gráfico meu + Lívia'),
   (meu('p-ordem-350.jpg'),'10 a 14 s','A ordem certa','gráfico meu + Lívia'),
   (meu('p-app-550.jpg'),'14 a 21 s','Tela real do app','eu gravo'),
   (vaga('agua-limpa.webp','Beto, joinha','B3','Na ordem certa,<br><i>a água volta</i>'),'21 a 25 s','Piscina azul','você gera'),
   (meu('p-fim-240.jpg'),'25 a 30 s','Teste grátis e preço','Lívia + cartão meu')]
H='''<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:"Bric";font-weight:600 800;src:url(../v3/f/bric.woff2) format("woff2")}
@font-face{font-family:"Fig";font-weight:400 800;src:url(../v3/f/fig.woff2) format("woff2")}
*{box-sizing:border-box;margin:0}body{width:1960px;background:#EEF5F9;font-family:Fig;color:#062C47;padding:44px 40px 40px}
h1{font:800 44px Bric;letter-spacing:-.02em}p.s{font:500 24px Fig;color:#4B6B80;margin:6px 0 30px}
.r{display:flex;gap:20px}.q{flex:1}
.t{position:relative;aspect-ratio:9/16;border-radius:22px;background-size:cover;background-position:50% 0;overflow:hidden;box-shadow:0 10px 30px rgba(6,44,71,.18)}
.vg{position:absolute;left:14px;right:14px;top:26%;text-align:center;font:700 22px Fig;color:#fff;border:2px dashed rgba(255,255,255,.75);border-radius:14px;padding:14px 6px}
.vg small{display:block;font:500 17px Fig;opacity:.85;margin-top:2px}
.lg{position:absolute;left:0;right:0;top:57%;text-align:center;font:800 27px/1.05 Bric;color:#fff;-webkit-text-stroke:4px rgba(3,24,44,.92);paint-order:stroke fill}
.lg i{font-style:normal;color:#FFC83A}
.q h3{font:800 23px Bric;margin-top:14px}.q em{display:block;font:600 19px Fig;font-style:normal;color:#075A96;margin-top:12px}.q h3{margin-top:2px}.q u{display:inline-block;text-decoration:none;font:600 17px Fig;color:#4B6B80;margin-top:2px}
</style><h1>Piscina no Ponto: o vídeo de 30 s, cena por cena</h1><p class="s">Onde tem moldura tracejada entra o clipe que você gera. O resto já está pronto aqui.</p><div class="r">'''
for q,t,n,w in P: H+=q+'<em>%s</em><h3>%s</h3><u>%s</u></div>'%(t,n,w)
H+='</div>'
open(aqui+'/story.html','w').write(H)
srv=subprocess.Popen([sys.executable,'-m','http.server','8769'],cwd=raiz,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1.2)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=b.new_page(viewport={'width':1960,'height':800}); pg.goto('http://localhost:8769/video2/story.html',wait_until='load'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        pg.screenshot(path=aqui+'/sai/storyboard.jpg',type='jpeg',quality=90,full_page=True)
        b.close()
finally: srv.terminate()
