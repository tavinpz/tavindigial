#!/usr/bin/env python3
# Refaz a dublagem com silêncios explícitos (sem depender de atraso) e remonta os três trechos.
import subprocess, os
aqui = os.path.dirname(os.path.abspath(__file__)); os.chdir(aqui)
def ff(*a): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + list(a), check=True)
DUB = {
 'B1': ('voz/dub-beto.wav', 4.5, [(0.00, 1.33, 0.067, 1.35), (1.53, 2.58, 1.867, 1.15)]),
 'L1': ('voz/dub-livia.wav', 4.0, [(0.00, 1.17, 0.192, 1.10), (1.52, 2.42, 1.772, 0.72), (2.53, 3.80, 2.792, 1.12)]),
 'L5': ('voz/dub-livia.wav', 3.9333, [(4.11, 5.98, 0.0, 2.05), (6.21, 7.15, 2.467, 1.08)]),
}
for c, (arq, dur, fr) in DUB.items():
    f = ''; rot = ''; t = 0.0; n = 0
    for i, (a, b, pos, alvo) in enumerate(fr):
        f += 'anullsrc=r=48000:cl=mono,atrim=0:%.4f[z%d];' % (max(0.001, pos - t), i)
        f += '[0:a]atrim=%.2f:%.2f,asetpts=PTS-STARTPTS,aresample=48000,atempo=%.4f,afade=t=in:d=0.01,aformat=channel_layouts=mono[s%d];' % (a, b, (b - a) / alvo, i)
        rot += '[z%d][s%d]' % (i, i); n += 2; t = pos + alvo
    f += 'anullsrc=r=48000:cl=mono,atrim=0:%.4f[zf];%s[zf]concat=n=%d:v=0:a=1[fala];' % (max(0.001, dur - t), rot, n + 1)
    f += 'anoisesrc=color=pink:amplitude=0.006:r=48000,atrim=0:%.4f[nz];[fala][nz]amix=inputs=2:normalize=0:duration=first,volume=2.2,alimiter=limit=0.89,atrim=0:%.4f[a]' % (dur, dur)
    ff('-i', arq, '-filter_complex', f, '-map', '[a]', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', 'mix/dub-%s.wav' % c)
for c, (ini, dur) in {'B1': (0, 4.5), 'L1': (4.5, 4.0), 'L5': (8.5, 3.9333)}.items():
    ff('-ss', '%.4f' % ini, '-t', '%.4f' % dur, '-i', 'mix/tira.mp4', '-i', 'mix/dub-%s.wav' % c, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-t', '%.4f' % dur, 'mix/%sx.mp4' % c)
print('dublagem refeita')
