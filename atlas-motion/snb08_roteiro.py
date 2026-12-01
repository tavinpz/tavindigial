# Gera public/snb/v08/roteiro.json do Strong Not Big #08 "Tendon Training vs Lifting After 40" (doc 106).
import json, os
def F(txt, p=0, **v): return {'txt': txt, 'p': p, 'v': v}
LIMPA = dict(icone=None, big=None, sub=None, num=None, lista=None, cart=None, rank=None, barras=None, anel=None, brilho=None, figs=None, mao=None,
             aviso=None, bigy=None, c=None, obj=None, face=None, zoom=None, foco=None, arte=None)
def N(**v): return {**LIMPA, **v}
def A(s, x=520, h=860, base=1040, **o): return dict(s=s, x=x, h=h, base=base, **o)
FULL = lambda s, **o: dict(s=s, x=960, h=1080, base=1080, ar=1.78, **o)
DIR = 'snb/v08/a'
R = []
def B(cena, falas, fonte=None): R.append({'cena': cena, 'et': None, 'fonte': fonte, 'dir': DIR, 'falas': falas})

B('gancho', falas=[
 F("Two men. Same weight. One is lifting it. One is just holding it.", **N(arte=[FULL('c_duelo', ja=1, treme=1)], zoom=1.06, big='LIFT · OR HOLD?', bigy=1, c=1)),
 F("After forty, only one of them is training the part of the body that actually decides how strong you stay.", **N(arte=[FULL('c_duelo', ja=1, pulso=[0.72, 0.45, 200])], zoom=1.14, foco=[1380, 480], big='ONLY ONE', bigy=1, c=1)),
])
B('estudo74', fonte='Reeves, Maganaris & Narici, 2003 · Journal of Physiology', falas=[
 F("In 2003, scientists put men and women around seventy four years old on a leg machine for fourteen weeks.", **N(obj=[dict(t='cartao', tit='REEVES ET AL. · 2003', l=['men and women · ~74 years old', '14 weeks on a leg machine'])])),
 F("Their knee tendons got about sixty five percent stiffer.", **N(num=dict(ate=65, suf='%', rot='stiffer knee tendons · in 14 weeks'))),
 F("At seventy four.", p=0.3, **N(arte=[FULL('c_74', ja=1, pulso=[0.25, 0.55, 200])], imp=1, zoom=1.12, foco=[560, 560], big='AT 74', bigy=1, c=1)),
])
B('aposta', falas=[
 F("That matters, because after forty the thing that quits first is usually not the muscle.", **N(arte=[A('r_flex', 520, 820)], big='AFTER 40', sub='the MUSCLE is not what quits')),
 F("It's the tendon. The cable between muscle and bone.", **N(arte=[A('r_corrente', 520, 960, fade=1, pulso=[0.2, 0.86, 120])], big='THE TENDON', sub='muscle → CABLE → bone')),
 F("It gets softer with age, it stretches more under load, and that is where the knee pain, the elbow pain and the torn Achilles come from.", **N(arte=[FULL('c_74', ja=1, pulso=[0.75, 0.6, 180])], zoom=1.16, foco=[1380, 600], big='KNEES · ELBOWS · ACHILLES', bigy=1, c=1)),
 F("So the real question is not lifting or holding.", **N(big='NOT LIFT OR HOLD', c=1)),
 F("It's which one tells your tendons to get stronger. And the answer is not the one the internet keeps selling you.", **N(arte=[A('h_aponta', 520, 940)], big='WHAT TELLS', sub='your TENDONS to grow?')),
])
B('rigidez', fonte='Reeves, Maganaris & Narici, 2003 · Journal of Physiology', falas=[
 F('First, what does a "strong" tendon even mean?', **N(big='A STRONG TENDON?', c=1)),
 F("Scientists measure stiffness. How much the tendon stretches when the muscle pulls on it.", **N(big='STIFFNESS', sub='how much it STRETCHES', c=1)),
 F("A soft tendon stretches a lot. A stiff tendon stretches a little.", **N(cart=dict(it=[['SOFT', 'same pull', 'STRETCHES A LOT', 'mau'], ['STIFF', 'same pull', 'STRETCHES A LITTLE', 'bom']]))),
 F("Stiff sounds bad. For a tendon it's the opposite.", **N(big='STIFF = GOOD', c=1, imp=1)),
 F("A stiffer tendon passes force to the bone faster, so you are quicker to catch yourself when you trip.", **N(arte=[A('h_lado', 520, 900, pulso=[0.5, 0.62, 140])], big='FASTER FORCE', sub='you CATCH yourself')),
 F("And it is further away from the point where it fails.", **N(arte=[A('r_dor', 520, 760)], big='FURTHER FROM', sub='the BREAKING point')),
 F("In that study, before training, the tendon stretched almost five millimeters at full effort.", **N(barras=dict(it=[['BEFORE', 4.7, 'verm']], un=' mm'))),
 F("After fourteen weeks, under even more force, it stretched less than three.", **N(barras=dict(it=[['BEFORE', 4.7, 'verm'], ['AFTER 14 WEEKS', 2.9, 'verde']], un=' mm'))),
 F("And here is what nobody mentions.", **N(big='NOBODY MENTIONS THIS', c=1)),
 F("What they did was not a special tendon program.", **N(arte=[FULL('c_74', ja=1)], zoom=1.08, foco=[560, 540], big='NOT A TENDON PROGRAM', bigy=1, c=1)),
 F("Leg press and leg extension. Two sets of about ten reps. Heavy. Three times a week.", **N(lista=dict(it=['LEG PRESS + LEG EXTENSION', '2 sets × ~10 · HEAVY', '3 times a WEEK'], auto=1))),
 F("They lifted.", p=0.2, **N(big='THEY LIFTED', c=1, imp=1)),
 F("So round one goes to lifting. But there is a catch.", **N(cart=dict(it=[['LIFTING', 'round 1', 'WINS', 'bom'], ['HOLDING', 'round 1', '?', 'mau']]))),
])
B('kubo', fonte='Kubo, Kanehisa & Fukunaga, 2001 · Journal of Physiology', falas=[
 F("In 2001, a team in Japan did something clever.", **N(arte=[FULL('c_pernas', ja=1)], zoom=1.04, big='JAPAN · 2001', bigy=1, c=1)),
 F("Eight young men trained one leg one way and the other leg another way. Same machine, same weight. Seventy percent of their max.", **N(obj=[dict(t='cartao', tit='KUBO ET AL. · 2001', l=['8 men · one leg each way', 'same machine · same weight · 70% of max'])])),
 F("One leg did short squeezes. One second on, two seconds off. Fifty times. Three sets.", **N(arte=[FULL('c_pernas', ja=1)], zoom=1.2, foco=[860, 760], big='LEG A: 1 SECOND × 50', bigy=1, c=1)),
 F("The other leg did long holds. Twenty seconds. Four sets.", **N(arte=[FULL('c_pernas', ja=1, pulso=[0.55, 0.48, 160])], zoom=1.2, foco=[1180, 560], big='LEG B: 20 SECONDS × 4', bigy=1, c=1)),
 F("Twelve weeks. Four days a week.", **N(obj=[dict(t='calend', x=1350, rot=['WEEK 1', 'WEEK 12'])], arte=[A('h_cruz', 520, 920)])),
 F("Strength went up the same in both legs. About a third.", **N(barras=dict(it=[['1 SECOND', 32, 'cinza'], ['20 SECONDS', 34, 'cinza']], un='% strength'))),
 F("Muscle size, the same. Around seven percent.", **N(barras=dict(it=[['1 SECOND', 7.4, 'cinza'], ['20 SECONDS', 7.6, 'cinza']], un='% muscle'))),
 F("If you only looked in the mirror, you would say both methods worked equally.", **N(arte=[A('r_espelho', 520, 960, fade=1)], big='THE MIRROR SAYS:', sub='SAME RESULT')),
 F("Then they looked at the tendon.", p=0.2, **N(big='THEN: THE TENDON', c=1)),
 F("The short-squeeze leg: a small change the scientists couldn't even call real.", **N(barras=dict(it=[['1 SECOND', 17, 'cinza']], un='% ≈ not significant'))),
 F("The long-hold leg: the tendon got roughly fifty seven percent stiffer.", **N(barras=dict(it=[['1 SECOND', 17, 'cinza'], ['20 SECONDS', 57, 'verm']], un='% stiffer', nota='≈ +57%'))),
 F("Same weight. Same strength gain. Same muscle.", **N(lista=dict(it=['same WEIGHT', 'same STRENGTH', 'same MUSCLE'], auto=1, ok=1))),
 F("Completely different tendon.", p=0.2, **N(arte=[FULL('c_pernas', ja=1, pulso=[0.6, 0.5, 220])], imp=1, zoom=1.18, foco=[1180, 540], big='DIFFERENT TENDON', bigy=1, c=1)),
 F("So round two goes to holding. And now we have a problem. Because lifting just won round one.", **N(cart=dict(it=[['LIFTING', 'round 1', 'WINS', 'bom'], ['HOLDING', 'round 2', 'WINS', 'bom']]))),
])
B('arampatzis', fonte='Arampatzis, Karamanidis & Albracht, 2007 · Journal of Experimental Biology', falas=[
 F("To understand who really wins, you need one more experiment.", **N(big='ONE MORE TEST', c=1)),
 F("In 2007, researchers in Germany trained the Achilles tendon of one leg hard and the other leg light, with the exact same total amount of work.", **N(obj=[dict(t='cartao', tit='ARAMPATZIS ET AL. · 2007', l=['Achilles: one leg HARD, one leg LIGHT', 'same total work · 14 weeks'])])),
 F("The light leg stretched its tendon about three percent on every rep.", **N(barras=dict(it=[['LIGHT', 2.9, 'cinza']], un='% stretch per rep'))),
 F("The hard leg, about four and a half.", **N(barras=dict(it=[['LIGHT', 2.9, 'cinza'], ['HARD', 4.6, 'verm']], un='% stretch per rep'))),
 F("After fourteen weeks, only the hard leg changed. Stiffer tendon. More tendon.", **N(cart=dict(it=[['LIGHT LEG', '14 weeks', 'NO CHANGE', 'mau'], ['HARD LEG', '14 weeks', 'STIFFER · BIGGER', 'bom']]))),
 F("The light leg? Nothing. The authors said that kind of load was basically no more than walking around all day.", **N(arte=[A('h_lado', 520, 900)], big='LIGHT LOAD', sub='= just WALKING AROUND')),
 F("That's the rule your tendon follows.", **N(big='THE RULE', c=1, imp=1)),
 F("It does not count reps. It does not care about the pump.", **N(lista=dict(it=["doesn't count REPS", "doesn't care about the PUMP"], auto=1, x=1))),
 F("It only reacts when the load is heavy enough to stretch it past a line.", **N(arte=[A('r_corrente', 520, 960, fade=1, pulso=[0.2, 0.86, 140], treme=1)], big='PAST A LINE', sub='or NOTHING happens')),
 F("Below that line, you can train for years and your tendons stay exactly where they are.", **N(big='BELOW THE LINE', sub='YEARS of nothing', c=1)),
 F("Which is the most common way people over forty train.", **N(arte=[A('r_flex2', 520, 820)], big='HOW MOST PEOPLE', sub='over 40 TRAIN')),
 F('Light weights. High reps. Fast. To be "safe".', **N(lista=dict(it=['LIGHT weights', 'HIGH reps', 'FAST'], auto=1, x=1))),
 F("It feels like tendon care. For the tendon, it's nothing.", p=0.2, **N(big="FOR THE TENDON:", sub='NOTHING', c=1)),
])
B('idade', fonte='Epro et al., 2017 · Journal of Experimental Biology', falas=[
 F("So if you're over forty, maybe over sixty, you are probably thinking: my tendons are old, this is for young guys.", **N(arte=[A('h_sentado', 960, 700, 1000)], big='TOO OLD?', bigy=1, c=1)),
 F("That's exactly what researchers wanted to check.", **N(big='THEY CHECKED', c=1)),
 F("In 2017 a group took women aged sixty to seventy five and gave them fourteen weeks of heavy, high-strain calf training.", **N(obj=[dict(t='cartao', tit='EPRO ET AL. · 2017', l=['women aged 60 to 75', '14 weeks · heavy, high-strain calf training'])])),
 F("Their Achilles tendons got stiffer. The material of the tendon itself changed, not just the size.", **N(arte=[A('h_pontas', 520, 940, pulso=[0.5, 0.86, 140])], big='STIFFER', sub='the MATERIAL changed')),
 F("The authors' conclusion was simple. The aging Achilles tendon still responds to loading.", **N(big='OLD TENDONS', sub='still RESPOND', c=1)),
 F("Two studies. Two different tendons. People in their sixties and seventies.", **N(cart=dict(it=[['AGE ~74', 'knee tendon', '+65% STIFFER', 'bom'], ['AGE 60–75', 'Achilles', 'STIFFER', 'bom']]))),
 F("Same answer. Heavy load in. Stronger tendon out.", **N(big='HEAVY IN', sub='STRONGER OUT', c=1, imp=1)),
 F("Your tendons are not too old. They're just underloaded.", p=0.2, **N(arte=[FULL('c_74', ja=1, pulso=[0.25, 0.55, 220])], zoom=1.1, foco=[560, 560], big='NOT TOO OLD · UNDERLOADED', bigy=1, c=1)),
 F("And underloading is the normal path after forty.", **N(big='THE NORMAL PATH', c=1)),
 F("You sit more. You stop jumping, sprinting, carrying heavy things.", **N(lista=dict(it=['no JUMPING', 'no SPRINTING', 'no CARRYING'], auto=1, lado=1, x=1), arte=[A('h_sentado', 520, 700, 1000)])),
 F("Your tendons only get the load of walking around, which, as the German study showed, is not enough to change them.", **N(arte=[A('h_lado', 520, 900)], big='JUST WALKING', sub='NOT ENOUGH')),
 F("So they slowly get softer, not because of your birthday, but because nothing is asking them to stay stiff.", **N(big='NOT YOUR BIRTHDAY', sub='nothing ASKS them', c=1)),
 F("The good news is that the same rule works in reverse.", **N(big='THE GOOD NEWS', c=1)),
 F("Give them a reason, and they still answer.", **N(arte=[A('h_cruz', 520, 920, pulso=[0.5, 0.86, 120])], big='GIVE THEM A REASON')),
])
B('erros', falas=[
 F("So why do so many people over forty lift for years and still end up with sore knees and elbows?", **N(arte=[A('r_dor', 520, 760)], big='LIFT FOR YEARS', sub='still SORE KNEES')),
 F("Usually it's one of three mistakes.", **N(big='3 MISTAKES', c=1)),
 F("Mistake one. Bouncing.", **N(arte=[FULL('c_duelo', ja=1, treme=1)], imp=1, zoom=1.18, foco=[520, 480], big='1 · BOUNCING', bigy=1, c=1)),
 F("The heavy part of the rep is the bottom, and that's exactly where most people bounce and rush.", **N(arte=[A('r_supino', 960, 640, 900)], zoom=1.06, big='THE BOTTOM', sub='where they BOUNCE', bigy=1, c=1)),
 F("The tendon gets a quick jolt instead of long tension. Spike, not signal.", **N(big='SPIKE', sub='not SIGNAL', c=1)),
 F("Mistake two. On and off.", **N(big='2 · ON AND OFF', c=1)),
 F("Three weeks of training, two weeks off, back to the old weight.", **N(obj=[dict(t='calend', x=1350, rot=['WEEK 1', 'WEEK 5'])], arte=[A('h_sentado', 520, 700, 1000)])),
 F("Every study here ran at least twelve weeks without stopping. Tendons are slow. If you keep restarting, they never get to the part where they change.", **N(num=dict(ate=12, suf='+', rot='weeks without stopping · every study here'))),
 F("Mistake three. Adding weight at the speed of your muscles.", **N(big='3 · TOO FAST', sub='weight at MUSCLE speed', c=1)),
 F("Your muscles feel ready in a couple of weeks. Your tendons need months to catch up.", **N(cart=dict(it=[['MUSCLES', 'feel ready', 'WEEKS', 'bom'], ['TENDONS', 'catch up', 'MONTHS', 'mau']]))),
 F("So the weight goes up, the tendon hasn't changed yet, and that's when the pain starts.", **N(arte=[A('r_dor', 520, 760)], imp=1, big='THEN THE PAIN')),
 F("Slow reps, no breaks, small jumps. Boring. And exactly what the research rewards.", **N(lista=dict(it=['SLOW reps', 'NO breaks', 'SMALL jumps'], auto=1, ok=1))),
])
B('virada', falas=[
 F("So who wins? Lifting or tendon training?", **N(arte=[FULL('c_duelo', ja=1)], zoom=1.06, big='WHO WINS?', bigy=1, c=1)),
 F("Look at what actually happened in each study.", **N(big='LOOK AGAIN', c=1)),
 F("The seventy four year olds lifted, and their tendons got stronger, because the weight was heavy.", **N(cart=dict(it=[['AGE ~74', 'they LIFTED', 'HEAVY', 'bom'], ['', '', '', 'bom']]))),
 F("The Japanese men held, and the tendon changed most when the heavy effort lasted twenty seconds instead of one.", **N(cart=dict(it=[['AGE ~74', 'they LIFTED', 'HEAVY', 'bom'], ['JAPAN', 'they HELD', 'HEAVY + LONG', 'bom']]))),
 F("The German study: same work, but only the heavy side changed.", **N(big='GERMANY', sub='only the HEAVY side', c=1)),
 F("The winner was never lifting or holding.", p=0.2, **N(big='NOT LIFT · NOT HOLD', c=1)),
 F("The winner was heavy and slow.", p=0.3, **N(arte=[FULL('c_duelo', ja=1, pulso=[0.72, 0.45, 240])], imp=1, zoom=1.2, foco=[1380, 480], big='HEAVY + SLOW', bigy=1, c=1)),
 F("Long, hard tension on the tendon. Whether you get it from a slow rep or a hold doesn't matter much.", **N(big='LONG · HARD TENSION', sub='slow rep OR hold', c=1)),
 F("Fast and light loses either way.", **N(arte=[A('r_choque', 960, 600, 820)], zoom=1.06, big='FAST + LIGHT LOSES', bigy=1, c=1)),
 F("Which means you don't need to quit lifting. You need to change how you lift.", **N(arte=[A('h_supino', 960, 760, 960, pulso=[0.42, 0.35, 150])], zoom=1.04, big='CHANGE HOW YOU LIFT', bigy=1, c=1)),
])
B('protocolo', falas=[
 F("Here's how to turn your normal lifts into tendon training.", **N(arte=[A('h_aponta', 520, 940)], big='YOUR LIFTS', sub='→ TENDON TRAINING')),
 F("One. Pick a weight you could lift about eight to ten times.", **N(big='1 · AN 8–10 REP WEIGHT', c=1)),
 F("Two. Lower it in three or four seconds. Then, on the last rep, stop halfway and hold it for twenty seconds.", **N(arte=[A('h_supino', 960, 760, 960, pulso=[0.42, 0.35, 150])], anel=dict(seg=20, txt='LAST REP · stop HALFWAY · 20 s'))),
 F("Three. One or two exercises per area that hurts. Split squats or leg press for knees. Calf raises held at the top for the Achilles. Slow rows or hangs for elbows.", **N(lista=dict(it=['KNEES · split squat / leg press', 'ACHILLES · calf raise HOLD', 'ELBOWS · slow rows / HANGS'], auto=1))),
 F("Four. Do it two to four times a week, and give it at least twelve to fourteen weeks. That's how long every study here lasted.", **N(obj=[dict(t='calend', x=1350, rot=['WEEK 1', 'WEEK 14'])], arte=[A('h_cruz', 520, 920)])),
 F("So a normal week could look like this.", **N(big='A NORMAL WEEK', c=1)),
 F("Monday: slow split squats, last rep held for twenty seconds. Slow rows, last rep held.", **N(arte=[A('h_agacha', 520, 880, pulso=[0.5, 0.62, 140])], big='MONDAY', sub='split squats · ROWS · hold')),
 F("Wednesday: calf raises, up in one second, down in four, last rep held at the top. A dead hang for as long as you can.", **N(arte=[A('h_pontas', 520, 940, pulso=[0.5, 0.86, 120])], big='WEDNESDAY', sub='CALVES · dead HANG')),
 F("Friday: repeat Monday.", **N(big='FRIDAY', sub='repeat MONDAY', c=1)),
 F("That's it. Fifteen to twenty minutes on top of whatever else you do.", **N(num=dict(ate=20, suf=' min', rot='on top of what you already do'))),
 F("Your muscles will barely notice. Your tendons will.", **N(arte=[A('h_cruz', 520, 920, pulso=[0.5, 0.86, 140])], big='TENDONS', sub='WILL NOTICE')),
 F("And if a tendon already hurts for weeks, get it checked before you load it heavy.", **N(big='HURTS FOR WEEKS?', sub='get it CHECKED first', c=1, aviso=1)),
])
B('final', falas=[
 F("Want a quick check on your Achilles?", **N(arte=[A('h_aponta', 960, 960)], zoom=1.06, foco=[960, 400], big='YOUR ACHILLES?', bigy=1, c=1)),
 F("Stand on one leg on a step and do slow calf raises, all the way up, all the way down, until you can't.", **N(arte=[A('h_pontas', 520, 940, pulso=[0.5, 0.86, 120])], big='ONE LEG · SLOW', sub='calf raises until you CAN\'T')),
 F("Comment your age and how many you got.", **N(arte=[A('h_pontas', 520, 940)], big='AGE + REPS', sub='in the COMMENTS')),
 F("Same weight. Same age.", **N(arte=[FULL('c_duelo', ja=1)], zoom=1.04, big='SAME WEIGHT · SAME AGE', bigy=1, c=1)),
 F("One trained his muscles. The other trained what holds them on.", p=0.3, **N(arte=[FULL('c_duelo', ja=1, pulso=[0.72, 0.45, 220])], zoom=1.14, foco=[1380, 480], big='WHAT HOLDS THEM ON', bigy=1, c=1)),
 F("If you want to stay strong when everyone your age starts breaking, subscribe. That's all this channel is about.", p=0.6, **N(arte=[FULL('c_74', ja=1, pulso=[0.25, 0.55, 200])], zoom=1.08, foco=[560, 560], big='STAY STRONG', bigy=1, c=1, obj=[dict(t='inscrever')])),
])

os.makedirs('public/snb/v08', exist_ok=True)
json.dump(R, open('public/snb/v08/roteiro.json', 'w'), indent=1, ensure_ascii=False)
print(len(R), 'blocos', sum(len(b['falas']) for b in R), 'falas', sum(len(f['txt'].split()) for b in R for f in b['falas']), 'palavras')
