import sys, subprocess, time, os, shutil
from playwright.sync_api import sync_playwright
modo=sys.argv[1]  # imagens | provas | video
raiz=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8767'],cwd=raiz,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1.2)
U='http://localhost:8767/criativos/criativos.html?c='
def pronto(pg):
    pg.evaluate("document.fonts.ready"); pg.wait_for_function("[...document.images].every(i=>i.complete)"); pg.wait_for_timeout(300)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        if modo=='imagens':
            pg=b.new_page(viewport={'width':1080,'height':1350})
            for c in ['s1','s2','s3','s4','s5','s6']:
                pg.goto(U+c,wait_until='load'); pronto(pg)
                pg.screenshot(path='sai/%s.png'%c,clip={'x':0,'y':0,'width':1080,'height':1350})
        elif modo=='provas':
            pg=b.new_page(viewport={'width':1080,'height':1920})
            for c,ts in [('v1',[1.2,4.9,8.6,10.2,12.2,14.4]),('v2',[1.5,2.6,4.2,5.3,7.6,10.4])]:
                pg.goto(U+c,wait_until='load'); pronto(pg)
                for t in ts:
                    pg.evaluate("vaiPara(%s)"%t); pg.screenshot(path='sai/p-%s-%04d.jpg'%(c,int(t*10)),type='jpeg',quality=80)
        else:
            c=sys.argv[2]; dur=float(sys.argv[3]); fps=30
            d='sai/q-'+c; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
            pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto(U+c,wait_until='load'); pronto(pg)
            n=int(dur*fps); t0=time.time()
            for i in range(n):
                pg.evaluate("vaiPara(%f)"%(i/fps)); pg.screenshot(path='%s/%04d.jpg'%(d,i),type='jpeg',quality=92)
            print(c,n,'quadros em',round(time.time()-t0),'s')
        b.close()
finally:
    srv.terminate()
