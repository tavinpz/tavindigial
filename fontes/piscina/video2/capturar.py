import asyncio, subprocess, time, json
from playwright.async_api import async_playwright
RAIZ='/home/claude/tavindigial/public'
U='http://localhost:8765/piscina/app-q7x2/'
CENTRO="(s=>{const e=typeof s==='string'?document.querySelector(s):s;const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+scrollY+r.height/2]})"
async def main():
    srv=subprocess.Popen(['python3','-m','http.server','8765','--directory',RAIZ],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    time.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
        await pg.route('**/*', lambda r: r.abort() if 'localhost' not in r.request.url else r.continue_())
        async def sem_abas(): await pg.add_style_tag(content='#abas{display:none!important}')
        pos={}
        await pg.goto(U); await pg.wait_for_timeout(900); await sem_abas()
        await pg.screenshot(path='telas/a.png',full_page=True)
        pos['verde']=await pg.evaluate(CENTRO+"('a.amostra')")
        await pg.click('a.amostra >> nth=0'); await pg.wait_for_timeout(800); await sem_abas()
        await pg.screenshot(path='telas/b.png',full_page=True)
        pos['informe']=await pg.evaluate("(()=>{const a=[...document.querySelectorAll('#app a')].find(a=>/Informe o tamanho/.test(a.innerText));const r=a.getBoundingClientRect();return [r.x+r.width/2,r.y+scrollY+r.height/2]})()")
        await pg.goto(U+'#/piscina'); await pg.wait_for_timeout(800); await sem_abas()
        await pg.click('input[name=tipo][value=alvenaria]',force=True)
        await pg.click('input[name=filtro][value=areia]',force=True)
        async def foto(n):
            await pg.evaluate("document.activeElement&&document.activeElement.blur()"); await pg.wait_for_timeout(250); await pg.screenshot(path='telas/%s.png'%n,full_page=True)
        await foto('c0')
        await pg.fill('#f_comp','6'); await foto('c1')
        await pg.fill('#f_larg','3'); await foto('c2')
        await pg.fill('#f_prof1','1,20'); await pg.fill('#f_prof2','1,40'); await foto('c3')
        for k,s in [('comp','#f_comp'),('larg','#f_larg'),('prof1','#f_prof1'),('prof2','#f_prof2'),('salvar','#salvar')]:
            pos[k]=await pg.evaluate(CENTRO+"('%s')"%s)
        pos['litros']=await pg.evaluate("(()=>{const e=[...document.querySelectorAll('#app *')].find(e=>/^23\\.400 litros/.test(e.innerText||'')&&e.children.length<4);const r=e.getBoundingClientRect();return [r.x,r.y+scrollY,r.width,r.height]})()")
        await pg.click('#salvar'); await pg.wait_for_timeout(700)
        await pg.goto(U+'#/p/verde'); await pg.wait_for_timeout(900); await sem_abas()
        await pg.screenshot(path='telas/d.png',full_page=True)
        pos['doses']=await pg.evaluate("[...document.querySelectorAll('#app .dose')].map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y+scrollY,r.width,r.height]})")
        json.dump(pos,open('telas/pos.json','w')); print(pos)
        await b.close()
    srv.terminate()
asyncio.run(main())
