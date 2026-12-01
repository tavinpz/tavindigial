# Gera public/snb/v10/roteiro.json do Strong Not Big #10 "Why Climbers Have Unfair Finger Strength" (doc 108).
# Arte em public/snb/v10/a: cenas 16:9 do Gemini (c_*) + poses do #07 copiadas.
import json, os
def F(txt, p=0, **v): return {'txt': txt, 'p': p, 'v': v}
LIMPA = dict(icone=None, big=None, sub=None, num=None, lista=None, cart=None, rank=None, barras=None, anel=None, brilho=None, figs=None, mao=None,
             aviso=None, bigy=None, c=None, obj=None, face=None, zoom=None, foco=None, arte=None)
def N(**v): return {**LIMPA, **v}
def A(s, x=520, h=860, base=1040, **o): return dict(s=s, x=x, h=h, base=base, **o)
FULL = lambda s, **o: dict(s=s, x=960, h=1080, base=1080, ar=1.78, **o)
DIR = 'snb/v10/a'
R = []
def B(cena, falas, fonte=None): R.append({'cena': cena, 'et': None, 'fonte': fonte, 'dir': DIR, 'falas': falas})

B('gancho', falas=[
 F("He's forty eight. He's never benched heavy in his life.", **N(arte=[FULL('c_hang2', ja=1, pulso=[0.2, 0.25, 150])], zoom=1.1, foco=[560, 400], big='48 · NEVER BENCHED HEAVY', bigy=1, c=1)),
 F("And he can hang from an edge the width of a finger longer than a man twice his size can hold on at all.", **N(arte=[FULL('c_hang2', ja=1, treme=1)], imp=1, zoom=1.16, foco=[1300, 420], big='TWICE HIS SIZE · GONE', bigy=1, c=1)),
 F("Swiss doctors scanned the fingers of thirty one elite climbers, average age forty eight, with more than thirty years of climbing each.", **N(obj=[dict(t='cartao', tit='FRÖHLICH ET AL. · 2021', l=['31 elite climbers · average age 48', '30+ years of climbing · fingers on ultrasound'])])),
 F("Their finger tendons were thicker than in men their age who don't climb.", **N(arte=[FULL('c_mao', ja=1, pulso=[0.45, 0.45, 200])], zoom=1.08, big='THICKER TENDONS', bigy=1, c=1)),
 F("And over the previous ten years, they had kept getting thicker.", p=0.2, **N(arte=[FULL('c_mao', ja=1, pulso=[0.45, 0.45, 260])], imp=1, zoom=1.16, foco=[900, 480], big='STILL GROWING AT 48', bigy=1, c=1)),
])

B('aposta', falas=[
 F("That's the part that should bother you.", **N(big='THAT SHOULD BOTHER YOU', c=1)),
 F("Most people assume everything in your hands only gets weaker after forty.", **N(arte=[A('r_dor', 520, 760)], big='AFTER 40:', sub='hands only get WEAKER?')),
 F("Grip fades, knuckles ache, and one day the jar wins.", **N(lista=dict(it=['grip FADES', 'knuckles ACHE', 'the JAR wins'], auto=1, lado=1), arte=[A('r_choque', 520, 600, 820)])),
 F("These men were nearly fifty, and their hands were still building tissue.", **N(arte=[FULL('c_leve', ja=1)], zoom=1.06, big='STILL BUILDING · NEAR 50', bigy=1, c=1)),
 F("So what are climbers doing that the rest of us aren't? And can you steal it without ever touching a rock?", **N(arte=[A('h_aponta', 520, 940)], big='STEAL IT', sub='without touching a ROCK')),
])

B('anatomia', falas=[
 F("First, a strange fact. Your fingers have almost no muscle in them.", **N(big='FINGERS: ~NO MUSCLE', c=1, imp=1)),
 F("The muscles that close your fingers are in your forearm.", **N(arte=[FULL('c_mao', ja=1, pulso=[0.75, 0.75, 200])], zoom=1.12, foco=[1300, 760], big='THE ENGINE: FOREARM', bigy=1, c=1)),
 F("They pull on long tendons that run all the way to your fingertips, like the strings of a puppet.", **N(arte=[FULL('c_mao', ja=1, pulso=[0.55, 0.5, 180])], zoom=1.1, foco=[960, 500], big='TENDONS = STRINGS', bigy=1, c=1)),
 F("And to keep those tendons from snapping away from the bone when you pull hard, they run through little rings of tissue called pulleys.", **N(arte=[FULL('c_mao', ja=1, pulso=[0.38, 0.45, 120])], zoom=1.22, foco=[760, 460], big='PULLEYS = RINGS', bigy=1, c=1)),
 F("So finger strength is really three things.", **N(big='3 THINGS', c=1)),
 F("Forearm muscle. Tendons. And the pulleys holding it all together.", **N(lista=dict(it=['FOREARM muscle', 'TENDONS', 'PULLEYS'], auto=1))),
 F("The muscle you can build in a few months. The other two take years.", **N(cart=dict(it=[['MUSCLE', 'forearm', 'MONTHS', 'bom'], ['TENDONS + PULLEYS', 'the cables and rings', 'YEARS', 'mau']]))),
 F("And climbers have spent years on exactly that.", **N(arte=[FULL('c_hang2', ja=1)], zoom=1.08, foco=[560, 420], big='YEARS ON THAT', bigy=1, c=1)),
])

B('motor', fonte='Marsala, 2019 · University of Central Florida (master\'s thesis, ultrasound)', falas=[
 F("Start with the engine.", **N(big='1 · THE ENGINE', c=1)),
 F("A study in Florida put ultrasound on the forearms of twenty two climbers and eleven people who don't climb.", **N(obj=[dict(t='cartao', tit='MARSALA · 2019 · ULTRASOUND', l=['22 climbers vs 11 non-climbers', 'finger-closing muscles of the forearm'])])),
 F("The finger-closing muscles on both sides of the forearm were significantly thicker in the climbers.", **N(cart=dict(it=[['NON-CLIMBERS', 'forearm flexors', 'THINNER', 'mau'], ['CLIMBERS', 'forearm flexors', 'THICKER', 'bom']]))),
 F("And these weren't veterans. Most were in their early twenties.", **N(big='NOT VETERANS', sub='mostly early TWENTIES', c=1)),
 F("Now look at how most of us train grip.", **N(arte=[A('r_flex', 520, 820)], big='HOW WE TRAIN GRIP')),
 F("Curls. Rows. Pull ups with straps.", **N(lista=dict(it=['CURLS', 'ROWS', 'pull ups with STRAPS'], auto=1, lado=1, x=1), arte=[A('r_flex2', 520, 820)])),
 F("Your biceps get the work. Your fingers just hold on, for a second or two, and let go.", **N(arte=[A('r_flex2', 520, 820)], big='FINGERS: 2 SECONDS', sub='then LET GO')),
 F("A climber's fingers are under tension for minutes at a time, on edges where the only thing between them and the floor is the tips of four fingers.", **N(cart=dict(it=[['GYM', 'per rep', '~2 SECONDS', 'mau'], ['CLIMBING', 'fingers under load', 'MINUTES', 'bom']]))),
 F("That's not grip work at the end of the session. That is the session.", p=0.2, **N(arte=[FULL('c_hang2', ja=1)], zoom=1.12, foco=[560, 380], big='THAT IS THE SESSION', bigy=1, c=1)),
])

B('decadas', fonte='Fröhlich et al., 2021 · Physical Therapy in Sport', falas=[
 F("Now the slow part. The tendons and the pulleys.", **N(big='2 · THE SLOW PART', c=1)),
 F("The Swiss team had first scanned these same climbers ten years earlier.", **N(obj=[dict(t='cartao', tit='FRÖHLICH ET AL. · 2021', l=['same 31 climbers, scanned again', '10 years after the first scan'])])),
 F("Back then, they already had thicker finger tendons and pulleys than non-climbers.", **N(big='10 YEARS AGO:', sub='already THICKER', c=1)),
 F("Ten years later, every one of the thirty one came back.", **N(num=dict(ate=31, suf='/31', rot='came back · 100% follow-up'))),
 F("The tendons and pulleys had grown even thicker over the decade.", **N(arte=[FULL('c_mao', ja=1, pulso=[0.45, 0.45, 240])], imp=1, zoom=1.12, big='EVEN THICKER', bigy=1, c=1)),
 F("And compared with fifteen non-climbers of the same age, the difference was still clear.", **N(cart=dict(it=[['NON-CLIMBERS', '15 men · same age', 'THINNER', 'mau'], ['CLIMBERS', '31 men · ~48', 'THICKER', 'bom']]))),
 F("Think about what that means.", **N(arte=[A('h_sentado', 960, 700, 1000)], big='THINK ABOUT IT', bigy=1, c=1)),
 F("In their late thirties and forties, when most people's hands are only losing ground, these men's hands were still adapting.", **N(arte=[FULL('c_leve', ja=1, pulso=[0.28, 0.33, 130])], zoom=1.08, foco=[600, 420], big='STILL ADAPTING', bigy=1, c=1)),
 F("One caution.", **N(big='ONE CAUTION', c=1, aviso=1)),
 F("A follow-up paper on elite climbers like these also found early signs of wear in their finger joints, often without any pain.", **N(arte=[A('r_dor', 520, 760)], big='JOINT WEAR', sub='often with NO PAIN')),
 F("Load builds tissue. Too much, for decades, also costs something.", **N(cart=dict(it=[['LOAD', 'builds tissue', 'BUILDS', 'bom'], ['TOO MUCH', 'for decades', 'COSTS', 'mau']]))),
])

B('ripa', falas=[
 F("Here's why that thin edge destroys gym guys.", **N(arte=[FULL('c_hang', ja=1, treme=1)], zoom=1.14, foco=[1180, 460], big='THE THIN EDGE', bigy=1, c=1)),
 F("On a pull up bar, you wrap your whole hand around it. The bar sits in your palm. Your fingers barely work.", **N(cart=dict(it=[['BAR', 'sits in your palm', 'EASY', 'bom'], ['THIN EDGE', '?', '', 'mau']]))),
 F("On a thin edge, there's no palm. Only the last part of each finger touches anything.", **N(cart=dict(it=[['BAR', 'sits in your palm', 'EASY', 'bom'], ['THIN EDGE', 'fingertips only', 'BRUTAL', 'mau']]))),
 F("Now the tendons have to pull around a tight bend at the knuckle, and the pulleys take a huge amount of that force to keep the tendons against the bone.", **N(arte=[FULL('c_mao', ja=1, pulso=[0.38, 0.45, 160], treme=1)], zoom=1.22, foco=[760, 460], big='THE TIGHT BEND', bigy=1, c=1)),
 F("So a thin edge doesn't test your forearm muscles first. It tests the cables and the rings.", **N(big='CABLES + RINGS', sub='not the FOREARM first', c=1)),
 F("Which is exactly the tissue the Swiss scans found thicker in climbers.", **N(arte=[FULL('c_mao', ja=1, pulso=[0.45, 0.45, 220])], zoom=1.1, big='THE SAME TISSUE', bigy=1, c=1)),
 F("They've been loading that tight bend thousands of times a year, for decades.", **N(obj=[dict(t='calend', x=1350, rot=['YEAR 1', 'YEAR 30'])], arte=[A('h_cruz', 520, 920)])),
 F("And outside a climbing gym, that's the grip you actually use.", **N(big='REAL LIFE GRIP', c=1)),
 F("Carrying a box by the edges. Holding a heavy pan. Catching yourself on a railing.", **N(lista=dict(it=['a BOX by the edges', 'a heavy PAN', 'a RAILING'], auto=1))),
 F("Fingertips, not palms.", p=0.2, **N(big='FINGERTIPS', sub='not PALMS', c=1, imp=1)),
])

B('so_escalar', fonte='Gilmore, Klimek, Abrahamsson & Baar, 2024 · Sports Medicine – Open', falas=[
 F("So the obvious move: just go climbing.", **N(arte=[A('r_lado', 520, 900)], big='JUST CLIMB?')),
 F("Here's where it gets interesting.", **N(big='HERE IT GETS WEIRD', c=1)),
 F("In 2024, researchers looked at the training logs of over five hundred climbers who used a finger training app and tested their strength twice, four to sixteen weeks apart.", **N(obj=[dict(t='cartao', tit='GILMORE ET AL. · 2024', l=['526 climbers · finger training app logs', 'strength tested twice · 4 to 16 weeks apart'])])),
 F("The climbers who only climbed: no change in finger strength. Basically zero.", **N(num=dict(ate=0, suf='%', rot='change · climbing only'))),
 F("Climbing alone, over a few months, didn't make strong climbers' fingers stronger.", **N(arte=[A('r_choque', 960, 600, 820)], zoom=1.06, big='CLIMBING ALONE: ~0', bigy=1, c=1)),
 F("Which means the unfair strength isn't coming from the climbing you see.", **N(big='NOT THE CLIMBING', sub='you SEE', c=1)),
 F("It comes from two things. Years of loading. And the specific holds they do on the side.", **N(lista=dict(it=['YEARS of loading', 'SPECIFIC holds on the side'], auto=1, ok=1))),
])

B('quarenta', falas=[
 F("Now, why should you care if you'll never climb anything?", **N(arte=[A('h_sentado', 960, 700, 1000)], big='NEVER CLIMB?', bigy=1, c=1)),
 F("Because your fingers lose ground quietly.", **N(big='QUIETLY', sub='your fingers LOSE GROUND', c=1)),
 F("You stop carrying heavy things by hand. You use the cart, the strap, the machine.", **N(lista=dict(it=['the CART', 'the STRAP', 'the MACHINE'], auto=1, lado=1, x=1), arte=[A('r_flex', 520, 820)])),
 F("Your forearms still get some work. The tendons and pulleys in your fingers get almost none.", **N(cart=dict(it=[['FOREARMS', 'still some work', 'SOME', 'bom'], ['FINGER TISSUE', 'tendons + pulleys', 'ALMOST NONE', 'mau']]))),
 F("And unlike your biceps, you'll never see that happen in a mirror.", **N(arte=[A('r_espelho', 520, 960, fade=1)], big='NOT IN THE MIRROR')),
 F("You notice it the day a heavy box slips, or your elbow starts aching every time you grab something.", **N(arte=[A('r_dor', 520, 760)], big='THE BOX SLIPS', sub='the ELBOW aches')),
 F("The climbers show the other path.", **N(arte=[FULL('c_leve', ja=1)], zoom=1.04, big='THE OTHER PATH', bigy=1, c=1)),
 F("Keep loading the fingertips, and the tissue keeps adapting, even near fifty.", **N(arte=[FULL('c_mao', ja=1, pulso=[0.45, 0.45, 200])], zoom=1.08, big='EVEN NEAR 50', bigy=1, c=1)),
 F("That's not talent. That's a habit you can copy.", p=0.2, **N(big='NOT TALENT', sub='a HABIT you can copy', c=1)),
])

B('virada', fonte='Gilmore, Klimek, Abrahamsson & Baar, 2024 · Sports Medicine – Open', falas=[
 F("Here's the twist.", **N(big='THE TWIST', c=1, imp=1)),
 F("The same study compared two finger programs.", **N(big='2 PROGRAMS', c=1)),
 F("One was the classic: hanging from a small edge with nearly the heaviest load you can hold, ten seconds at a time.", **N(cart=dict(it=[['MAX HANGS', '85–95% · 10 s', 'HEAVY', 'mau'], ['?', '', '', 'bom']]), arte=None)),
 F("The other looked almost too easy.", **N(arte=[FULL('c_leve', ja=1)], zoom=1.04, big='ALMOST TOO EASY', bigy=1, c=1)),
 F("Feet on the floor. Only a small strain in the forearms. Ten second holds, twenty seconds of rest, about ten minutes, several days a week.", **N(arte=[FULL('c_leve', ja=1, pulso=[0.28, 0.33, 130])], zoom=1.12, foco=[640, 440], big='FEET DOWN · 10 ON / 20 OFF', bigy=1, c=1)),
 F("The heavy program gained about three percent.", **N(barras=dict(it=[['MAX HANGS', 3.2, 'cinza']], un='%'))),
 F("The easy one, about two and a half. Statistically, no real difference.", **N(barras=dict(it=[['MAX HANGS', 3.2, 'cinza'], ['EASY HOLDS', 2.5, 'ambar']], un='%'))),
 F("And the climbers who did both gained almost six. The effects added up.", **N(barras=dict(it=[['MAX HANGS', 3.2, 'cinza'], ['EASY HOLDS', 2.5, 'ambar'], ['BOTH', 5.8, 'verm']], un='%', nota='+5.8%'))),
 F("A few percent sounds small. For people who are already that strong, in a few weeks, it isn't.", **N(big='SMALL?', sub='not for people that STRONG', c=1)),
 F("And the low load version is something a forty five year old with cranky elbows can do every day.", **N(arte=[FULL('c_leve', ja=1)], zoom=1.08, big='EVERY DAY · AT 45', bigy=1, c=1)),
 F("Think about why that matters.", **N(big='WHY IT MATTERS', c=1)),
 F("The heavy version is hard to recover from, so most people can only do it once or twice a week.", **N(cart=dict(it=[['HEAVY', 'hard to recover', '1–2x A WEEK', 'mau'], ['LIGHT', 'easy to recover', 'ALMOST DAILY', 'bom']]))),
 F("The light version you can do almost daily, for years, without wrecking your fingers.", **N(arte=[FULL('c_leve', ja=1, pulso=[0.28, 0.33, 150])], zoom=1.06, big='DAILY · FOR YEARS', bigy=1, c=1)),
 F("And years is exactly what the Swiss scans say it takes.", **N(arte=[FULL('c_mao', ja=1, pulso=[0.45, 0.45, 220])], zoom=1.1, big='YEARS', bigy=1, c=1)),
 F("One honest note. This was app data, not a controlled trial. People chose their own programs and reported their own numbers.", **N(big='HONEST NOTE', sub='APP DATA · not a controlled trial', c=1, aviso=1)),
 F("But it points the same way as the Swiss scans. Frequent, long, sub-maximal tension on the fingers, kept up for years.", **N(lista=dict(it=['FREQUENT', 'LONG holds', 'SUB-MAXIMAL', 'for YEARS'], auto=1, ok=1))),
])

B('protocolo', falas=[
 F("So here's how to steal it.", **N(arte=[A('h_aponta', 520, 940)], big='HOW TO STEAL IT')),
 F("One. Get an edge. A sturdy door frame ledge, a thick book shelf, or a hangboard.", **N(big='1 · GET AN EDGE', sub='door ledge · SHELF · hangboard', c=1)),
 F("Two. Feet on the floor. Hold the edge with your fingertips and lean back until you feel only a small strain. Ten seconds on, twenty off, for about ten minutes.", **N(arte=[FULL('c_leve', ja=1, pulso=[0.28, 0.33, 140])], zoom=1.1, foco=[640, 460], big='2 · 10 ON · 20 OFF · 10 MIN', bigy=1, c=1)),
 F("Three. Do it most days. It's supposed to feel easy.", **N(big='3 · MOST DAYS', sub='it SHOULD feel easy', c=1)),
 F("Four. Once a week, test yourself with a real hang on the same edge, and see if the number moves.", **N(arte=[A('h_barra', 520, 940)], anel=dict(seg=20, txt='WEEKLY TEST · same EDGE'))),
 F("Five. Change the grip. Open hand some days, half closed others, and pinch a thick book between your thumb and fingers.", **N(lista=dict(it=['OPEN hand', 'HALF closed', 'PINCH a book'], auto=1))),
 F("Different grips load different parts of the tendons and pulleys.", **N(arte=[FULL('c_mao', ja=1, pulso=[0.5, 0.5, 200])], zoom=1.06, big='DIFFERENT GRIPS', bigy=1, c=1)),
 F("And then the part nobody wants to hear. Keep doing it for years.", **N(obj=[dict(t='calend', x=1350, rot=['YEAR 1', 'YEAR 10'])], arte=[A('h_cruz', 520, 920)])),
 F("The climbers in that Swiss study didn't get those hands in a twelve week program. They got them from a habit they never stopped.", **N(big='NOT 12 WEEKS', sub='a habit they NEVER STOPPED', c=1)),
 F("And if a finger hurts on the inside, near the base, stop. Pulley injuries are the classic climbing injury. Back off for a while before you load it again.", **N(big='PAIN AT THE BASE?', sub='STOP · back off', c=1, aviso=1)),
])

B('final', falas=[
 F("Want to know where your fingers are?", **N(arte=[A('h_aponta', 960, 960)], zoom=1.06, foco=[960, 400], big='YOUR FINGERS?', bigy=1, c=1)),
 F("Hang from a door frame ledge with just your fingertips, feet off the floor, and time it.", **N(arte=[A('h_barra', 520, 940)], anel=dict(seg=30, txt='FINGERTIPS · feet OFF · time it'))),
 F("Comment your age and your time.", **N(arte=[A('h_barra', 520, 940)], anel=dict(seg=30, txt='comment AGE + TIME'))),
 F("Climbers don't have magic hands. They have decades of tension.", **N(arte=[FULL('c_mao', ja=1, pulso=[0.45, 0.45, 240])], zoom=1.12, big='DECADES OF TENSION', bigy=1, c=1)),
 F("If you want strength that's still growing when everyone else's is fading, subscribe. That's the only kind we talk about here.", p=0.6, **N(arte=[FULL('c_hang2', ja=1, pulso=[0.2, 0.25, 160])], zoom=1.1, foco=[560, 420], big='STILL GROWING', bigy=1, c=1, obj=[dict(t='inscrever')])),
])

os.makedirs('public/snb/v10', exist_ok=True)
json.dump(R, open('public/snb/v10/roteiro.json', 'w'), indent=1, ensure_ascii=False)
print(len(R), 'blocos', sum(len(b['falas']) for b in R), 'falas', sum(len(f['txt'].split()) for b in R for f in b['falas']), 'palavras')
