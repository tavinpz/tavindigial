#!/usr/bin/env python3
# Junta os trechos em anúncios: python3 mix2.py
import subprocess, json, os
aqui = os.path.dirname(os.path.abspath(__file__)); os.chdir(aqui)
C = json.load(open('voz/cleo.json'))['T']; F = json.load(open('voz/finn.json'))['T']
P = {  # nome: (arquivo, início, fim, tem áudio)
 'B1': ('mix/B1x.mp4', 0, 4.5, True), 'L1': ('mix/L1x.mp4', 0, 4.0, True), 'L5': ('mix/L5x.mp4', 0, 3.93, True),
 'corpoC': ('sai/v3-cleo.mp4', C['s4'] + .05, C['s10'] - .03, True),
 'corpoF': ('sai/v3-finn.mp4', F['s3'], F['fim'], True),
 'appC': ('sai/v3-cleo.mp4', C['s7'], 29.45, True),
 'fim': ('sai/fim.mp4', 0.15, 2.15, False),
}
ADS = {'mix1-livia-apresenta': ['L1', 'corpoC', 'L5', 'fim'], 'mix2-beto-reclama-livia-responde': ['B1', 'L1', 'corpoC', 'L5', 'fim'],
       'mix3-beto-abre-narracao': ['B1', 'corpoF'], 'mix4-curto-20s': ['B1', 'L1', 'appC', 'L5', 'fim']}
for nome, partes in ADS.items():
    ent = []; f = ''; rot = ''
    for i, p in enumerate(partes):
        arq, a, b, som = P[p]; ent += ['-i', arq]
        f += '[%d:v]trim=%.3f:%.3f,setpts=PTS-STARTPTS,fps=30,format=yuv420p[v%d];' % (i, a, b, i)
        if som: f += '[%d:a]atrim=%.3f:%.3f,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=%.3f[a%d];' % (i, a, b, b - a, i)
        else: f += 'anullsrc=r=48000:cl=stereo,atrim=0:%.3f[a%d];' % (b - a, i)
        rot += '[v%d][a%d]' % (i, i)
    f += '%sconcat=n=%d:v=1:a=1[v][a0];[a0]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[a]' % (rot, len(partes))
    sai = 'mix/%s.mp4' % nome
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + ent + ['-filter_complex', f, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', sai], check=True)
    d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', sai], capture_output=True, text=True).stdout.strip()
    print(nome, d)
