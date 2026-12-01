# Gera legenda .srt (grafia escrita) e capítulos a partir do tempos.json do #06
import json, re, os
AQUI = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(AQUI, '..', 'atlas-motion', 'public', 'lj60', 'tempos.json')))
ESC = [(r'Learjet sixty', 'Learjet 60'), (r'Learjet twenty three', 'Learjet 23'), (r'N T S B', 'NTSB'), (r'twenty seven thousand feet', '27,000 feet'), (r'twenty two thousand feet', '22,000 feet'),
       (r'ten thousand feet', '10,000 feet'), (r'Then twenty thousand', 'Then 20,000'), (r'forty one thousand feet', '41,000 feet'), (r'five hundred and seventy knots', '570 knots'),
       (r'thirty seven and forty three thousand feet', '37,000 and 43,000 feet'), (r'point eight one', '0.81'), (r'point seven eight', '0.78'), (r'nineteen sixties', '1960s'),
       (r'two hundred and fifty miles per hour', '250 mph'), (r'three hundred miles per hour', '300 mph'), (r'sixty degree', '60-degree'), (r'two and a half G', '2.5 G'),
       (r'fifty percent', '50%'), (r'nineteen fifty nine and nineteen sixty', '1959 and 1960'), (r'one point three and three point eight miles', '1.3 and 3.8 miles'), (r'two and a half miles', '2.5 miles'),
       (r'T tail', 'T-tail'), (r'nose up', 'nose-up'), (r'flutter free', 'flutter-free'), (r'Two G', '2 G'), (r'November first', 'November 1')]
def esc(t):
    for a, b in ESC: t = re.sub(a, b, t)
    return t
def ts(s):
    h = int(s // 3600); m = int(s % 3600 // 60); x = s % 60
    return f'{h:02d}:{m:02d}:{int(x):02d},{int(round((x - int(x)) * 1000)):03d}'.replace(',1000', ',999')
linhas = []; n = 1
for b in T['blocos']:
    for f in b['falas']:
        linhas.append(f"{n}\n{ts(f['t'])} --> {ts(f['t'] + f['d'] + 0.15)}\n{esc(f['txt'])}\n"); n += 1
open(os.path.join(AQUI, 'cw006-learjet60.en.srt'), 'w').write('\n'.join(linhas))
CAP = {'gancho': 'The fall', 'aposta': 'What we can say', 'rota': 'The flight', 'profundor': 'The piece found miles away', 'virada1': 'Cause or result?', 'corner': 'The coffin corner',
       'turbulencia': 'Turbulence and ice', 'tuck': 'Mach tuck', 'numeros': 'The descent numbers', 'banco': 'The 60-degree bank', 'carga': 'Speed squared', 'flutter': 'Flutter',
       'virada2': 'The distance clue', 'caixa': 'The recorder', 'fecho': 'What we know so far'}
for b in T['blocos']:
    if b['cena'] in CAP:
        s = 0 if b['cena'] == 'gancho' else b['ini']; print(f"{int(s//60):02d}:{int(s%60):02d} {CAP[b['cena']]}")
