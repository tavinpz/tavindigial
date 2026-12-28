#!/usr/bin/env python3
# Anúncios "mistura": abre com a pessoa falando (clipe do Flow dublado com a voz nova) e segue com o corpo narrado.
import subprocess, json, os, sys
aqui = os.path.dirname(os.path.abspath(__file__)); os.chdir(aqui)
def ff(*a): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + list(a), check=True)
os.makedirs('mix', exist_ok=True)
W = ['-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le']
# 1) dublagem: cada frase da voz nova é esticada para o tempo em que a boca mexe no clipe
DUB = {  # clipe: (arquivo da voz, duração do trecho, [(ini, fim na voz, começo no trecho, duração alvo)])
 'B1': ('voz/dub-beto.wav', 4.5, [(0.00, 1.33, 0.067, 1.35), (1.53, 2.58, 1.867, 1.15)]),
 'L1': ('voz/dub-livia.wav', 4.0, [(0.00, 1.17, 0.192, 1.10), (1.52, 2.42, 1.772, 0.72), (2.53, 3.80, 2.792, 1.12)]),
 'L5': ('voz/dub-livia.wav', 3.9167, [(4.11, 5.98, 0.217, 1.90), (6.21, 7.15, 2.467, 1.08)]),
}
for c, (arq, dur, fr) in DUB.items():
    f = ''; rot = ''
    for i, (a, b, pos, alvo) in enumerate(fr):
        f += '[0:a]atrim=%.2f:%.2f,asetpts=PTS-STARTPTS,atempo=%.4f,afade=t=in:d=0.01,adelay=%d:all=1[s%d];' % (a, b, (b - a) / alvo, round(pos * 1000), i); rot += '[s%d]' % i
    f += 'anoisesrc=color=pink:amplitude=0.006:r=24000,atrim=0:%.4f[nz];%s[nz]amix=inputs=%d:normalize=0:duration=longest,atrim=0:%.4f,loudnorm=I=-15:TP=-1.5:LRA=11[a]' % (dur, rot, len(fr) + 1, dur)
    ff('-i', arq, '-filter_complex', f, '-map', '[a]', '-t', '%.4f' % dur, *W, 'mix/dub-%s.wav' % c)
# 2) legenda dos três trechos numa tira só (B1 em 0, L1 em 4,5, L5 em 8,5)
LEG = [[0.03, 1.50, 'Três dias|jogando cloro.', 1090], [1.83, 3.10, 'Olha a cor|disso aqui.', 1090],
       [4.66, 5.88, 'Para de|jogar cloro.', 1090], [6.24, 7.05, 'Ele tá aí.', 1090], [7.26, 8.46, 'Só não tá|trabalhando.', 1090],
       [8.68, 10.70, 'Faz o teste grátis|da sua piscina.', 1090], [10.93, 12.15, 'Tá no link|aqui embaixo.', 1090]]
T = {k: float(i) for i, k in enumerate(['s1', 's2', 's3', 's4', 's5', 's6', 's7', 's8', 's9', 's10'])}; T['fim'] = 12.42
json.dump({'T': T, 'LEG': LEG, 'clausulas': {}}, open('mix/leg.json', 'w'), ensure_ascii=False)
subprocess.run([sys.executable, 'v3.py', 'mix/leg.json'], check=True)
subprocess.run([sys.executable, 'filmar3.py', 'leg', '12.42'], check=True)
S = 'scale=1080:1920:flags=lanczos,fps=30,format=yuv420p'
ff('-i', 'clipes/B1.mp4', '-i', 'clipes/L1.mp4', '-i', 'clipes/L5.mp4', '-framerate', '30', '-i', 'sai/q-leg3/%04d.png', '-filter_complex',
   '[0:v]trim=start_frame=8:end_frame=116,setpts=PTS-STARTPTS,%s[a];[1:v]trim=start_frame=23:end_frame=119,setpts=PTS-STARTPTS,%s[b];[2:v]trim=start_frame=26:end_frame=120,setpts=PTS-STARTPTS,%s[c];[a][b][c]concat=n=3:v=1:a=0[v0];[v0][3:v]overlay=0:0:eof_action=pass[v]' % (S, S, S),
   '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', 'mix/tira.mp4')
for c, (ini, dur) in {'B1': (0, 4.5), 'L1': (4.5, 4.0), 'L5': (8.5, 3.9167)}.items():
    ff('-ss', '%.4f' % ini, '-t', '%.4f' % dur, '-i', 'mix/tira.mp4', '-i', 'mix/dub-%s.wav' % c, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-t', '%.4f' % dur, 'mix/%sx.mp4' % c)
print('trechos prontos')
