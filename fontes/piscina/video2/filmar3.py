#!/usr/bin/env python3
# python3 filmar3.py provas t1 t2 ...        -> sai/v3-prova.jpg (folha de contato)
# python3 filmar3.py video <nome> <t0> <t1>  -> sai/<nome>.mp4
# python3 filmar3.py leg <t1>                -> sai/q-leg3/%04d.png (transparente)
import sys, subprocess, time, os, shutil
from playwright.sync_api import sync_playwright
aqui = os.path.dirname(os.path.abspath(__file__)); raiz = os.path.dirname(aqui)
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8778'], cwd=raiz, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1.2)
U = 'http://localhost:8778/video2/v3.html?c='
os.makedirs(aqui + '/sai', exist_ok=True)
def abre(pg, c):
    pg.goto(U + c, wait_until='load'); pg.evaluate("document.fonts.ready"); pg.wait_for_function("[...document.images].every(i=>i.complete)"); pg.wait_for_timeout(500)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        erros = []; pg.on('pageerror', lambda e: erros.append(str(e)))
        m = sys.argv[1]
        if m == 'provas':
            from PIL import Image
            ts = [float(x) for x in sys.argv[2:]]; ims = []
            for c in ('cenas',):
                abre(pg, c)
                for t in ts:
                    pg.evaluate("vaiPara(%f)" % t); pg.screenshot(path='/tmp/p3.jpg', type='jpeg', quality=80)
                    ims.append(Image.open('/tmp/p3.jpg').resize((270, 480)))
            abre(pg, 'leg')
            for i, t in enumerate(ts):
                pg.evaluate("vaiPara(%f)" % t); pg.screenshot(path='/tmp/p3.png', omit_background=True)
                l = Image.open('/tmp/p3.png').resize((270, 480)); ims[i].paste(l, (0, 0), l)
            n = len(ims); cols = min(n, 8); rows = (n + cols - 1) // cols
            f = Image.new('RGB', (270 * cols, 480 * rows))
            for i, im in enumerate(ims): f.paste(im, ((i % cols) * 270, (i // cols) * 480))
            f.save(aqui + '/sai/v3-prova.jpg', quality=80); print(f.size, erros[:3])
        elif m == 'video':
            nome, t0, t1 = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); d = '%s/sai/q-%s' % (aqui, nome); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
            abre(pg, 'cenas'); n = int(round((t1 - t0) * 30)); ini = time.time()
            for i in range(n):
                pg.evaluate("vaiPara(%f)" % (t0 + i / 30)); pg.screenshot(path='%s/%04d.jpg' % (d, i), type='jpeg', quality=93)
            print(nome, n, 'quadros em', round(time.time() - ini), 's', erros[:2])
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', d + '/%04d.jpg', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-preset', 'medium', '%s/sai/%s.mp4' % (aqui, nome)], check=True)
        elif m == 'leg':
            t1 = float(sys.argv[2]); d = aqui + '/sai/q-leg3'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
            abre(pg, 'leg'); n = int(round(t1 * 30)); ini = time.time()
            for i in range(n):
                pg.evaluate("vaiPara(%f)" % (i / 30)); pg.screenshot(path='%s/%04d.png' % (d, i), omit_background=True)
            print('leg', n, 'quadros em', round(time.time() - ini), 's')
        b.close()
finally:
    srv.terminate()
