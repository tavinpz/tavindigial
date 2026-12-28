#!/usr/bin/env python3
# python3 filmar-g.py provas <gancho> [t ...]   -> g/prova-<gancho>.jpg (folha de contato)
# python3 filmar-g.py video <gancho> [...]      -> g/<gancho>-gancho.mp4 (sem som)
import sys, subprocess, time, os, shutil
from playwright.sync_api import sync_playwright
from ganchos import G
aqui = os.path.dirname(os.path.abspath(__file__)); raiz = os.path.dirname(aqui)
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8779'], cwd=raiz, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1.2)
U = 'http://localhost:8779/video2/gancho.html?g='
def abre(pg, g):
    pg.goto(U + g, wait_until='load'); pg.evaluate("document.fonts.ready"); pg.evaluate("window.pronto"); pg.wait_for_timeout(300)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        erros = []; pg.on('pageerror', lambda e: erros.append(str(e)))
        m = sys.argv[1]
        if m == 'provas':
            from PIL import Image
            g = sys.argv[2]; H = G[g]['H']
            ts = [float(x) for x in sys.argv[3:]] or [i * H / 15 for i in range(16)]
            abre(pg, g); ims = []
            for t in ts:
                pg.evaluate("vaiPara(%f)" % t); pg.screenshot(path='/tmp/pg.jpg', type='jpeg', quality=82)
                ims.append(Image.open('/tmp/pg.jpg').resize((270, 480)))
            cols = min(len(ims), 8); rows = (len(ims) + cols - 1) // cols
            f = Image.new('RGB', (270 * cols, 480 * rows))
            for i, im in enumerate(ims): f.paste(im, ((i % cols) * 270, (i // cols) * 480))
            f.save('%s/g/prova-%s.jpg' % (aqui, g), quality=82); print(g, f.size, ['%.2f' % t for t in ts], erros[:3])
        elif m == 'video':
            for g in sys.argv[2:]:
                d = '%s/g/q-%s' % (aqui, g); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
                abre(pg, g); n = int(round(G[g]['H'] * 30)); ini = time.time()
                for i in range(n):
                    pg.evaluate("vaiPara(%f)" % (i / 30)); pg.screenshot(path='%s/%04d.jpg' % (d, i), type='jpeg', quality=93)
                print(g, n, 'quadros em', round(time.time() - ini), 's', erros[:2], flush=True)
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', d + '/%04d.jpg', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '15', '-preset', 'medium', '%s/g/%s-gancho.mp4' % (aqui, g)], check=True)
        b.close()
finally:
    srv.terminate()
