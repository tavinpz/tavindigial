# Gera public/snb/v11/roteiro.json do Strong Not Big #11 "He Replaced Lifting With 4 Tendon Exercises at 45" (doc 125).
# Formato ilustrado 13–17 min. Hospedeiros: Grey Guy "I Replaced Lifting With These 4 Tendon Exercises" (KdaRfVCleok, 146 mil)
# e "I Replaced Pushups With These 4 Tendon Exercises" (WJRuO6GGxAE, 112 mil em 10 dias).
# 1º bloco depois do gancho = saída E (entrega já o 1º exercício antes de 0:40). Arte: cenas 16:9 do Gemini (m_* = herói de 45 anos).
import json, os
def F(txt, p=0, **v): return {'txt': txt, 'p': p, 'v': v}
LIMPA = dict(icone=None, big=None, sub=None, num=None, lista=None, cart=None, rank=None, barras=None, anel=None, brilho=None, figs=None, mao=None,
             aviso=None, bigy=None, c=None, obj=None, face=None, zoom=None, foco=None, arte=None)
def N(**v): return {**LIMPA, **v}
def A(s, x=520, h=860, base=1040, **o): return dict(s=s, x=x, h=h, base=base, **o)
FULL = lambda s, **o: dict(s=s, x=960, h=1080, base=1080, ar=1.78, **o)
DIR = 'snb/v11/a'
R = []
def B(cena, falas, fonte=None): R.append({'cena': cena, 'et': None, 'fonte': fonte, 'dir': DIR, 'falas': falas})

# ---------------- P1 · 0:00 promessa (título dito até ~4 s) ----------------
B('gancho', falas=[
 F("He's forty five. He replaced his lifting day with four tendon exercises.", **N(arte=[FULL('c_corda', ja=1, pulso=[0.6, 0.58, 170])], zoom=1.08, foco=[1100, 480], big='45 · 4 TENDON EXERCISES', bigy=1, c=1)),
 F("No bench. No barbell. Nothing to buy.", **N(arte=[FULL('c_corda', ja=1)], zoom=1.14, foco=[1180, 560], big='NO BENCH · NO BARBELL', bigy=1, c=1, imp=1)),
 F("And the guy who still lifts twice his weight is the one losing this tug of war.", **N(arte=[FULL('c_corda', ja=1, treme=1)], zoom=1.12, foco=[420, 460], big='TWICE HIS WEIGHT · LOSING', bigy=1, c=1)),
 F("Here's what changed, and why it works better after forty than anything he did in the gym.", **N(arte=[FULL('c_corda', ja=1, pulso=[0.6, 0.58, 220])], zoom=1.06, big='WHY IT WORKS AFTER 40', bigy=1, c=1)),
])

# ---------------- P2 · a aposta: a dor que todo mundo de 40+ reconhece ----------------
B('aposta', falas=[
 F("A year ago, his knees hurt on the stairs.", **N(arte=[FULL('m_escada', ja=1, pulso=[0.5, 0.63, 170])], zoom=1.1, foco=[980, 680], big='KNEES ON THE STAIRS', bigy=1, c=1)),
 F("His elbow ached when he picked up a coffee.", **N(arte=[FULL('m_cafe', ja=1, pulso=[0.68, 0.63, 160])], zoom=1.12, foco=[1300, 680], big='ELBOW · COFFEE CUP', bigy=1, c=1)),
 F("And his answer was the one most guys give. Lift heavier. Build more muscle around it.", **N(arte=[FULL('m_supino', ja=1, treme=1)], zoom=1.08, big='LIFT HEAVIER?', bigy=1, c=1)),
 F("It made things worse.", p=0.2, **N(arte=[FULL('m_supino', ja=1, pulso=[0.5, 0.45, 200])], imp=1, zoom=1.18, foco=[960, 420], big='IT MADE IT WORSE', bigy=1, c=1)),
 F("More weight on the bar meant more pain the next morning. Two weeks off made the pain go away, and then it came right back the first day he trained again.", **N(cart=dict(it=[['MORE WEIGHT', 'next morning', 'MORE PAIN', 'mau'], ['TIME OFF', 'first day back', 'PAIN AGAIN', 'mau']]))),
 F("If that loop sounds familiar, this video is for you.", **N(big='SOUND FAMILIAR?', c=1)),
 F("Because the part that was failing wasn't the muscle.", **N(big='NOT THE MUSCLE', c=1)),
])

# ---------------- 1º bloco · saída E: entrega o 1º exercício já ----------------
B('ex1_parede', fonte='Rio et al., 2015 · British Journal of Sports Medicine', falas=[
 F("So let's start with the one he does first, every single day.", **N(big='EXERCISE 1', sub='EVERY DAY', c=1)),
 F("Back against a wall. Slide down until your knees are bent at about a right angle. And stay there.", **N(arte=[FULL('m_parede', ja=1)], zoom=1.06, big='1 · THE WALL HOLD', bigy=1, c=1)),
 F("Forty five seconds. Rest two minutes. Five times.", **N(arte=[FULL('m_parede', ja=1, pulso=[0.42, 0.65, 160])], anel=dict(seg=45, txt='45 s · REST 2 MIN · x5'))),
 F("Feet about a foot from the wall, shoulder width apart. Push your back flat into the wall and your weight into your heels.", **N(arte=[FULL('m_parede', ja=1, pulso=[0.42, 0.65, 150])], zoom=1.1, foco=[860, 760], big='HEELS · BACK FLAT', bigy=1, c=1)),
 F("If ninety degrees is too painful, stay higher. The angle can grow over the weeks. The time is what matters first.", **N(big='TOO PAINFUL?', sub='stay HIGHER · keep the TIME', c=1)),
 F("It looks too easy. Here's why it isn't.", **N(arte=[FULL('m_parede', ja=1)], zoom=1.12, foco=[960, 520], big='LOOKS TOO EASY', bigy=1, c=1)),
 F("In 2015, researchers in Australia took volleyball players with painful knee tendons, the kind of pain that hits on stairs and jumps.", **N(obj=[dict(t='cartao', tit='RIO ET AL. · 2015', l=['athletes with painful knee tendons', 'one session of holds vs one of lifting'])])),
 F("One day they did a heavy hold on a leg machine. Five holds, forty five seconds each.", **N(big='DAY 1 · HOLDS', sub='5 x 45 SECONDS', c=1)),
 F("Another day they lifted the same muscles, normal reps.", **N(big='DAY 2 · LIFTING', sub='normal REPS', c=1)),
 F("Before the holds, their pain on a one leg squat was about seven out of ten.", **N(num=dict(ate=7, suf='/10', rot='pain · before the holds'))),
 F("Right after the holds, it was almost zero.", **N(num=dict(ate=0, suf='/10', rot='pain · right after the holds'), imp=1)),
 F("And it stayed down for at least forty five minutes. The lifting session helped less, and the effect didn't last.", **N(cart=dict(it=[['HOLDS', '5 x 45 s', '7 → ~0', 'bom'], ['LIFTING', 'normal reps', 'LESS · SHORT', 'mau']]))),
 F("Their legs even got stronger in the same session, because the pain had stopped putting the brakes on the muscle.", **N(arte=[FULL('m_parede', ja=1, pulso=[0.42, 0.65, 200])], zoom=1.1, big='THE BRAKES COME OFF', bigy=1, c=1)),
 F("Now, one honest note. Later studies with more people found a smaller effect, and some found lifting slowly works about as well.", **N(big='HONEST NOTE', sub='later studies: SMALLER effect', c=1, aviso=1)),
 F("So the wall hold isn't magic. It's a switch. It quiets the pain enough that he can do the work that actually rebuilds the tendon.", **N(lista=dict(it=['not MAGIC', 'a SWITCH', 'quiets the PAIN', 'opens the DOOR'], auto=1, ok=1))),
 F("And that work is exercise number two. But first, you need to know what you're actually training.", **N(arte=[FULL('m_joelho', ja=1, pulso=[0.4, 0.68, 160])], zoom=1.06, big='WHAT ARE YOU TRAINING?', bigy=1, c=1)),
])

# ---------------- Ciclo · o que é um tendão e por que piora depois dos 40 ----------------
B('tendao', fonte='Miller et al., 2005 · Journal of Physiology · Magnusson, Langberg & Kjaer, 2010 · Nature Reviews Rheumatology', falas=[
 F("A tendon is a cable. Muscle on one end, bone on the other.", **N(arte=[FULL('m_joelho', ja=1, pulso=[0.4, 0.68, 180])], zoom=1.12, foco=[960, 460], big='A CABLE', bigy=1, c=1)),
 F("Every pound your muscle pulls has to travel through it.", **N(arte=[FULL('m_joelho', ja=1, pulso=[0.4, 0.68, 240])], zoom=1.18, foco=[960, 500], big='EVERY POUND · THROUGH IT', bigy=1, c=1)),
 F("Muscle is full of blood. It adapts in weeks. You feel the pump the same day.", **N(cart=dict(it=[['MUSCLE', 'full of blood', 'WEEKS', 'bom'], ['TENDON', '?', '', 'mau']]))),
 F("A tendon is mostly packed collagen with very little blood. It adapts in months.", **N(cart=dict(it=[['MUSCLE', 'full of blood', 'WEEKS', 'bom'], ['TENDON', 'packed collagen · little blood', 'MONTHS', 'mau']]))),
 F("Here's what happens inside it after a hard session.", **N(arte=[FULL('m_fibras', ja=1)], zoom=1.06, big='AFTER A HARD SESSION', bigy=1, c=1)),
 F("In 2005, a team in Copenhagen measured collagen production in the knee tendon after one hour of exercise.", **N(obj=[dict(t='cartao', tit='MILLER ET AL. · 2005', l=['knee tendon collagen production', 'measured after 1 hour of exercise'])])),
 F("It roughly doubled. And it stayed up for about three days.", **N(barras=dict(it=[['BEFORE', 1, 'cinza'], ['AFTER', 2, 'verm']], un='x', nota='~3 DAYS'))),
 F("Sounds great. But the same research group found the tendon also breaks down more collagen first.", **N(arte=[FULL('m_fibras', ja=1, pulso=[0.5, 0.52, 200], treme=1)], zoom=1.12, big='IT BREAKS DOWN FIRST', bigy=1, c=1)),
 F("For the first day or so after a hard session, the tendon is actually behind. It only comes out ahead after that.", **N(cart=dict(it=[['DAY 1', 'more breakdown', 'BEHIND', 'mau'], ['DAY 2–3', 'more building', 'AHEAD', 'bom']]))),
 F("Now picture a guy in his forties who trains hard every day, the same knees, the same elbows.", **N(arte=[FULL('m_supino', ja=1)], zoom=1.08, big='HARD · EVERY DAY', bigy=1, c=1)),
 F("His muscles recover overnight. His tendons never get to the part where they come out ahead.", **N(cart=dict(it=[['MUSCLES', 'recover overnight', 'READY', 'bom'], ['TENDONS', 'never catch up', 'BEHIND', 'mau']]))),
 F("That's the knee on the stairs. That's the elbow on the coffee cup.", **N(lista=dict(it=['the KNEE on the stairs', 'the ELBOW on the cup'], auto=1, lado=1), arte=[A('r_dor', 520, 760)])),
 F("And after forty it gets harder, because everything about that repair job slows down.", **N(big='AFTER 40', sub='the repair job SLOWS', c=1)),
 F("So he didn't need more muscle. He needed exercises that load the cable hard, slowly, and then leave it alone long enough to rebuild.", p=0.2, **N(lista=dict(it=['load it HARD', 'load it SLOWLY', 'then LEAVE IT ALONE'], auto=1, ok=1))),
])

# ---------------- Ciclo · por que o cabo duro vence o cabo de guerra ----------------
B('cabo', fonte='Bojsen-Møller et al., 2005 · Journal of Applied Physiology', falas=[
 F("Now back to the tug of war. Why would a lighter guy win it?", **N(arte=[FULL('c_corda', ja=1)], zoom=1.06, big='WHY DOES HE WIN?', bigy=1, c=1)),
 F("Think about pulling a car with a rope versus pulling it with a bungee cord.", **N(cart=dict(it=[['ROPE', 'stiff', 'PULLS NOW', 'bom'], ['BUNGEE', 'stretchy', 'STRETCHES FIRST', 'mau']]))),
 F("With the bungee, your first second of effort goes into stretching the cord. The car barely moves.", **N(big='THE FIRST SECOND', sub='goes into the STRETCH', c=1)),
 F("A soft tendon is a bit of a bungee. A stiff tendon is a rope.", **N(arte=[FULL('m_joelho', ja=1, pulso=[0.4, 0.68, 220])], zoom=1.14, foco=[960, 480], big='BUNGEE vs ROPE', bigy=1, c=1)),
 F("In 2005, Danish researchers measured how stiff the knee tendons of strong young men were, and how fast those men could produce force.", **N(obj=[dict(t='cartao', tit='BOJSEN-MØLLER ET AL. · 2005', l=['knee tendon stiffness', 'vs how FAST force is produced'])])),
 F("The men with stiffer tendons were faster at producing force. The muscle's pull reached the bone sooner.", **N(cart=dict(it=[['SOFT TENDON', 'force reaches bone', 'LATER', 'mau'], ['STIFF TENDON', 'force reaches bone', 'SOONER', 'bom']]))),
 F("That's the strength you use in real life. Catching yourself when you trip. Grabbing a box before it slips. Holding on when someone pulls.", **N(lista=dict(it=['catching a TRIP', 'grabbing a BOX', 'HOLDING ON'], auto=1))),
 F("Not a slow one rep max. A fast, sudden pull.", **N(big='NOT A 1 REP MAX', sub='a SUDDEN pull', c=1)),
 F("And after forty, tendons tend to get softer when they stop getting heavy work. The bungee gets longer every year you sit.", **N(arte=[A('r_dor', 520, 760)], zoom=1.1, foco=[520, 500], big='THE BUNGEE GROWS', sub='every year you SIT')),
 F("The good news is that the cable still listens.", **N(arte=[FULL('m_joelho', ja=1, pulso=[0.4, 0.68, 240])], zoom=1.1, foco=[760, 700], big='THE CABLE STILL LISTENS', bigy=1, c=1)),
 F("In a study of men and women around seventy four, fourteen weeks of heavy leg training made their knee tendons about sixty five percent stiffer.", **N(num=dict(ate=65, suf='%', rot='stiffer tendons · age ~74 · 14 weeks'), imp=1)),
 F("At seventy four. So at forty five, you are not too late. You're early.", p=0.2, **N(big='AT 45', sub="you're EARLY", c=1, imp=1)),
])

# ---------------- Exercício 2 · split squat lento (HSR) ----------------
B('ex2_split', fonte='Kongsgaard et al., 2009 · Scandinavian Journal of Medicine & Science in Sports', falas=[
 F("Exercise two. The slow split squat.", **N(arte=[FULL('m_split', ja=1)], zoom=1.04, big='2 · THE SLOW SPLIT SQUAT', bigy=1, c=1)),
 F("One foot forward, one foot back. Lower yourself for three full seconds. Push back up for three full seconds.", **N(arte=[FULL('m_split', ja=1, pulso=[0.41, 0.66, 160])], anel=dict(seg=6, txt='3 s DOWN · 3 s UP'))),
 F("No bouncing at the bottom. No rushing at the top.", **N(lista=dict(it=['NO bouncing', 'NO rushing'], auto=1, lado=1, x=1), arte=[A('r_flex', 520, 820)])),
 F("This one comes from a study that should be more famous than it is.", **N(big='SHOULD BE FAMOUS', c=1)),
 F("In Denmark, thirty nine men with long term knee tendon pain were split into three groups for twelve weeks.", **N(obj=[dict(t='cartao', tit='KONGSGAARD ET AL. · 2009', l=['39 men · long-term knee tendon pain', '3 groups · 12 weeks'])])),
 F("One group got steroid injections.", **N(lista=dict(it=['STEROID injections'], auto=1))),
 F("One group did a popular rehab exercise, squats on a slanted board.", **N(lista=dict(it=['STEROID injections', 'SLANT-BOARD squats'], auto=1))),
 F("And one group did heavy, slow lifting. Squats and leg presses, three seconds down, three seconds up, three times a week.", **N(lista=dict(it=['STEROID injections', 'SLANT-BOARD squats', 'HEAVY + SLOW · 3 s / 3 s'], auto=1))),
 F("At twelve weeks, the injections and the slow lifting both looked good.", **N(cart=dict(it=[['INJECTIONS', 'at 12 weeks', 'GOOD', 'bom'], ['HEAVY + SLOW', 'at 12 weeks', 'GOOD', 'bom']]))),
 F("Six months later, the picture split.", p=0.2, **N(big='6 MONTHS LATER', c=1, imp=1)),
 F("The injection group had gotten worse again.", **N(cart=dict(it=[['INJECTIONS', 'at 6 months', 'WORSE AGAIN', 'mau'], ['HEAVY + SLOW', 'at 6 months', '?', 'bom']]))),
 F("The heavy slow group had kept their results. And they were the most satisfied of the three.", **N(cart=dict(it=[['INJECTIONS', 'at 6 months', 'WORSE AGAIN', 'mau'], ['HEAVY + SLOW', 'at 6 months', 'KEPT IT', 'bom']]))),
 F("And when the scientists looked inside the tendon, only the slow group showed signs that the collagen was actually being rebuilt.", **N(arte=[FULL('m_fibras', ja=1, pulso=[0.5, 0.52, 220])], zoom=1.12, big='ONLY SLOW: REBUILT', bigy=1, c=1)),
 F("That's the difference between quieting the pain and fixing the cable.", **N(cart=dict(it=[['THE WALL HOLD', 'quiets the pain', 'SWITCH', 'bom'], ['HEAVY + SLOW', 'rebuilds the cable', 'REPAIR', 'bom']]))),
 F("Front shin roughly vertical, back knee almost touching the floor, and your weight on the front heel.", **N(arte=[FULL('m_split', ja=1, pulso=[0.41, 0.66, 180])], zoom=1.12, foco=[900, 640], big='WEIGHT ON THE FRONT HEEL', bigy=1, c=1)),
 F("Hold a chair if your balance isn't there yet. Balance is not what we're training here. The tendon is.", **N(big='HOLD A CHAIR', sub="balance isn't the GOAL", c=1)),
 F("At home, he does it with a backpack full of books. When fifteen slow reps per leg feel easy, he adds a book.", **N(arte=[FULL('m_split', ja=1, pulso=[0.41, 0.66, 200])], zoom=1.1, big='BACKPACK OF BOOKS', bigy=1, c=1)),
 F("Three sets. Three days a week. Never two days in a row.", **N(obj=[dict(t='calend', x=1350, rot=['MON', 'WED', 'FRI'])], arte=[FULL('m_split', ja=1)])),
 F("Remember the three day repair window. This is where he respects it.", **N(big='3-DAY WINDOW', sub='RESPECT IT', c=1)),
])

# ---------------- Exercício 3 · descida de calcanhar no degrau ----------------
B('ex3_degrau', fonte='Alfredson et al., 1998 · American Journal of Sports Medicine', falas=[
 F("Exercise three is for the tendon that ends most middle aged sports careers.", **N(big='3 · THE CAREER ENDER', c=1)),
 F("The Achilles.", p=0.2, **N(arte=[FULL('m_degrau', ja=1, pulso=[0.45, 0.78, 170])], zoom=1.16, foco=[860, 840], big='THE ACHILLES', bigy=1, c=1, imp=1)),
 F("Stand on the edge of a step on the balls of your feet. Rise up on both feet. Then shift onto one foot, and lower your heel below the step, slowly.", **N(arte=[FULL('m_degrau', ja=1)], zoom=1.06, big='UP ON 2 · DOWN ON 1', bigy=1, c=1)),
 F("Up on two. Down on one. That's the whole trick.", **N(arte=[FULL('m_degrau', ja=1, pulso=[0.45, 0.78, 200])], anel=dict(seg=4, txt='UP ON 2 · DOWN ON 1 · SLOW'))),
 F("In 1998, a Swedish surgeon tried this on fifteen recreational runners with chronic Achilles pain.", **N(obj=[dict(t='cartao', tit='ALFREDSON ET AL. · 1998', l=['15 recreational runners', 'chronic Achilles pain · average age 44'])])),
 F("Their average age was forty four.", **N(num=dict(ate=44, suf='', rot='average age'), imp=1)),
 F("These were people who were all waiting for surgery.", **N(big='WAITING FOR SURGERY', c=1)),
 F("Three sets of fifteen, knee straight and knee bent, twice a day, for twelve weeks. And they were told to keep going even if it hurt a little.", **N(lista=dict(it=['3 x 15', 'knee STRAIGHT + BENT', 'TWICE a day', '12 WEEKS'], auto=1))),
 F("Why the bent knee too? With the knee bent, the deeper calf muscle does more of the work, and it pulls on the same tendon from a different angle.", **N(arte=[FULL('m_degrau', ja=1, pulso=[0.45, 0.78, 200])], zoom=1.12, foco=[860, 760], big='STRAIGHT + BENT', bigy=1, c=1)),
 F("After twelve weeks, all fifteen were back to running at their old level.", **N(num=dict(ate=15, suf='/15', rot='back to running'))),
 F("The comparison group, treated the usual way, didn't get better. All of them ended up having the surgery.", **N(cart=dict(it=[['HEEL DROPS', '12 weeks', '15/15 RUNNING', 'bom'], ['USUAL CARE', '12 weeks', 'ALL HAD SURGERY', 'mau']]))),
 F("It was a small study, and the patients weren't randomly assigned. But it changed how Achilles pain is treated around the world.", **N(big='SMALL STUDY', sub='changed the WORLD standard', c=1, aviso=1)),
 F("Why does the lowering matter so much?", **N(big='WHY THE LOWERING?', c=1)),
 F("Because when you lower slowly, the tendon is stretched under load for the whole movement, not just jolted for a split second.", **N(arte=[FULL('m_degrau', ja=1, pulso=[0.45, 0.78, 240])], zoom=1.14, foco=[860, 760], big='LONG TENSION · NOT A JOLT', bigy=1, c=1)),
 F("A review of the tendon studies found the same rule over and over. The load has to be heavy. The type of movement matters a lot less.", **N(obj=[dict(t='cartao', tit='BOHM ET AL. · 2015 · REVIEW', l=['what makes healthy tendons adapt', 'HEAVY load matters most'])])),
 F("Holding, lowering, lifting. If it's heavy enough and long enough, the tendon listens.", **N(lista=dict(it=['HOLDING', 'LOWERING', 'LIFTING'], auto=1, ok=1))),
 F("He started with both feet on the way down, and only moved to one foot after three weeks.", **N(arte=[FULL('m_degrau', ja=1)], zoom=1.08, big='3 WEEKS · THEN 1 FOOT', bigy=1, c=1)),
])

# ---------------- Virada (~65–70%) · o erro dos vídeos virais ----------------
B('virada', falas=[
 F("Now here's the part most tendon videos leave out.", **N(big='THE PART THEY LEAVE OUT', c=1, imp=1)),
 F("You've probably seen it online. Holds make you stronger than lifting. Just hold a position and your tendons turn to steel.", **N(arte=[FULL('c_extensora', ja=1)], zoom=1.06, big='JUST HOLD?', bigy=1, c=1)),
 F("That's half true.", p=0.2, **N(big='HALF TRUE', c=1)),
 F("Holds are great for pain. Holds can make tendons stiffer. But a hold that's too easy does almost nothing for the cable.", **N(cart=dict(it=[['HEAVY HOLD', 'hard to keep', 'WORKS', 'bom'], ['EASY HOLD', 'comfortable', 'ALMOST NOTHING', 'mau']]))),
 F("The wall hold works for his pain because it's hard. By forty five seconds his legs are shaking.", **N(arte=[FULL('m_parede', ja=1, treme=1)], zoom=1.12, big='SHAKING AT 45 s', bigy=1, c=1)),
 F("If you can hold it for three minutes while scrolling your phone, it stopped being tendon training a long time ago.", **N(big='3 MINUTES + PHONE?', sub='not TENDON TRAINING', c=1, aviso=1)),
 F("And a lot of those videos never tell you where a number comes from. Here, every study is on screen and in the description, so you can check it yourself.", **N(big='CHECK IT YOURSELF', sub='every study in the DESCRIPTION', c=1)),
 F("The rule from every study in this video is the same.", **N(big='THE RULE', c=1)),
 F("Heavy enough that you can't do it forever. Slow enough that the tendon feels it the whole time. And then rest.", **N(lista=dict(it=['HEAVY enough', 'SLOW enough', 'then REST'], auto=1, ok=1))),
 F("That's also why he didn't quit lifting completely. He quit lifting fast.", **N(arte=[FULL('m_split', ja=1)], zoom=1.08, big='HE QUIT LIFTING FAST', bigy=1, c=1)),
])

# ---------------- Exercício 4 · torção da toalha (cotovelo) ----------------
B('ex4_toalha', fonte='Tyler et al., 2010 · Journal of Shoulder and Elbow Surgery', falas=[
 F("Which brings us to the elbow, and exercise four.", **N(arte=[FULL('m_cafe', ja=1, pulso=[0.68, 0.63, 180])], zoom=1.1, big='4 · THE ELBOW', bigy=1, c=1)),
 F("That pain on the outside of the elbow when you grab a cup or turn a doorknob has a name. Tennis elbow. Most people who get it have never played tennis.", **N(big='TENNIS ELBOW', sub='most never played TENNIS', c=1)),
 F("It's a tendon problem, right where the forearm muscles that lift your wrist attach to the bone.", **N(arte=[FULL('m_cafe', ja=1, pulso=[0.68, 0.63, 240])], zoom=1.2, foco=[1300, 680], big='WHERE IT ATTACHES', bigy=1, c=1)),
 F("Grab a rolled up towel with both hands, arms straight out in front of you.", **N(arte=[FULL('m_toalha', ja=1)], zoom=1.04, big='GRAB A TOWEL', bigy=1, c=1)),
 F("Twist it hard, as if you're wringing out water. Then, slowly, let the sore side untwist, over about four seconds.", **N(arte=[FULL('m_toalha', ja=1, pulso=[0.31, 0.6, 170])], anel=dict(seg=4, txt='TWIST HARD · UNTWIST SLOW'))),
 F("It's a free version of an exercise tested in 2010 with a rubber bar.", **N(obj=[dict(t='cartao', tit='TYLER ET AL. · 2010', l=['21 people with chronic tennis elbow', 'usual therapy vs + slow wrist lowering'])])),
 F("Twenty one people with chronic tennis elbow. All got the usual therapy. Half also did this slow twist every day.", **N(cart=dict(it=[['USUAL THERAPY', 'only', '?', 'mau'], ['+ SLOW TWIST', 'every day', '?', 'bom']]))),
 F("The twist group improved much more. Less pain, less tenderness, and a stronger wrist.", **N(cart=dict(it=[['USUAL THERAPY', 'only', 'SOME', 'mau'], ['+ SLOW TWIST', 'every day', 'MUCH BETTER', 'bom']]))),
 F("Same pattern again. Not a quick squeeze. A long, controlled stretch of the tendon under load.", **N(arte=[FULL('m_toalha', ja=1, pulso=[0.31, 0.6, 230])], zoom=1.14, foco=[640, 640], big='SAME PATTERN', bigy=1, c=1)),
 F("Try to keep the sore elbow as straight as you can. Bending it takes the load off the exact spot you're trying to train.", **N(big='ELBOW STRAIGHT', sub='bent = load OFF the spot', c=1)),
 F("Three sets of fifteen. If the pain goes above a four out of ten during the set, twist softer.", **N(big='3 x 15', sub='pain above 4/10? twist SOFTER', c=1)),
])

# ---------------- Ciclo · o que esperar, semana a semana ----------------
B('linha_tempo', falas=[
 F("So what should you expect, and when?", **N(big='WHAT TO EXPECT', c=1)),
 F("The studies give a pretty clear timeline.", **N(obj=[dict(t='calend', x=1350, rot=['WEEK 1', 'WEEK 12'])], arte=[FULL('m_sala', ja=1)])),
 F("Weeks one and two: the pain gets quieter. That's mostly the wall hold and your nervous system, not new tendon.", **N(lista=dict(it=['WEEK 1–2 · pain QUIETER'], auto=1))),
 F("Weeks four to six: you feel stronger. Stairs feel lighter. That's your muscles and your nerves getting better at the job.", **N(lista=dict(it=['WEEK 1–2 · pain QUIETER', 'WEEK 4–6 · feel STRONGER'], auto=1))),
 F("Week twelve and beyond: this is when the cable itself starts to change. Stiffer. Thicker in some studies. Better at passing force.", **N(lista=dict(it=['WEEK 1–2 · pain QUIETER', 'WEEK 4–6 · feel STRONGER', 'WEEK 12+ · the CABLE changes'], auto=1, ok=1))),
 F("Notice the trap. The two things you can feel come first. The thing that actually protects you comes last.", **N(big='THE TRAP', sub='what you FEEL comes first', c=1, aviso=1)),
 F("Which is why most people quit right before it starts working.", p=0.2, **N(arte=[A('r_choque', 960, 600, 820)], zoom=1.06, big='QUIT RIGHT BEFORE IT WORKS', bigy=1, c=1)),
])

# ---------------- Ciclo · os 3 erros que trazem a dor de volta ----------------
B('erros', fonte='Silbernagel et al., 2007 · American Journal of Sports Medicine', falas=[
 F("Before you start, here are the three mistakes that bring the pain right back.", **N(big='3 MISTAKES', c=1, aviso=1)),
 F("Mistake one. Stopping when the pain stops.", **N(arte=[FULL('m_sala', ja=1)], zoom=1.06, big='1 · STOPPING TOO SOON', bigy=1, c=1)),
 F("The wall hold can make the pain fade in days. The cable underneath hasn't changed yet. That takes months.", **N(cart=dict(it=[['PAIN', 'fades in', 'DAYS', 'bom'], ['THE CABLE', 'changes in', 'MONTHS', 'mau']]))),
 F("Quit at week three, and the tendon is exactly as weak as before, just quieter.", **N(big='WEEK 3: QUIETER', sub='not STRONGER', c=1)),
 F("Mistake two. Waiting for zero pain.", **N(big='2 · WAITING FOR ZERO', c=1)),
 F("A Swedish team tested a simple rule with Achilles patients. Some pain during the exercise is fine, up to about five out of ten.", **N(obj=[dict(t='cartao', tit='SILBERNAGEL ET AL. · 2007', l=['Achilles patients kept training', 'pain up to 5/10 allowed'])])),
 F("What matters is the next morning. If the pain and stiffness are back to normal by then, the load was right.", **N(num=dict(ate=5, suf='/10', rot='max pain during the exercise'))),
 F("The patients who kept training with that rule did just as well as the ones who rested.", **N(cart=dict(it=[['REST', 'stop everything', 'SAME', 'mau'], ['KEEP TRAINING', 'pain ≤ 5/10', 'SAME + ACTIVE', 'bom']]))),
 F("So you're not looking for no pain. You're looking for pain that settles overnight.", **N(big='SETTLES OVERNIGHT', c=1)),
 F("Mistake three. Doing all four exercises hard, every day.", **N(big='3 · ALL OUT, EVERY DAY', c=1)),
 F("That's the guy from the gym again, just in a living room. The cables never get their three days.", p=0.2, **N(arte=[FULL('m_supino', ja=1)], zoom=1.06, big='NO 3 DAYS', bigy=1, c=1)),
])

# ---------------- Protocolo · a semana dele ----------------
B('semana', falas=[
 F("So here's his week. The whole thing takes about twenty minutes a day.", **N(arte=[FULL('m_sala', ja=1)], zoom=1.04, big='HIS WEEK · 20 MIN', bigy=1, c=1)),
 F("Every day: the wall hold. Five times forty five seconds. And the towel twist.", **N(lista=dict(it=['EVERY DAY', 'WALL HOLD · 5 x 45 s', 'TOWEL TWIST · 3 x 15'], auto=1))),
 F("Monday, Wednesday, Friday: slow split squats and slow heel drops.", **N(obj=[dict(t='calend', x=1350, rot=['MON', 'WED', 'FRI'])], arte=[FULL('m_sala', ja=1)])),
 F("Tuesday and Thursday the cables rest. That's not lazy. That's the part where they come out ahead.", **N(big='TUE + THU: REST', sub='the cables COME OUT AHEAD', c=1)),
 F("And when the wall hold gets easy, he does it on one leg, with the other foot just off the floor.", **N(big='EASY?', sub='ONE LEG', c=1)),
 F("And one rule he never breaks. He adds load slower than his muscles want to.", **N(arte=[FULL('m_sala', ja=1, pulso=[0.5, 0.5, 160])], zoom=1.08, big='SLOWER THAN HE WANTS', bigy=1, c=1)),
 F("His muscles felt ready to go heavier after two weeks. His tendons needed months.", **N(cart=dict(it=[['MUSCLES', 'feel ready', '2 WEEKS', 'bom'], ['TENDONS', 'actually ready', 'MONTHS', 'mau']]))),
 F("Every study here lasted at least twelve weeks. That's the minimum, not the finish line.", **N(num=dict(ate=12, suf=' WEEKS', rot='the MINIMUM'))),
 F("One warning. If a tendon is swollen, hot, or has hurt for more than a few weeks, get it checked before you load it.", **N(big='SWOLLEN · HOT · WEEKS?', sub='get it CHECKED first', c=1, aviso=1)),
])

# ---------------- Resumo rápido dos 4 ----------------
B('resumo', falas=[
 F("Quick recap of the four, so you can screenshot this.", **N(big='THE 4 · SCREENSHOT THIS', c=1)),
 F("One. The wall hold, for knee pain. Five times forty five seconds, every day.", **N(arte=[FULL('m_parede', ja=1)], zoom=1.04, big='1 · WALL HOLD · 5 x 45 s', bigy=1, c=1)),
 F("Two. The slow split squat, to rebuild the knee tendon. Three seconds down, three up, three days a week.", **N(arte=[FULL('m_split', ja=1)], zoom=1.04, big='2 · SLOW SPLIT SQUAT · 3/3', bigy=1, c=1)),
 F("Three. Slow heel drops, for the Achilles. Up on two, down on one.", **N(arte=[FULL('m_degrau', ja=1)], zoom=1.04, big='3 · HEEL DROPS · UP 2 · DOWN 1', bigy=1, c=1)),
 F("Four. The towel twist, for the elbow. Twist hard, untwist slow.", **N(arte=[FULL('m_toalha', ja=1)], zoom=1.04, big='4 · TOWEL TWIST', bigy=1, c=1)),
 F("Heavy enough to be hard. Slow enough to feel it. And then rest.", p=0.2, **N(lista=dict(it=['HEAVY', 'SLOW', 'REST'], auto=1, ok=1))),
])

# ---------------- Fecho (≥85%) · teste + CTA ----------------
B('final', falas=[
 F("Want a quick check on your own tendons?", **N(arte=[FULL('m_parede', ja=1)], zoom=1.06, big='YOUR TENDONS?', bigy=1, c=1)),
 F("Do the wall hold right now. Knees at a right angle. Time it until your legs shake.", **N(arte=[FULL('m_parede', ja=1, treme=1)], anel=dict(seg=45, txt='WALL HOLD · until you SHAKE'))),
 F("Comment your age and your time. And tell me which of the four you need most. Knee, Achilles, or elbow.", **N(lista=dict(it=['your AGE', 'your TIME', 'KNEE · ACHILLES · ELBOW?'], auto=1))),
 F("He didn't get stronger by building more muscle. He got stronger by fixing what holds it on.", **N(arte=[FULL('c_corda', ja=1, pulso=[0.6, 0.58, 220])], zoom=1.08, foco=[1100, 480], big='FIX WHAT HOLDS IT ON', bigy=1, c=1)),
 F("If you want to stay strong when everyone your age starts breaking, subscribe. That's all this channel is about.", p=0.6, **N(arte=[FULL('c_corda', ja=1)], zoom=1.1, big='STAY STRONG', bigy=1, c=1, obj=[dict(t='inscrever')])),
])

os.makedirs('public/snb/v11', exist_ok=True)
json.dump(R, open('public/snb/v11/roteiro.json', 'w'), indent=1, ensure_ascii=False)
print(len(R), 'blocos', sum(len(b['falas']) for b in R), 'falas', sum(len(f['txt'].split()) for b in R for f in b['falas']), 'palavras')
