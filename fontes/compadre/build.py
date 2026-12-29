"""Compadre: monta a versão com a carta real (Word de 18/12) e as fotografias do Sr. Carlos (21/12).
Uso: python3 build.py <pasta de origem (compadre-porto)> <pasta de destino>"""
import sys, os, re, json, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dados

SRC, DST = sys.argv[1], sys.argv[2]
FOTOS_DIR = '/home/claude/compadre/fotos_site'
if os.path.abspath(SRC) != os.path.abspath(DST):
    os.makedirs(DST, exist_ok=True)
    for f in ('index.html', 'menu.html', 'cardapio.json'):
        shutil.copy(os.path.join(SRC, f), os.path.join(DST, f))
    shutil.copytree(os.path.join(SRC, 'fonts'), os.path.join(DST, 'fonts'), dirs_exist_ok=True)
shutil.copytree(FOTOS_DIR, os.path.join(DST, 'fotos'), dirs_exist_ok=True)

def sub1(pat, rep, s, flags=0, n=1):
    out, k = re.subn(pat, lambda m: rep if isinstance(rep, str) else rep(m), s, flags=flags)
    assert k == n, (pat[:70], k)
    return out
def rep1(a, b, s, n=1):
    assert s.count(a) == n, (a[:70], s.count(a))
    return s.replace(a, b)

# ---------- dados ----------
C = json.load(open(os.path.join(SRC, 'cardapio.json'), encoding='utf-8'))
C['_como_editar'] = ("ementa = a carta completa (secções, grupos e pratos; o nome fica sempre em português e as outras línguas levam a tradução por baixo). "
                     "pratos = as fichas com fotografia (a chave 'id' liga a ficha ao prato da ementa). Depois de editar, embutir de novo na linha 'cardapio=' do index.html.")
C['pratoDoDia'] = {}
C['pratos'] = dados.pratos()
C['ementa'] = dados.ementa()
C['couvert'] = dados.COUVERT
V = C['vinhos']
V['destaque']['pratos'] = ['porco-castanhas', 'favas', 'cogumelos']
troca = {'caril': 'caril-frango', 'bacalhau': 'bacalhau-braga'}
V['harmonia'] = [dict(h, prato=troca.get(h['prato'], h['prato'])) for h in V['harmonia'] if h['prato'] != 'sericaia']
ids = {p['id'] for p in C['pratos']}
assert all(h['prato'] in ids for h in V['harmonia']), [h['prato'] for h in V['harmonia']]
for s in C['ementa']:
    for g in s['grupos']:
        for it in g['itens']:
            assert it.get('id') is None or it['id'] in ids, it
C = {k: C[k] for k in ('_como_editar', 'pratoDoDia', 'pratos', 'ementa', 'couvert', 'vinhos')}
json.dump(C, open(os.path.join(DST, 'cardapio.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- index.html ----------
h = open(os.path.join(DST, 'index.html'), encoding='utf-8').read()
G = r'https://lh3\.googleusercontent\.com/[^" ]+'
loc = lambda k: f'fotos/{k}-400.webp 400w, fotos/{k}-800.webp 800w, fotos/{k}-1400.webp 1400w'

h = rep1('carne de porco à alentejana, sericaia.', 'carne de porco à alentejana, caril de frango à angolana.', h)
h = sub1(r'(<link rel="preload" as="image" imagesrcset=")[^"]+(")', lambda m: m.group(1) + loc('muamba') + m.group(2), h)
h = sub1(r'(<img class="on" src=")' + G + r'(" srcset=")[^"]+(")', lambda m: m.group(1) + 'fotos/muamba-800.webp' + m.group(2) + loc('muamba') + m.group(3), h)
h = rep1('alt="Muamba de galinha à angolana do Compadre"', 'alt="Muamba de galinha do Compadre"', h)
h = sub1(r'<img src="' + G + r'" srcset="[^"]+" sizes="([^"]+)" decoding="async" alt="Carlos Fortunato sentado numa mesa do Compadre"',
         lambda m: f'<img src="fotos/carlos-800.webp" srcset="fotos/carlos-400.webp 400w, fotos/carlos-800.webp 800w, fotos/carlos-1400.webp 1400w" sizes="{m.group(1)}" decoding="async" alt="Carlos Fortunato ao balcão do Compadre, com a garrafeira ao fundo"', h)
# três cozinhas: fotos da casa e sai Cabo Verde (não está na carta)
h = sub1(r'<img src="' + G + r'"( decoding="async" alt="Polvo à lagareiro")', lambda m: '<img src="fotos/polvo-400.webp"' + m.group(1), h)
h = sub1(r'<img src="' + G + r'"( decoding="async" alt="Muamba de galinha")', lambda m: '<img src="fotos/muamba-400.webp"' + m.group(1), h)
h = sub1(r'\n *<div class="paragem"><div class="ph"><img src="' + G + r'" decoding="async" alt="Cachupa"[^\n]*', '', h)
h = rep1('>No Compadre cruzam-se o Porto, o Alentejo, Angola e Cabo Verde. Cada paragem tem o seu prato.<', '>No Compadre cruzam-se o Porto, o Alentejo e Angola. Cada paragem tem o seu prato.<', h)
h = rep1('>Carne de porco à alentejana e sericaia cozida no barro.<', '>Carne de porco à alentejana, açorda de bacalhau e migas.<', h)

# fotografias servidas pelo próprio site
LOC = [p['id'] for p in C['pratos'] if p['id'] != 'porco-alentejana']
h = rep1("const foto=(k,w)=>{if(!FOTOS[k])return'';w=Math.min(w,TETO);return FOTOS[k]+'=w'+w+'-h'+w+'-k-no'};",
         "const LOC=new Set(" + json.dumps(LOC) + ");\nconst foto=(k,w)=>{w=Math.min(w,TETO);if(LOC.has(k))return'fotos/'+k+'-'+(w<=440?400:w<=880?800:1400)+'.webp';if(!FOTOS[k])return'';return FOTOS[k]+'=w'+w+'-h'+w+'-k-no'};", h)

T6 = {
 'pt': {'em.h3': 'A ementa completa', 'em.p': 'Todos os pratos da casa, tal como estão na carta do Compadre. Os que têm fotografia abrem ao toque.',
        'f.entradas': 'Entradas', 'o.entradas': 'Entrada', 'f.africa': 'Angola', 'o.africa': 'Angola', 'carta.mais': 'Ver mais pratos com fotografia',
        'rota.p': 'No Compadre cruzam-se o Porto, o Alentejo e Angola. Cada paragem tem o seu prato.', 'rota.alentejo': 'Carne de porco à alentejana, açorda de bacalhau e migas.',
        'hero.cap': 'A estrela da casa: muamba de galinha.'},
 'en': {'em.h3': 'The full menu', 'em.p': 'Every dish of the house, just as on the menu at Compadre. Tap the ones with a photo to see them.',
        'f.entradas': 'Starters', 'o.entradas': 'Starter', 'f.africa': 'Angola', 'o.africa': 'Angola', 'carta.mais': 'See more dishes with photos',
        'rota.p': 'At Compadre, Porto, the Alentejo and Angola meet. Every stop has its dish.', 'rota.alentejo': 'Alentejo pork with clams, salt cod açorda and migas.',
        'hero.cap': 'The star of the house: chicken muamba.'},
 'fr': {'em.h3': 'La carte complète', 'em.p': "Tous les plats de la maison, tels qu'ils figurent sur la carte du Compadre. Touchez ceux qui ont une photo pour les voir.",
        'f.entradas': 'Entrées', 'o.entradas': 'Entrée', 'f.africa': 'Angola', 'o.africa': 'Angola', 'carta.mais': 'Voir plus de plats en photo',
        'rota.p': "Au Compadre se croisent Porto, l'Alentejo et l'Angola. Chaque étape a son plat.", 'rota.alentejo': "Porc aux palourdes de l'Alentejo, açorda de morue et migas.",
        'hero.cap': 'La vedette de la maison : la muamba de poulet.'},
 'de': {'em.h3': 'Die ganze Speisekarte', 'em.p': 'Alle Gerichte des Hauses, so wie sie auf der Karte des Compadre stehen. Gerichte mit Foto lassen sich antippen.',
        'f.entradas': 'Vorspeisen', 'o.entradas': 'Vorspeise', 'f.africa': 'Angola', 'o.africa': 'Angola', 'carta.mais': 'Mehr Gerichte mit Foto ansehen',
        'rota.p': 'Im Compadre treffen sich Porto, der Alentejo und Angola. Jede Station hat ihr Gericht.', 'rota.alentejo': 'Schweinefleisch mit Muscheln aus dem Alentejo, Açorda mit Kabeljau und Migas.',
        'hero.cap': 'Der Star des Hauses: Hähnchen-Muamba.'},
}
h = rep1("for(const l in T5)Object.assign(T[l],T5[l]);", "for(const l in T5)Object.assign(T[l],T5[l]);\nconst T6=" + json.dumps(T6, ensure_ascii=False) + ";\nfor(const l in T6)Object.assign(T[l],T6[l]);", h)

# abertura: só pratos da carta, quatro deles com fotografia da casa
h = rep1("const HP=['muamba','polvo','cachupa','porco-alentejana','sericaia'];", "const HP=['muamba','polvo','caril-frango','bacalhau-braga','porco-alentejana'];", h)
for a, b in (("cachupa:'pela cachupa.'", "'caril-frango':'pelo caril.'"), ("sericaia:'pela sericaia.'", "'bacalhau-braga':'pelo bacalhau.'"),
             ("cachupa:'the cachupa.'", "'caril-frango':'the curry.'"), ("sericaia:'the sericaia.'", "'bacalhau-braga':'the salt cod.'"),
             ("cachupa:'la cachupa.'", "'caril-frango':'le curry.'"), ("sericaia:'la sericaia.'", "'bacalhau-braga':'la morue.'"),
             ("cachupa:'der Cachupa.'", "'caril-frango':'des Currys.'"), ("sericaia:'der Sericaia.'", "'bacalhau-braga':'des Kabeljaus.'")):
    h = rep1(a, b, h)
h = rep1("const CATS=['todos','norte','alentejo','africa','doces'];", "const CATS=['todos','norte','alentejo','africa','entradas'];", h)

# ementa completa
CSS = """<style>
.hoje[hidden]{display:none}
.ementa{margin-top:clamp(44px,6vw,68px)}
.ementa h3{font-size:clamp(24px,3.4vw,30px)}
.ementa>p{color:var(--suave);font-size:16px;line-height:1.55;margin:8px 0 18px;max-width:52ch}
.em-s{background:var(--papel);border-radius:18px;box-shadow:0 0 0 1px var(--linha);margin-top:10px}
.em-s summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:10px;padding:0 18px;min-height:62px;font:400 19px/1.2 var(--serif);color:var(--fundo);-webkit-tap-highlight-color:transparent}
.em-s summary::-webkit-details-marker{display:none}
.em-s summary>span{flex:1}
.em-s summary em{font:600 12px/1 var(--sans);color:var(--suave);background:var(--cal2);border-radius:999px;padding:4px 8px}
.em-s summary svg{color:var(--azul);transition:transform .3s}
.em-s[open] summary svg{transform:rotate(90deg)}
.em-l{padding:0 18px 8px}
.em-l h4{font:400 16px/1.2 var(--serif);color:var(--ocre2);margin:0;padding:14px 0 2px;border-top:1px solid var(--linha)}
.em-l h4+.em-i{border-top:0}
.em-i{display:flex;align-items:center;gap:14px;width:100%;padding:13px 0;border:0;border-top:1px solid var(--linha);background:none;text-align:left;font:inherit;color:inherit}
.em-i .tx{flex:1;min-width:0}
.em-i strong{display:block;font:600 16px/1.35 var(--sans);color:var(--tinta)}
.em-i .tx span{display:block;font-size:14.5px;line-height:1.4;color:var(--suave);margin-top:2px}
.em-i.tem{cursor:pointer}
.em-i .fo{flex:none;width:54px;height:54px;border-radius:14px;overflow:hidden;background:var(--cal2)}
.em-i .fo img{width:100%;height:100%;object-fit:cover;display:block}
.em-c{color:var(--suave);font-size:14px;line-height:1.5;margin:16px 2px 0;max-width:70ch}
@media(min-width:900px){.em-l{columns:2;column-gap:48px;padding-bottom:14px}.em-i,.em-l h4{break-inside:avoid}.em-l h4{column-span:all}}
</style>
"""
h = rep1('<section class="carta" id="carta" aria-labelledby="t3">', CSS + '<section class="carta" id="carta" aria-labelledby="t3">', h)
h = rep1('    <div class="rodape-c">', '    <div class="ementa revela"><h3 data-i="em.h3">A ementa completa</h3><p data-i="em.p">Todos os pratos da casa, tal como estão na carta do Compadre. Os que têm fotografia abrem ao toque.</p><div id="ementa"></div></div>\n    <div class="rodape-c">', h)
JS = r"""/* ===== ementa completa (carta do Sr. Carlos) ===== */
const emAb=new Set(['rec']);
function desenharEmenta(){const E=cardapio&&cardapio.ementa,el=$('#ementa');if(!E||!el)return;const tl=o=>o[L]||o.pt;
 el.innerHTML=E.map(s=>{const n=s.grupos.reduce((a,g)=>a+g.itens.length,0);
  return `<details class="em-s" data-s="${esc(s.id)}"${emAb.has(s.id)?' open':''}><summary><span>${esc(tl(s.t))}</span><em>${n}</em>${chev}</summary><div class="em-l">`+s.grupos.map(g=>(g.t?`<h4>${esc(tl(g.t))}</h4>`:'')+g.itens.map(it=>{const tx=`<span class="tx"><strong>${esc(it.pt)}</strong>${L==='pt'?(it.d?`<span>${esc(it.d)}</span>`:''):`<span>${esc(it[L]||'')}</span>`}</span>`;
   return it.id&&prato(it.id)?`<button type="button" class="em-i tem" data-id="${esc(it.id)}">${tx}<span class="fo"><img src="${foto(prato(it.id).foto,160)}" alt="" loading="lazy"></span></button>`:`<div class="em-i">${tx}</div>`}).join('')).join('')+`</div></details>`}).join('')+(cardapio.couvert?`<p class="em-c">${esc(tl(cardapio.couvert))}</p>`:'')}
$('#ementa').addEventListener('toggle',e=>{const d=e.target;if(d&&d.dataset&&d.dataset.s){if(d.open)emAb.add(d.dataset.s);else emAb.delete(d.dataset.s)}},true);
$('#ementa').addEventListener('click',e=>{const b=e.target.closest('.tem');if(b){folhaLista=cardapio.pratos.slice();abrirFolha(b.dataset.id)}});

/* ===== vinhos ===== */"""
h = rep1('/* ===== vinhos ===== */', JS, h)
h = rep1('desenharCarta();desenharVinhos();', 'desenharCarta();desenharEmenta();desenharVinhos();', h)
h = sub1(r'(?m)^cardapio=\{.*\};$', 'cardapio=' + json.dumps(C, ensure_ascii=False, separators=(',', ':')) + ';', h)
open(os.path.join(DST, 'index.html'), 'w', encoding='utf-8').write(h)

# ---------- menu.html (carta leve para enviar) ----------
m = open(os.path.join(DST, 'menu.html'), encoding='utf-8').read()
m = sub1(r" const p=dados\.pratos\.find.*?\.join\(''\)\}\)\.join\(''\)\}",
         " const tl=o=>o[L]||o.pt;document.getElementById('hoje').hidden=true;\n document.getElementById('lista').innerHTML=dados.ementa.map(s=>`<h2>${esc(tl(s.t))}</h2>`+s.grupos.map(g=>(g.t?`<h3>${esc(tl(g.t))}</h3>`:'')+g.itens.map(q=>`<div class=\"prato\"><strong>${esc(q.pt)}</strong>${L==='pt'?(q.d?`<span>${esc(q.d)}</span>`:''):`<span>${esc(q[L]||'')}</span>`}</div>`).join('')).join('')).join('')+(dados.couvert?`<p class=\"nota\">${esc(tl(dados.couvert))}</p>`:'')}", m, flags=re.S)
m = rep1('</style>', '#lista h3{margin:16px 0 0;font:600 15px/1.3 inherit;color:#A86F07}\n</style>', m, n=m.count('</style>')) if m.count('</style>') == 1 else m
for a, b in (("africa:'Angola e Cabo Verde'", "africa:'Angola'"), ("africa:'Angola and Cape Verde'", "africa:'Angola'"), ("africa:'Angola et Cap-Vert'", "africa:'Angola'"), ("africa:'Angola und Kap Verde'", "africa:'Angola'")):
    m = rep1(a, b, m)
open(os.path.join(DST, 'menu.html'), 'w', encoding='utf-8').write(m)
print('ok', DST, len(h), 'bytes; fichas', len(C['pratos']), '; ementa', sum(len(g['itens']) for s in C['ementa'] for g in s['grupos']))
