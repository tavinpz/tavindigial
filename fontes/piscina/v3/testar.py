import sys, subprocess, time, json
from playwright.sync_api import sync_playwright
PORTA=8765
srv=subprocess.Popen([sys.executable,'-m','http.server',str(PORTA)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(1.2)
larguras=[320,360,390,430,768,1024,1280,1600]
fotos=set(int(x) for x in sys.argv[1:]) if len(sys.argv)>1 else {390,1280}
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for w in larguras:
            ctx=b.new_context(viewport={'width':w,'height':844 if w<700 else 900},device_scale_factor=1)
            pg=ctx.new_page(); erros=[]; ruins=[]
            pg.on('pageerror',lambda e:erros.append(str(e)))
            pg.on('response',lambda r: ruins.append((r.status,r.url)) if r.status>=400 and 'facebook' not in r.url else None)
            pg.goto('http://localhost:%d/index.html'%PORTA,wait_until='load')
            pg.evaluate("localStorage.setItem('pnp_ck','1')")
            H=pg.evaluate("document.documentElement.scrollHeight")
            y=0
            while y<H:
                pg.evaluate("window.scrollTo(0,%d)"%y); pg.wait_for_timeout(120); y+=500
            pg.wait_for_timeout(1300)
            r=pg.evaluate("""()=>{
              const de=document.documentElement; const fora=[];
              document.querySelectorAll('main *, header *, footer *').forEach(el=>{const b=el.getBoundingClientRect(); if(b.width&&(b.right>innerWidth+1||b.left<-1)){ const cs=getComputedStyle(el); let p=el,ok=false; while(p&&p!==document.body){const s=getComputedStyle(p); if(s.overflowX==='hidden'||s.overflowX==='auto'||s.overflow==='hidden'){ok=true;break;} p=p.parentElement;} if(!ok) fora.push(el.tagName+'.'+el.className+' '+Math.round(b.left)+'..'+Math.round(b.right)); }});
              const imgs=[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src);
              return {sw:de.scrollWidth,iw:innerWidth,alt:de.scrollHeight,fora:fora.slice(0,6),quebradas:imgs,vis:document.querySelectorAll('[data-vis]:not(.vis)').length,fontes:[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family)}
            }""")
            print(w,'overflow',r['sw']-r['iw'],'altura',r['alt'],'fora',r['fora'],'img quebradas',r['quebradas'],'sem vis',r['vis'],'fontes',sorted(set(r['fontes'])),'erros',erros,'http',ruins)
            if w in fotos:
                pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(500)
                pg.screenshot(path='prova-%d.png'%w,full_page=True)
            ctx.close()
        b.close()
finally:
    srv.terminate()
