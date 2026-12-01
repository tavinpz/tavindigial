# Gera public/snb/v09/roteiro.json do Strong Not Big #09 "Almost No One Over 40 Passes These 4 Tests" (doc 107).
# Formato novo "força depois dos 40". Arte em public/snb/v09/a: cenas 16:9 do Gemini (c_*) + poses do #07 copiadas.
# Regras do doc 103: estudo com número até 0:15, nada de CTA antes de 85%, câmera sempre em movimento.
import json, os
def F(txt, p=0, **v): return {'txt': txt, 'p': p, 'v': v}
LIMPA = dict(icone=None, big=None, sub=None, num=None, lista=None, cart=None, rank=None, barras=None, anel=None, brilho=None, figs=None, mao=None,
             aviso=None, bigy=None, c=None, obj=None, face=None, zoom=None, foco=None, arte=None)
def N(**v): return {**LIMPA, **v}
def A(s, x=520, h=860, base=1040, **o): return dict(s=s, x=x, h=h, base=base, **o)
FULL = lambda s, **o: dict(s=s, x=960, h=1080, base=1080, ar=1.78, **o)
DIR = 'snb/v09/a'
R = []
def B(cena, falas, fonte=None): R.append({'cena': cena, 'et': None, 'fonte': fonte, 'dir': DIR, 'falas': falas})
CAD = ['c_cad1', 'c_cad2']

# ---------------- 0:00 P1: o teste na tela (a capa A em movimento) ----------------
B('gancho', falas=[
 F("Close your eyes. Cross your arms. Stand on one leg for thirty seconds.", **N(arte=[FULL('c_bal', ja=1, pulso=[0.3, 0.9, 150])], zoom=1.06, foco=[760, 600], anel=None, big='EYES CLOSED · 30 SEC', bigy=1, c=1)),
 F("When nurses gave this test to thousands of fifty three year olds, about three and a half percent made it to thirty.", **N(arte=[FULL('c_bal', ja=1, treme=1)], imp=1, zoom=1.14, foco=[1360, 520], big='ONLY ~3.5% MADE IT', bigy=1, c=1)),
 F("It's one of four tests from a British study that followed the same people for thirteen years.", **N(obj=[dict(t='cartao', tit='COOPER ET AL. · BMJ 2014', l=['2,766 people tested at age 53', 'followed for 13 years'])])),
 F("The ones who scored worst at fifty three died at about three point seven times the rate of the ones who scored best.", **N(barras=dict(it=[['BEST FIFTH', 1, 'cinza'], ['WORST FIFTH', 3.7, 'verm']], un='x', nota='3.7x'))),
])

# ---------------- 0:17 P2: o que está em jogo ----------------
B('aposta', falas=[
 F("And here's the uncomfortable part. None of these tests are about how much you lift.", **N(arte=[A('r_flex', 520, 820)], big='NOT ABOUT', sub='how much you LIFT')),
 F("Big guys fail them all the time.", **N(arte=[FULL('c_bal', ja=1, treme=1)], zoom=1.2, foco=[1360, 500], imp=1, big='BIG GUYS FAIL', bigy=1, c=1)),
 F("They measure the strength that quietly disappears after forty: how fast your legs fire, how well you catch your balance, how hard your heart can work.", **N(lista=dict(it=['LEGS that fire FAST', 'BALANCE you can catch', 'a HEART that can work'], auto=1, lado=1), arte=[A('h_frente', 520, 920)])),
 F("There are four tests. They get harder. Grab a chair and a timer, and keep score.", **N(arte=[A('h_aponta', 520, 940)], big='4 TESTS', sub='grab a CHAIR + a TIMER')),
])

# ---------------- 0:45 teste 1: cadeira ----------------
B('t1', fonte='Protocol: MRC NSHD, age 53 · Cooper et al., BMJ 2014', falas=[
 F("Test one. A normal chair. Arms crossed on your chest.", **N(arte=[FULL('c_cad1', ja=1)], zoom=1.04, big='TEST 1 · CHAIR', bigy=1, c=1)),
 F("Stand up all the way and sit back down, ten times, as fast as you can. Time it.", **N(arte=[dict(seq=CAD, fps=2.4, loop=1, x=960, h=1080, base=1080, ar=1.78, ja=1)], zoom=1.08, foco=[700, 560], big='10 RISES · TIME IT', bigy=1, c=1)),
 F("This is exactly how the British nurses did it at age fifty three. Ten rises, a stopwatch, no hands.", **N(obj=[dict(t='cartao', tit='HOW THE NURSES DID IT · AGE 53', l=['10 rises from a chair, timed', 'arms crossed · NO HANDS'])])),
 F("Chair rise time is not about muscle size. It tracks leg power, how fast your legs can produce force.", **N(cart=dict(it=[['SIZE', 'how big the muscle is', 'NOT THIS', 'mau'], ['POWER', 'how FAST it makes force', 'THIS', 'bom']]))),
 F("And power is the first thing to go.", p=0.2, **N(big='POWER GOES FIRST', c=1, imp=1)),
 F("Strength drops with age. Power drops faster, because the fast fibers and the nerves that fire them are the first to fade.", **N(arte=[A('h_lado', 520, 900, pulso=[0.5, 0.62, 140])], big='POWER DROPS FASTER', sub='fast FIBERS + the NERVES')),
 F("That's why a strong forty five year old can still be slow out of a chair.", **N(arte=[FULL('c_cad2', ja=1)], zoom=1.16, foco=[1350, 560], big='STRONG · BUT SLOW', bigy=1, c=1)),
 F("If you needed your hands to get up, or one of those ten rises was a fight, you just found your first weak spot.", **N(arte=[A('r_dor', 520, 760)], big='WEAK SPOT #1', sub='hands needed = A FAIL')),
 F("Two rules so your time means something.", **N(big='2 RULES', c=1)),
 F("Stand all the way up every time, knees and hips straight. And sit all the way down, no hovering.", **N(lista=dict(it=['STAND all the way UP', 'SIT all the way DOWN', 'NO hovering'], auto=1))),
 F("Half reps make you faster and make the number useless.", **N(arte=[A('r_choque', 960, 600, 820)], zoom=1.06, big='HALF REPS = USELESS', bigy=1, c=1)),
 F("If you couldn't finish all ten, that is your result too. In the study, the people who couldn't do a test at all were the ones at highest risk.", **N(big="COULDN'T FINISH?", sub='that IS your result', c=1)),
 F("Write your time down. You'll need it at the end.", **N(arte=[A('h_cruz', 520, 920)], big='SCORE 1', sub='your CHAIR TIME')),
])

# ---------------- 1:55 teste 2: 1 perna, olhos abertos ----------------
B('t2', fonte='Araújo et al., 2022 · British Journal of Sports Medicine', falas=[
 F("Test two. Eyes open this time.", **N(arte=[FULL('c_bal', ja=1)], zoom=1.12, foco=[560, 560], big='TEST 2 · ONE LEG', bigy=1, c=1)),
 F("Stand on one leg. Put the other foot behind your standing calf. Arms down. Look straight ahead. Ten seconds.", **N(arte=[A('h_frente', 520, 920, pulso=[0.45, 0.95, 120])], anel=dict(seg=10, txt='ONE LEG · eyes OPEN · 10 s'))),
 F("You get three tries, either leg.", **N(arte=[A('h_frente', 520, 920)], big='3 TRIES', sub='EITHER leg')),
 F("In 2022 a clinic in Rio de Janeiro published this exact test on one thousand seven hundred people aged fifty one to seventy five.", **N(obj=[dict(t='cartao', tit='ARAÚJO ET AL. · BJSM 2022', l=['1,702 people · age 51 to 75', '10 s on one leg: YES or NO'])])),
 F("At fifty one to fifty five, about one in twenty failed.", **N(barras=dict(it=[['AGE 51–55', 5, 'cinza'], ['AGE 56–60', 8, 'cinza']], un='% failed'))),
 F("By the late sixties, more than one in three.", **N(barras=dict(it=[['AGE 51–55', 5, 'cinza'], ['AGE 56–60', 8, 'cinza'], ['AGE 61–65', 18, 'ambar'], ['AGE 66–70', 37, 'verm']], un='% failed'))),
 F("Balance doesn't fade slowly. It falls off a cliff.", p=0.2, **N(arte=[FULL('c_queda', ja=1, treme=1)], imp=1, zoom=1.08, big='OFF A CLIFF', bigy=1, c=1)),
 F("And over about seven years of follow-up, four point six percent of the people who passed died.", **N(barras=dict(it=[['PASSED', 4.6, 'cinza']], un='% died'))),
 F("Of the people who failed, seventeen and a half percent.", **N(barras=dict(it=[['PASSED', 4.6, 'cinza'], ['FAILED', 17.5, 'verm']], un='% died'))),
 F("To be fair, a balance test doesn't kill anyone. Failing it is a warning light that something underneath is fading.", **N(arte=[A('h_aponta', 520, 940)], big='A WARNING LIGHT', sub='not the CAUSE')),
 F("But that's the point of a warning light.", **N(big='PAY ATTENTION', c=1)),
 F("Why would ten seconds on one leg matter so much?", **N(arte=[A('h_sentado', 960, 700, 1000)], big='WHY 10 SECONDS?', bigy=1, c=1)),
 F("Because every step you take, you're on one leg for a moment.", **N(figs=None, arte=[A('h_lado', 520, 900, pulso=[0.5, 0.95, 120])], big='EVERY STEP', sub='= ONE LEG')),
 F("Every time you climb a stair, step off a curb, or put on your pants standing up.", **N(lista=dict(it=['a STAIR', 'a CURB', 'your PANTS'], auto=1, lado=1), arte=[A('h_frente', 520, 920)])),
 F("If ten seconds is hard, those moments are where falls happen.", **N(arte=[FULL('c_queda', ja=1)], zoom=1.12, big='WHERE FALLS HAPPEN', bigy=1, c=1)),
 F("And after fifty, a bad fall is one of the fastest ways to lose a year of your life to recovery.", **N(arte=[A('r_tipoia', 520, 900, fade=1)], big='1 BAD FALL', sub='= a YEAR of recovery')),
 F("Try both legs. A lot of people pass on one side and fail on the other, and never knew.", **N(arte=[A('h_frente', 520, 920, flip=1)], big='TRY BOTH LEGS', sub='one side can FAIL')),
])

# ---------------- 3:10 teste 3: escada ----------------
B('t3', fonte='Peteiro et al., 2020 · European Society of Cardiology (EACVI)', falas=[
 F("Test three. Find four flights of stairs. About sixty steps.", **N(arte=[FULL('c_esc', ja=1)], zoom=1.04, big='TEST 3 · 60 STAIRS', bigy=1, c=1)),
 F("Climb them fast, without running and without stopping. Time it.", **N(arte=[FULL('c_esc', ja=1)], zoom=1.14, foco=[620, 680], big='FAST · NO RUNNING', bigy=1, c=1)),
 F("A cardiology team in Spain compared this with a full treadmill test in their lab.", **N(obj=[dict(t='cartao', tit='PETEIRO ET AL. · ESC 2020', l=['60 stairs vs a full treadmill test', '165 patients sent for heart testing'])])),
 F("People who climbed the sixty stairs in under about forty five seconds were usually reaching nine to ten METs on the treadmill.", **N(num=dict(ate=45, suf=' s', rot='or less on 60 stairs ≈ 9–10 METs'))),
 F("METs are how hard your body can work compared to sitting still.", **N(cart=dict(it=[['1 MET', 'sitting still', 'REST', 'mau'], ['10 METS', '10x harder than sitting', 'THE ZONE', 'bom']]))),
 F("Ten is the zone earlier research links to a low risk of dying, around one percent a year or less.", **N(big='10 METS', sub='≈ 1% a year or LESS', c=1)),
 F("And the authors said it plainly: if it takes you more than a minute and a half, your health is suboptimal and it's worth seeing a doctor.", **N(arte=[FULL('c_esc', ja=1, treme=1)], imp=1, zoom=1.2, foco=[780, 640], big='OVER 1:30 → SEE A DOCTOR', bigy=1, c=1)),
 F("One honest note. That study was on people sent for heart testing, so it isn't a perfect scale for everyone.", **N(big='HONEST NOTE', sub='HEART PATIENTS · not a perfect scale', c=1, aviso=1)),
 F("But the stairs don't lie about how hard your heart and legs can work together.", **N(arte=[FULL('c_esc', ja=1, pulso=[0.78, 0.4, 160])], zoom=1.12, foco=[1300, 360], big="STAIRS DON'T LIE", bigy=1, c=1)),
 F("And that's why this test catches people who look fit.", **N(arte=[A('r_flex2', 520, 820)], big='LOOKS FIT', sub='still GETS CAUGHT')),
 F("You can have strong legs and a weak engine, or a good heart and legs that burn out on step thirty.", **N(cart=dict(it=[['STRONG LEGS', 'weak engine', 'FAILS', 'mau'], ['GOOD HEART', 'legs burn out', 'FAILS', 'mau']]))),
 F("The stairs need both at the same time.", **N(big='BOTH · AT ONCE', c=1, imp=1)),
 F("If you finished but couldn't talk at the top, note that too. That's part of your score.", **N(arte=[A('r_dor', 520, 760)], big='SCORE 3', sub="+ could you TALK?")),
])

# ---------------- 4:35 por que os grandões falham ----------------
B('grandoes', falas=[
 F("So far, here's the pattern. Three tests, and the bigger guy struggles with all of them.", **N(arte=[A('h_cruz', 420, 900), A('r_dor', 1500, 760)], big='THE PATTERN', bigy=1, c=1)),
 F("That's not a coincidence.", **N(big='NOT A COINCIDENCE', c=1)),
 F("Chair rises and stairs are about moving your own body fast.", **N(arte=[dict(seq=CAD, fps=2.4, loop=1, x=960, h=1080, base=1080, ar=1.78, ja=1)], zoom=1.06, big='MOVE YOUR BODY · FAST', bigy=1, c=1)),
 F("The heavier you are, the more weight every rise and every step has to move.", **N(arte=[A('r_flex', 520, 820)], big='MORE BODY', sub='= more to MOVE')),
 F("Big muscle helps. Big everything else does not.", **N(cart=dict(it=[['BIG MUSCLE', 'moves you', 'HELPS', 'bom'], ['BIG EVERYTHING', 'dead weight', 'HURTS', 'mau']]))),
 F("And balance isn't about strength at all.", p=0.2, **N(big='BALANCE ≠ STRENGTH', c=1, imp=1)),
 F("It's about how fast tiny muscles in your feet, ankles and hips can correct a wobble you don't even notice.", **N(arte=[A('h_frente', 520, 920, pulso=[0.45, 0.95, 140])], lista=dict(it=['FEET', 'ANKLES', 'HIPS'], auto=1, lado=1))),
 F("You never train that by sitting on a bench.", **N(arte=[A('r_supino', 960, 640, 900)], zoom=1.06, big='NOT ON A BENCH', bigy=1, c=1)),
 F("Think about a normal week after forty. Sitting to drive, sitting to work, sitting to train on machines.", **N(lista=dict(it=['sitting to DRIVE', 'sitting to WORK', 'sitting to TRAIN'], auto=1, x=1))),
 F("Your legs get strong in one direction, at one speed, on a stable seat.", **N(big='1 DIRECTION · 1 SPEED', sub='on a STABLE seat', c=1)),
 F("Then real life asks for something fast, on one leg, on a moving surface.", **N(arte=[FULL('c_queda', ja=1, treme=1)], zoom=1.1, big='FAST · ONE LEG · MOVING', bigy=1, c=1)),
 F("That's where the gap shows up.", **N(big='THE GAP', c=1)),
 F("Not in the mirror. On the stairs, on the ice, on the curb you didn't see.", **N(arte=[A('r_espelho', 520, 960, fade=1)], big='NOT IN THE MIRROR', sub='on the STAIRS · the ICE · the CURB')),
])

# ---------------- 5:40 virada: o teste do começo ----------------
B('virada', fonte='Cooper et al., 2014 · BMJ · MRC National Survey of Health and Development', falas=[
 F("Which brings us back to the test from the beginning. The one only about three and a half percent of fifty three year olds finished.", **N(arte=[FULL('c_bal', ja=1, pulso=[0.3, 0.9, 170])], zoom=1.1, foco=[560, 520], big='BACK TO TEST 4', bigy=1, c=1)),
 F("Same as before: one leg, but now eyes closed and arms crossed. Up to thirty seconds.", **N(arte=[A('h_cruz', 520, 920, pulso=[0.45, 0.95, 120])], anel=dict(seg=30, txt='eyes CLOSED · arms CROSSED · 30 s'))),
 F("With your eyes open, your eyes do most of the work.", **N(cart=dict(it=[['EYES OPEN', 'your eyes do the work', 'EASY', 'bom'], ['EYES CLOSED', '?', '', 'mau']]))),
 F("Close them, and everything falls on your ankles, your feet and the sensors in your joints.", **N(cart=dict(it=[['EYES OPEN', 'your eyes do the work', 'EASY', 'bom'], ['EYES CLOSED', 'ankles · feet · joints', 'BRUTAL', 'mau']]))),
 F("That's why this one is brutal.", p=0.2, **N(arte=[FULL('c_bal', ja=1, treme=1)], imp=1, zoom=1.22, foco=[1380, 480], big='BRUTAL', bigy=1, c=1)),
 F("In that British study, the researchers compared all three tests they gave: grip, chair rises and this balance test.", **N(obj=[dict(t='cartao', tit='COOPER ET AL. · BMJ 2014', l=['3 tests at age 53: grip · chair rises · balance', 'which one predicted death best?'])])),
 F("This was the one with the somewhat strongest link to death over the next thirteen years.", **N(rank=dict(tit='STRONGEST LINK TO DEATH · 13 YEARS', it=['BALANCE', 'CHAIR RISES', 'GRIP']))),
 F("And people who could not do the tests at all had about eight times the death rate of people who could do all three.", **N(barras=dict(it=[['DID ALL 3', 1, 'cinza'], ['COULD DO NONE', 8.4, 'verm']], un='x', nota='8x'))),
 F("So if you got to five seconds, you're not weird. You're normal.", **N(arte=[A('r_choque', 960, 600, 820)], zoom=1.06, big='5 SECONDS = NORMAL', bigy=1, c=1)),
 F("And normal, at fifty three, is exactly what this study was warning about.", p=0.3, **N(big='NORMAL', sub='is the WARNING', c=1)),
])

# ---------------- 7:00 protocolo ----------------
B('protocolo', falas=[
 F("Here's the good news. All four of these are trainable. Ten minutes a day, at home.", **N(arte=[A('h_aponta', 520, 940)], big='ALL 4: TRAINABLE', sub='10 MIN a day · at HOME')),
 F("Chair rises: three sets of ten, as fast as you can stand up, slow on the way down.", **N(arte=[dict(seq=CAD, fps=2.4, loop=1, x=960, h=1080, base=1080, ar=1.78, ja=1)], zoom=1.05, big='3 × 10 · FAST UP', bigy=1, c=1)),
 F("Balance: brush your teeth on one leg. Thirty seconds each side, morning and night. When that's easy, close your eyes.", **N(arte=[A('h_frente', 520, 920, pulso=[0.45, 0.95, 110])], big='TEETH ON ONE LEG', sub='30 s each side · then EYES CLOSED')),
 F("Stairs: take them every time, and once a week, time the four flights.", **N(arte=[FULL('c_esc', ja=1)], zoom=1.06, big='STAIRS · TIME THEM WEEKLY', bigy=1, c=1)),
 F("Start with your worst number. That's the one that tells you the most.", **N(big='YOUR WORST NUMBER', sub='tells you the MOST', c=1)),
 F("If it was the chair, train power. If it was the stairs, train your heart and legs together. If it was balance, train balance every single day, because it fades fastest and comes back fastest.", **N(lista=dict(it=['CHAIR → train POWER', 'STAIRS → heart + legs', 'BALANCE → EVERY DAY'], auto=1))),
 F("Balance usually improves within a few weeks of daily practice. Stairs take longer.", **N(obj=[dict(t='calend', x=1350, rot=['WEEK 1', 'WEEK 4'])], arte=[A('h_cruz', 520, 920)])),
 F("Retest in four weeks. Same chair, same stairs, same timer.", **N(big='RETEST · 4 WEEKS', sub='same CHAIR · same STAIRS · same TIMER', c=1)),
 F("And if you fall easily, feel dizzy, or get chest pain on stairs, skip the testing and talk to a doctor first.", **N(big='DIZZY · CHEST PAIN?', sub='skip it · TALK TO A DOCTOR', c=1, aviso=1)),
])

# ---------------- 7:40 fecho (85%+): placar + CTA ----------------
B('final', falas=[
 F("So, your four numbers: chair rise time, one leg eyes open, the stairs, one leg eyes closed.", **N(lista=dict(it=['1 · CHAIR time', '2 · ONE LEG eyes open', '3 · the STAIRS', '4 · ONE LEG eyes CLOSED'], auto=1))),
 F("Comment your age and your four numbers. I'll read them.", **N(arte=[A('h_aponta', 960, 960)], zoom=1.06, foco=[960, 400], big='AGE + 4 NUMBERS', bigy=1, c=1)),
 F("Most people over forty never test any of this until something goes wrong.", **N(arte=[FULL('c_queda', ja=1)], zoom=1.06, big='UNTIL SOMETHING GOES WRONG', bigy=1, c=1)),
 F("If you want to be the one still standing at thirty seconds, subscribe. Every video here is a test you can actually pass.", p=0.6, **N(arte=[FULL('c_bal', ja=1, pulso=[0.3, 0.9, 180])], zoom=1.14, foco=[560, 540], big='STILL STANDING', bigy=1, c=1, obj=[dict(t='inscrever')])),
])

os.makedirs('public/snb/v09', exist_ok=True)
json.dump(R, open('public/snb/v09/roteiro.json', 'w'), indent=1, ensure_ascii=False)
print(len(R), 'blocos', sum(len(b['falas']) for b in R), 'falas', sum(len(f['txt'].split()) for b in R for f in b['falas']), 'palavras')
