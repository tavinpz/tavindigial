#!/usr/bin/env python3
# python3 filmar.py provas            -> quadros soltos para conferir
# python3 filmar.py video <c> <dur>   -> sai/<c>.mp4 (1080x1920, 30 fps)
import sys, subprocess, time, os, shutil
from playwright.sync_api import sync_playwright
aqui = os.path.dirname(os.path.abspath(__file__))
raiz = os.path.dirname(aqui)
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8768'], cwd=raiz, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2)
U = 'http://localhost:8768/video2/comp.html?c='
os.makedirs(aqui + '/sai', exist_ok=True)
def pronto(pg):
    pg.evaluate("document.fonts.ready")
    pg.wait_for_function("[...document.images].every(i=>i.complete)")
    pg.wait_for_timeout(400)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        if sys.argv[1] == 'provas':
            lista = {'app': [.5, .72, 1.45, 2.2, 2.4, 3.3, 4.0, 5.5], 'medidas': [.9, 1.9, 3.6], 'ordem': [.6, 1.3, 3.5], 'fim': [.6, 2.4]}
            for c in (sys.argv[2:] or lista):
                pg.goto(U + c, wait_until='load'); pronto(pg)
                for t in lista[c]:
                    pg.evaluate("vaiPara(%s)" % t)
                    pg.screenshot(path='%s/sai/p-%s-%03d.jpg' % (aqui, c, int(t * 100)), type='jpeg', quality=78)
        elif sys.argv[1] == 'trilha':
            dur, fps = float(sys.argv[2]), 30
            d = aqui + '/sai/q-trilha'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
            pg.goto(U + 'trilha', wait_until='load'); pronto(pg)
            n = int(round(dur * fps)); t0 = time.time()
            for i in range(n):
                pg.evaluate("vaiPara(%f)" % (i / fps))
                pg.screenshot(path='%s/%04d.png' % (d, i), omit_background=True)
            print('trilha', n, 'quadros em', round(time.time() - t0), 's')
        else:
            c, dur, fps = sys.argv[2], float(sys.argv[3]), 30
            extra = sys.argv[4] if len(sys.argv) > 4 else ''
            d = '%s/sai/q-%s' % (aqui, c); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
            pg.goto(U + c + extra, wait_until='load'); pronto(pg)
            n = int(dur * fps); t0 = time.time()
            for i in range(n):
                pg.evaluate("vaiPara(%f)" % (i / fps))
                pg.screenshot(path='%s/%04d.jpg' % (d, i), type='jpeg', quality=93)
            print(c, n, 'quadros em', round(time.time() - t0), 's')
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', d + '/%04d.jpg', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-preset', 'medium', '-movflags', '+faststart', '%s/sai/%s.mp4' % (aqui, c)], check=True)
        b.close()
finally:
    srv.terminate()
