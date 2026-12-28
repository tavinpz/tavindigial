#!/usr/bin/env python3
# Monta o anúncio 2D com uma locução: python3 montar3.py <voz>   (usa voz/<voz>.wav e voz/<voz>.json)
import sys, json, subprocess, os
aqui = os.path.dirname(os.path.abspath(__file__)); os.chdir(aqui)
voz = sys.argv[1]; d = json.load(open('voz/%s.json' % voz)); T = d['T']; cl = d['clausulas']['s7']
def roda(*a): subprocess.run(list(a), check=True)
roda(sys.executable, 'v3.py', 'voz/%s.json' % voz)
T = json.load(open('v3-tempos.json')); T8 = T['s8v']
roda(sys.executable, 'filmar3.py', 'video', 'v3a', '0', str(T['s7']))
roda(sys.executable, 'filmar3.py', 'video', 'v3b', str(T8), str(T['fim']))
roda(sys.executable, 'filmar3.py', 'leg', str(T['fim']))
# tela do app em três tempos: início (toca na cor), tamanho, dose
c_tam = cl[2][0] if len(cl) > 2 else T['s7'] + 1.6; c_dose = cl[3][0] if len(cl) > 3 else c_tam + 1.2
c_tam -= .15; c_dose -= .15
d1, d2, d3 = c_tam - T['s7'], c_dose - c_tam, T8 - c_dose
f = ('[1:v]trim=0:1.1,setpts=(PTS-STARTPTS)*%.4f,fps=30[p1];[1:v]trim=1.1:2.5,setpts=(PTS-STARTPTS)*%.4f,fps=30[p2];[1:v]trim=2.5:6.0,setpts=(PTS-STARTPTS)*%.4f,fps=30[p3];'
     '[0:v]fps=30,format=yuv420p[a];[p1][p2][p3]concat=n=3:v=1:a=0,format=yuv420p[b];[2:v]fps=30,format=yuv420p[c];[a][b][c]concat=n=3:v=1:a=0[vc];[vc][3:v]overlay=0:0:eof_action=pass[v];'
     'anoisesrc=color=pink:amplitude=0.006:r=48000,aformat=channel_layouts=stereo[nz];[4:a]aresample=48000,aformat=channel_layouts=stereo,apad[vz];[vz][nz]amix=inputs=2:normalize=0:duration=shortest,atrim=0:%.2f,loudnorm=I=-15:TP=-1.5:LRA=11[au]') % (d1 / 1.1, d2 / 1.4, d3 / 3.5, T['fim'])
sai = 'sai/v3-%s.mp4' % voz
roda('ffmpeg', '-y', '-loglevel', 'error', '-i', 'sai/v3a.mp4', '-i', 'sai/app-limpo.mp4', '-i', 'sai/v3b.mp4', '-framerate', '30', '-i', 'sai/q-leg3/%04d.png', '-i', 'voz/%s.wav' % voz,
     '-filter_complex', f, '-map', '[v]', '-map', '[au]', '-t', str(T['fim']), '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', sai)
print(sai, 'app em', round(d1, 2), round(d2, 2), round(d3, 2))
