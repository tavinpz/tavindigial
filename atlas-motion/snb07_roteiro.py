# Gera public/snb/v07/roteiro.json do Strong Not Big #07 (tendões / bomba nuclear). Roteiro aprovado pelo Tavin em 28/11 (doc 86).
# Novidade do #07: arte desenhada (Gemini, recortes em public/snb/v07/a) pela chave `arte` do Video.tsx, com quadros-chave (seq)
# nos momentos de ação. Resto igual ao canal: big/sub, cartões de estudo, barras, câmera (zoom/foco), imp (tremida + flash).
import json, os
def F(txt, p=0, **v): return {'txt': txt, 'p': p, 'v': v}
LIMPA = dict(icone=None, big=None, sub=None, num=None, lista=None, cart=None, rank=None, barras=None, anel=None, brilho=None, figs=None, mao=None,
             aviso=None, bigy=None, c=None, obj=None, face=None, zoom=None, foco=None, arte=None)
def N(**v): return {**LIMPA, **v}
def A(s, x=520, h=860, base=1040, **o): return dict(s=s, x=x, h=h, base=base, **o)
SUP = ['r_wsup1', 'r_wsup2', 'r_wsup3']
R = []
def B(cena, falas, fonte=None): R.append({'cena': cena, 'et': None, 'fonte': fonte, 'falas': falas})

# ---------------- 0:00 gancho: paga o título no 1º segundo ----------------
B('gancho', falas=[
 F("His chest muscle was built last year.", **N(arte=[dict(seq=SUP[:2], fps=1.2, x=960, h=1080, base=1080, ja=1)], zoom=1.04, foco=[960, 420])),
 F("But if his tendons are like the ones scientists dated with nuclear bombs,", **N(arte=[dict(s='r_wsup2', x=960, h=1080, base=1080, ja=1, treme=1)], zoom=1.12, foco=[900, 380])),
 F("their core was built when he was seventeen.", **N(arte=[dict(s='r_wsup3', x=960, h=1080, base=1080, ja=1, pulso=[0.41, 0.56, 200])], imp=1, zoom=1.18, foco=[960, 420], big='TENDON: AGE 17', bigy=1, c=1)),
 F("And it never got the memo.", **N(arte=[A('r_choque', 960, 600, 820)], zoom=1.06, big='MUSCLE: 1 YEAR OLD', bigy=1, c=1)),
 F("Scientists proved this with radiation from nuclear bombs.", **N(obj=[dict(t='curva14c')])),
 F("And it explains why the biggest guys in your gym are the ones walking around with torn tendons.", **N(arte=[A('r_tipoia', 520, 900, fade=1)], big='THE BIG GUYS', sub='are the ones TEARING')),
])

# ---------------- 0:20 os 4 Ps ----------------
B('promessa', falas=[
 F("In the next ten minutes, I'll show you the study that used Cold War bomb tests to date human tendons,", **N(arte=[A('r_cruz', 1420, 760), A('h_cruz', 480, 900)], big='BOMBS', sub='dated your TENDONS', bigy=1, c=1)),
 F("the numbers on who actually tears them,", **N(arte=[A('r_dor', 520, 760)], big='WHO TEARS', sub='the real NUMBERS')),
 F("and the slow, boring way to make your tendons catch up with your muscles.", **N(arte=[A('h_parede', 520, 860, pulso=[0.55, 0.62, 140])], big='THE BORING FIX', sub='that ACTUALLY works')),
 F("Every study is on screen and in the description.", **N(obj=[dict(t='cartao', tit='6 STUDIES', l=['FASEB J 2013 · Am J Sports Med 2015', 'Br J Sports Med 2015 · and 3 more'])])),
 F("If you have ever felt strong in the gym but your elbows or knees did not agree, this one is about you.", **N(arte=[A('h_aponta', 960, 960)], zoom=1.08, foco=[960, 400], big='THIS IS YOU', bigy=1, c=1)),
])

# ---------------- 0:45 bloco 1: o estalo ----------------
B('estalo', fonte='Stefanou et al., 2023 · BMC Musculoskeletal Disorders', falas=[
 F("Here is where it usually happens.", **N(arte=[A('r_supino', 560, 640, 900)], big='THE BENCH', sub='bottom of the REP')),
 F("The bottom of a heavy bench press.", **N(bigy=1, c=1, arte=[dict(s='r_wsup2', x=960, h=1000, base=1040)], zoom=1.05, foco=[560, 500])),
 F("The bar is lowest, the chest is stretched, and the muscle is pushing back while it is still being pulled apart.", p=0.2, **N(bigy=1, c=1, arte=[dict(s='r_wsup2', x=960, h=1000, base=1040, treme=1, pulso=[0.48, 0.42, 120])], big='STRETCHED', sub='and PUSHING at once')),
 F("Doctors in Greece published six of these cases in 2023. Six bodybuilders.", **N(obj=[dict(t='cartao', tit='STEFANOU ET AL. · 2023', l=['6 bodybuilders · torn chest tendon', 'all 6: right where it meets the arm bone'])])),
 F("All six tore the tendon right where it attaches to the arm bone.", **N(bigy=1, c=1, arte=[dict(s='r_wsup3', x=960, h=1000, base=1040, pulso=[0.41, 0.56, 170])], imp=1, big='6 OUT OF 6', sub='the TENDON, not the muscle')),
 F("And they note this injury is becoming more common, mostly because more people are lifting heavy.", **N(big='MORE COMMON', sub='more people lifting HEAVY', c=1)),
 F("Every one of them needed surgery. Anchors screwed into the bone to hold the tendon back in place.", **N(arte=[A('r_tipoia', 520, 900, fade=1)], big='SURGERY', sub='anchors in the BONE')),
 F("On average, it took them more than five months to get back to full training.", **N(num=dict(ate=5, suf='+', rot='months to get back to full training'))),
 F("Five months. For one rep.", p=0.3, **N(arte=[A('r_choque', 960, 600, 820)], zoom=1.1, big='FOR ONE REP', bigy=1, c=1)),
 F("And here is the strange part.", **N(arte=[A('h_frente', 520, 900)], big='THE STRANGE PART')),
 F("These were not weak men. Their muscles were huge. Their muscles did not fail.", **N(arte=[A('r_flex', 520, 780)], big='MUSCLE: FINE')),
 F("The muscle was strong enough to lift the bar.", **N(bigy=1, c=1, arte=[dict(s='r_wsup1', x=960, h=1000, base=1040)], big='STRONG ENOUGH')),
 F("The thing that broke was the cable connecting that muscle to the bone.", **N(arte=[A('r_corrente', 520, 960, fade=1, pulso=[0.2, 0.86, 120])], imp=1, big='THE CABLE BROKE', sub='muscle → TENDON → bone')),
 F("So why the tendon? Why not the muscle?", **N(arte=[A('h_sentado', 960, 700, 1000)], big='WHY THE TENDON?', bigy=1, c=1)),
 F("Because the muscle and the tendon are not the same age.", p=0.3, **N(big='NOT THE SAME AGE', c=1, zoom=1.06)),
])

# ---------------- 1:50 bloco 2: as bombas ----------------
B('bombas', fonte='Heinemeier et al., 2013 · FASEB Journal', falas=[
 F("Between 1955 and 1963, countries tested nuclear bombs above ground.", **N(obj=[dict(t='curva14c')])),
 F("Those tests nearly doubled the amount of a rare kind of carbon, carbon fourteen, in the air.", **N(obj=[dict(t='curva14c')], big=None)),
 F("Plants absorbed it. Animals ate the plants. People ate both.", **N(lista=dict(it=['PLANTS absorb it', 'ANIMALS eat plants', 'YOU eat both'], auto=1, ok=1))),
 F("So every tissue your body built in those years got a little time stamp.", **N(arte=[A('h_frente', 520, 920, pulso=[0.5, 0.5, 220], cor='#E3311D')], big='A TIME STAMP', sub='in every TISSUE')),
 F("In 2013, a team in Denmark used that time stamp on human Achilles tendons.", **N(obj=[dict(t='cartao', tit='HEINEMEIER ET AL. · 2013', l=['28 Achilles tendon samples', 'dated with nuclear bomb carbon-14'])])),
 F("They expected to find tissue that had been replaced over the years.", **N(arte=[A('h_pontas', 520, 940, pulso=[0.5, 0.86, 120])], big='EXPECTED:', sub='tissue REPLACED over the years')),
 F("They found the opposite.", p=0.2, **N(big='THE OPPOSITE', c=1, imp=1)),
 F("The core of the tendon carried the carbon level from when the person was young.", **N(obj=[dict(t='curva14c', selo=1968, rot='TENDON CORE')])),
 F("Roughly the first seventeen years of life.", **N(num=dict(ate=17, suf='', rot='years old · when the core was built'))),
 F("In other words, the core of your Achilles tendon is basically the same tissue you had as a teenager.", **N(arte=[A('h_teen', 560, 900, pulso=[0.5, 0.86, 110]), A('h_frente', 1420, 900)], big='SAME TISSUE', sub='since you were A TEEN', bigy=1, c=1)),
 F("Muscle was different. Muscle samples showed continuous renewal.", **N(arte=[A('r_flex2', 520, 820)], big='MUSCLE', sub='RENEWED all the time')),
 F("Your muscle keeps rebuilding itself. The tendon core does not.", **N(cart=dict(it=[['MUSCLE', 'rebuilds constantly', 'RENEWED', 'bom'], ['TENDON CORE', 'built by ~17', 'NOT RENEWED', 'mau']]))),
 F("Think about what that means.", **N(arte=[A('h_sentado', 960, 700, 1000)], zoom=1.06, big='THINK ABOUT IT', bigy=1, c=1)),
 F("Your tendon core is laid down while you are growing taller.", **N(arte=[A('h_teen', 520, 880)], big='BUILT WHILE', sub='you GROW TALLER')),
 F("Once you stop growing, it is basically finished.", **N(arte=[A('h_frente', 520, 920)], big='THEN: FINISHED')),
 F("Everything you add later, all the muscle, all the strength, has to pull on a cable you built as a kid.", **N(arte=[A('r_corrente', 520, 960, fade=1, pulso=[0.2, 0.86, 120])], big='A CABLE', sub='you built AS A KID')),
 F("That is also why the researchers think tendon injuries heal so slowly.", **N(arte=[A('r_tipoia', 520, 900, fade=1)], big='HEALS SLOWLY')),
 F("There is almost no renewal going on in there to begin with.", **N(big='ALMOST NO RENEWAL', c=1)),
 F("So picture the guy in the gym with two years of serious muscle growth.", **N(arte=[A('r_espelho', 520, 960, fade=1)], big='2 YEARS', sub='of serious MUSCLE')),
 F("Thirty years old. Bigger than he has ever been.", **N(arte=[A('r_flex', 960, 760, 1000)], zoom=1.06, big='30 · BIGGEST EVER', bigy=1, c=1)),
 F("Pulling with that body on tendons whose core he built in high school.", p=0.3, **N(arte=[A('r_corrente', 520, 960, fade=1, pulso=[0.2, 0.86, 140], treme=1)], imp=1, big='HIGH SCHOOL', sub='TENDONS')),
])

# ---------------- 3:20 bloco 3: a diferença de velocidade ----------------
B('velocidade', fonte='Mersmann et al., 2017 · Frontiers in Physiology', falas=[
 F("That would be fine if muscles and tendons grew at the same speed.", **N(big='SAME SPEED?', c=1)),
 F("They don't.", **N(big="THEY DON'T", c=1, imp=1)),
 F("When you start lifting, your strength jumps in weeks.", **N(cart=dict(it=[['STRENGTH', 'when you start lifting', 'WEEKS', 'bom'], ['TENDON', 'adapts too, but slower', 'MONTHS', 'mau'], ]))),
 F("Part of that is your nervous system, part is muscle growth."),
 F("Tendons can get stronger too, but their adaptation is much slower.", **N(arte=[A('h_pontas', 520, 940, pulso=[0.5, 0.86, 120])], big='TENDONS', sub='adapt MUCH SLOWER')),
 F("Researchers call it an imbalance.", **N(obj=[dict(t='cartao', tit='MERSMANN ET AL. · 2017', l=['muscle and tendon adapt on different time scales', 'the gap = higher tendon strain'])])),
 F("For a while, your muscle can pull harder than your tendon is ready for.", **N(arte=[A('r_corrente', 520, 960, fade=1, pulso=[0.2, 0.86, 120], treme=1)], big='MUSCLE > TENDON', sub='for a WHILE')),
 F("The same review looked at teenage athletes.", **N(arte=[A('h_teen', 520, 880)], big='TEEN ATHLETES')),
 F("During growth spurts, their muscles get stronger fast and their tendons fall behind.", **N(arte=[A('h_teen', 520, 880, pulso=[0.5, 0.75, 140])], big='GROWTH SPURT', sub='tendons FALL BEHIND')),
 F("And that is exactly when tendon pain shows up most in youth sports.", **N(big='THAT IS WHEN', sub='tendon PAIN shows up', c=1)),
 F("Most adults never notice the gap. They get a sore elbow, a cranky knee, and they keep training.", **N(arte=[A('r_dor', 520, 760)], lista=dict(it=['sore ELBOW', 'cranky KNEE', 'keep TRAINING'], auto=1, lado=1, x=1))),
 F("But now imagine you speed up only one side of that race.", p=0.3, **N(arte=[A('r_espelho', 520, 960, fade=1)], big='SPEED UP', sub='only ONE SIDE')),
])

# ---------------- 4:40 bloco 4: esteroides ----------------
B('atalho', fonte='Kanayama et al., 2015 · American Journal of Sports Medicine', falas=[
 F("That is exactly what steroids do.", **N(arte=[dict(seq=['r_lado', 'r_flex2', 'r_flex'], fps=3, x=520, h=820, base=1020)], big='STEROIDS')),
 F("They make muscle grow far faster than normal.", **N(arte=[A('r_flex', 520, 820)], big='FASTER MUSCLE')),
 F("And researchers wanted to know what happens to the tendons attached to it.", **N(big='AND THE TENDONS?', c=1)),
 F("They interviewed 142 experienced bodybuilders.", **N(obj=[dict(t='cartao', tit='KANAYAMA ET AL. · 2015', l=['142 experienced male bodybuilders · age 35-55', '88 used steroids 2+ years · 54 never did'])])),
 F("88 had used steroids for at least two years. 54 never had."),
 F("Among the users, 22 percent had ruptured at least one tendon in their life.", **N(barras=dict(it=[['STEROID USERS', 22, 'verm']], un='%'))),
 F("Among the non users, 6 percent.", **N(barras=dict(it=[['STEROID USERS', 22, 'verm'], ['NATURAL', 6, 'cinza']], un='%'))),
 F("After the researchers adjusted for time, the risk of a first rupture was about nine times higher.", **N(num=dict(ate=9, suf='x', rot='risk of a first tendon rupture'), imp=1)),
 F("Some men had torn more than one.", **N(arte=[A('r_tipoia', 520, 900, fade=1)], big='MORE THAN ONE')),
 F("The muscle got a shortcut.", **N(arte=[A('r_flex', 520, 820)], big='MUSCLE:', sub='a SHORTCUT')),
 F("The tendon did not.", p=0.3, **N(arte=[A('r_corrente', 520, 960, fade=1, pulso=[0.2, 0.86, 140])], imp=1, big='TENDON:', sub='NO shortcut')),
 F("Now, before you relax because you have never touched steroids.", **N(arte=[A('h_aponta', 960, 960)], zoom=1.08, foco=[960, 380], big='NATURAL?', bigy=1, c=1)),
 F("Go back to those six torn chests from Greece.", **N(bigy=1, c=1, arte=[dict(s='r_wsup3', x=960, h=1000, base=1040, pulso=[0.41, 0.56, 140])], big='THE 6 FROM GREECE')),
 F("At least two of those men had never used them.", **N(big='2 OF 6', sub='NEVER used steroids', c=1)),
 F("And in the American study, six percent of the natural bodybuilders still tore a tendon at some point.", **N(barras=dict(it=[['STEROID USERS', 22, 'verm'], ['NATURAL', 6, 'cinza']], un='%', nota='STILL 6%'))),
 F("Steroids make the gap bigger. They do not create it.", **N(big='BIGGER GAP', sub='not a NEW one', c=1)),
 F("Anyone who adds muscle faster than their tendons can follow is playing the same game, just with better odds.", **N(arte=[A('r_espelho', 520, 960, fade=1)], big='SAME GAME', sub='better ODDS')),
 F("The fastest way to lose that game is to train only for the mirror.", **N(arte=[A('r_espelho', 520, 960, fade=1)], zoom=1.06, big='ONLY FOR', sub='the MIRROR')),
 F("Big pump, fast reps, chasing the next plate every week.", p=0.3, **N(lista=dict(it=['big PUMP', 'fast REPS', 'next PLATE every week'], auto=1, x=1))),
])

# ---------------- 5:50 pedido de inscrição dentro da história + pergunta nova ----------------
B('canal', falas=[
 F("This whole channel is about strength that does not show up in the mirror.", **N(arte=[A('h_cruz', 520, 920)], big='STRONG NOT BIG')),
 F("Grip. Tendons. The stuff that keeps old farmers strong at seventy.", **N(lista=dict(it=['GRIP', 'TENDONS', 'farmer STRENGTH at 70'], auto=1, ok=1))),
 F("If that is the kind of strong you want, subscribing is how you get the next one.", **N(obj=[dict(t='inscrever')])),
 F("So if the core of your tendon is frozen at seventeen…", **N(arte=[A('h_sentado', 960, 700, 1000)], big='FROZEN AT 17?', bigy=1, c=1)),
 F("is there anything you can actually do?"),
 F("Or are you just stuck with what you built as a kid?", p=0.4, **N(arte=[A('h_teen', 960, 880, 1020)], zoom=1.06, big='STUCK?', bigy=1, c=1)),
])

# ---------------- 6:10 bloco 5: a virada ----------------
B('virada', fonte='Bohm, Mersmann & Arampatzis, 2015 · Sports Medicine Open', falas=[
 F("Here is the part most people miss.", **N(arte=[A('h_frente', 520, 920, pulso=[0.5, 0.86, 120])], big='THE PART', sub='most people MISS')),
 F("The core does not get replaced. But the tendon is not dead.", **N(big='NOT DEAD', c=1, imp=1)),
 F("A big review pulled together 27 studies on healthy adults.", **N(obj=[dict(t='cartao', tit='BOHM ET AL. · 2015', l=['27 studies · 37 programs · 264 adults', 'tendon stiffness up with training'])])),
 F("Tendons did get stiffer and stronger with training.", **N(arte=[A('h_pontas', 520, 940, pulso=[0.5, 0.86, 130])], big='STIFFER', sub='and STRONGER')),
 F("The material itself changed, not just the size.", **N(big='THE MATERIAL', sub='changed, not just SIZE', c=1)),
 F("Stiffer sounds bad, but for a tendon it is good.", **N(big='STIFF = GOOD', c=1)),
 F("A stiffer tendon stretches less under the same load.", **N(cart=dict(it=[['SOFT TENDON', 'same load', 'STRETCHES MORE', 'mau'], ['STIFF TENDON', 'same load', 'STRETCHES LESS', 'bom']]))),
 F("Less stretch means it is further away from the point where it fails.", **N(big='FURTHER FROM', sub='the BREAKING point', c=1)),
 F("So even if the core is old, the tendon can still be upgraded.", **N(arte=[A('h_cruz', 520, 920, pulso=[0.5, 0.86, 120])], big='UPGRADE', sub='even with an OLD core')),
 F("But one factor mattered more than everything else.", **N(big='ONE FACTOR', c=1)),
 F("How hard the tendon was loaded.", **N(big='HOW HARD', sub='the tendon is LOADED', c=1, imp=1)),
 F("Light, fast reps barely moved the needle.", **N(big='LIGHT + FAST', sub='barely MOVED IT', c=1)),
 F("High loads, held long enough, did.", **N(arte=[A('h_barra', 520, 960)], big='HEAVY + HELD', sub='THIS works')),
 F("And it took time. The authors recommend more than twelve weeks.", **N(obj=[dict(t='calend', x=1350, rot=['WEEK 1', 'WEEK 12'])], arte=[A('h_parede', 520, 860)])),
 F("That is the opposite of what the mirror rewards.", **N(arte=[A('r_espelho', 520, 960, fade=1)], big='THE MIRROR', sub='rewards the OPPOSITE')),
 F("The mirror rewards pump. Tendons reward patience.", p=0.4, **N(cart=dict(it=[['MIRROR', 'fast reps · pump', 'PUMP', 'mau'], ['TENDONS', 'heavy · slow · months', 'PATIENCE', 'bom']]))),
])

# ---------------- 7:30 bloco 6: o que fazer ----------------
B('fazer', fonte='Rio et al., 2015 · British Journal of Sports Medicine', falas=[
 F("So what does that look like in real life?", **N(big='IN REAL LIFE', c=1)),
 F("One. Heavy holds.", **N(arte=[A('h_barra', 520, 960)], big='1 · HEAVY HOLDS')),
 F("Instead of only bouncing reps, add slow reps and holds where the tendon stays under heavy tension for a few seconds.", **N(arte=[A('h_supino', 560, 640, 900, pulso=[0.42, 0.35, 150])], big='SLOW', sub='and HOLD')),
 F("In a 2015 study on athletes with knee tendon pain, holding a heavy contraction for 45 seconds, five times,", **N(obj=[dict(t='cartao', tit='RIO ET AL. · 2015', l=['6 athletes with knee tendon pain', '5 holds × 45 seconds'])])),
 F("cut their pain from about seven out of ten to almost zero, and the relief lasted at least 45 minutes.", **N(barras=dict(it=[['PAIN BEFORE', 7, 'verm'], ['PAIN AFTER', 0.2, 'verde']], un='/10'))),
 F("That was a small study and it measured pain, not tendon growth. But it shows how tendons respond to holds.", **N(big='SMALL STUDY', sub='PAIN, not growth', c=1)),
 F("Wall sits for your knees.", **N(arte=[A('h_parede', 520, 860, pulso=[0.55, 0.62, 140])], big='WALL SIT', sub='KNEES')),
 F("Dead hangs for your elbows and grip.", **N(arte=[A('h_barra', 520, 960)], big='DEAD HANG', sub='ELBOWS + GRIP')),
 F("Calf raises held at the top for your Achilles.", **N(arte=[A('h_pontas', 520, 940, pulso=[0.5, 0.86, 120])], big='CALF HOLD', sub='ACHILLES')),
 F("Hard enough that the last ten seconds are a real fight.", **N(arte=[A('h_parede', 520, 860, treme=1)], big='LAST 10 SECONDS', sub='a real FIGHT')),
 F("Two. Add weight slower than your muscles want to.", **N(big='2 · ADD WEIGHT SLOWER', c=1)),
 F("Your muscles feel ready before your tendons are.", **N(arte=[A('r_flex2', 520, 820)], big='MUSCLE: READY', sub='TENDON: not yet')),
 F("Three. Give it months, not weeks.", **N(obj=[dict(t='calend', x=1350, rot=['WEEK 1', 'MONTH 3'])], big=None, arte=[A('h_cruz', 520, 920)])),
 F("Twelve weeks is the minimum the research points to.", **N(num=dict(ate=12, suf='+', rot='weeks · the minimum the research points to'))),
 F("Four. Pain that comes back in the same spot is a signal, not a challenge.", **N(arte=[A('r_dor', 520, 760)], big='4 · PAIN = SIGNAL')),
 F("If a tendon hurts for weeks, talk to a physio or a doctor before you push through it.", **N(big='TALK TO A PHYSIO', sub='before you PUSH THROUGH', c=1, aviso=1)),
])

# ---------------- 8:50 teste ----------------
B('teste', falas=[
 F("Want to know where your tendons are right now?", **N(arte=[A('h_aponta', 960, 960)], zoom=1.06, foco=[960, 400], big='YOUR TENDONS?', bigy=1, c=1)),
 F("Try a wall sit. Back flat on the wall, knees at ninety degrees.", **N(arte=[A('h_parede', 520, 860, pulso=[0.55, 0.62, 140])], big='WALL SIT', sub='back flat · KNEES AT 90')),
 F("Hold it as long as you can.", **N(arte=[A('h_parede', 520, 860)], anel=dict(seg=60, txt='HOLD · time it'))),
 F("Comment your age and your time.", **N(arte=[A('h_parede', 520, 860)], anel=dict(seg=60, txt='comment AGE + TIME'))),
 F("I'll read them, and I'll use them for a future video.", p=0.3),
])

# ---------------- 9:30 final: o gancho volta ----------------
B('final', falas=[
 F("Same muscle. Same tendons he had at seventeen.", **N(arte=[A('h_supino', 960, 760, 960, pulso=[0.42, 0.35, 150])], zoom=1.05, big='SLOW · CONTROLLED', bigy=1, c=1)),
 F("The difference is he trained like he knew it.", **N(arte=[A('h_rosto', 960, 760, 1000)], zoom=1.08)),
 F("Muscles are what you show.", **N(arte=[A('r_espelho', 520, 960, fade=1)], big='MUSCLES:', sub='what you SHOW')),
 F("Tendons are what you keep.", p=0.5, **N(arte=[A('h_cruz', 520, 920, pulso=[0.5, 0.86, 120])], big='TENDONS:', sub='what you KEEP')),
 F("And if you want to see who has the strongest tendons without ever stepping in a gym, watch this one next.", **N(big='NEXT', sub='FARMERS who never lifted', c=1)),
])

os.makedirs('public/snb/v07', exist_ok=True)
json.dump(R, open('public/snb/v07/roteiro.json', 'w'), indent=1)
print(len(R), 'blocos', sum(len(b['falas']) for b in R), 'falas', sum(len(f['txt'].split()) for b in R for f in b['falas']), 'palavras')
