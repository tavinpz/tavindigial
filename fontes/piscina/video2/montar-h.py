#!/usr/bin/env python3
# Junta gancho + corpo dos anúncios "3 corpos x 3 ganchos" e monta o som: python3 montar-h.py A1 B1 ...
import sys, subprocess, os, json, wave
import numpy as np
from pecas import G, F, dur, ADS
aqui = os.path.dirname(os.path.abspath(__file__)); os.chdir(aqui)
SR = 48000; S3 = 6.41
_c = {}
def le(arq, a=None, b=None, tempo=1.0):
    if arq not in _c:
        _c[arq] = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', arq, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, dtype=np.float32).astype(np.float64)
    x = _c[arq]
    if a is not None: x = x[max(0, int(round(a * SR))):int(round(b * SR))]
    if abs(tempo - 1) > .004:
        r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'atempo=%.4f' % tempo, '-f', 'f32le', '-'], input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
        x = np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)
    return x
def ativo(x):
    n = len(x) // 480; e = (x[:n * 480].reshape(n, 480) ** 2).mean(1) + 1e-12; m = e > e.max() / 1000
    return float(np.sqrt(e[m].mean()))
def borda(x, ms=12):
    n = int(SR * ms / 1000); x = x.copy(); r = np.linspace(0, 1, n); x[:n] *= r; x[-n:] *= r[::-1]; return x
NA = le('sai/v3-finn.mp4'); ref = ativo(NA); piso = float(np.sqrt((NA[int(2.64 * SR):int(2.90 * SR)] ** 2).mean()))
rng = np.random.default_rng(11)
def rosa(n):
    W = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); W[1:] /= np.sqrt(f[1:]); W[0] = 0
    y = np.fft.irfft(W, n); return y / np.sqrt((y ** 2).mean())
def sopro(d=0.46, pico=0.56):
    n = int(d * SR); W = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR) + 1; t = np.arange(n) / n
    def faixa(lo, hi): return np.fft.irfft(W * np.exp(-0.5 * ((np.log(f) - np.log((lo * hi) ** .5)) / (np.log(hi / lo) / 2.4)) ** 2), n)
    def env(c, l): return np.exp(-0.5 * ((t - c) / l) ** 2)
    y = faixa(250, 900) * env(pico - .13, .17) + faixa(700, 2600) * env(pico, .15) * 3.0 + faixa(2200, 7000) * env(pico + .08, .11) * 4.0
    y *= np.sin(np.pi * t) ** .6
    return y / np.abs(y).max(), int(pico * n)
# corpos: (vídeo, início no vídeo, atraso da fusão, áudio já pronto)
def corpo_audio(nome):
    if nome == 'A': return NA[int(S3 * SR):]
    v = le('voz/corpo-%s.wav' % nome); y = v * (ref / ativo(v)) + rosa(len(v)) * piso; return y
CORPO = {'A': ('sai/v3-finn.mp4', S3, 0.1667), 'B': ('g/p-corpoB.mp4', 0.0, 0.0667), 'C': ('g/p-corpoC.mp4', 0.0, 0.0667)}
ganho = {v: ref * 1.06 / ativo(le(v)) for v in ('voz/dub-beto.wav', 'voz/dub-beto2.wav', 'voz/dub-beto3.wav')}

def monta(ad):
    gn, cn = ADS[ad]; g = G[gn]; C = g['C']; ca = corpo_audio(cn); total = C + len(ca) / SR
    x = np.zeros(int(round(total * SR)) + 8)
    def poe(y, t0, k=1.0):
        i = int(round(t0 * SR)); i0 = max(0, i); y = y[i0 - i:]; m = min(len(y), len(x) - i0); x[i0:i0 + m] += k * y[:m]
    narr = g.get('narr', [])
    if not narr:
        cama = rosa(int((C + .05) * SR)) * piso; cama[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR)); poe(cama, 0)
    for a, b, o in narr: poe(borda(NA[int(a * SR):int(b * SR)], 15), o)
    for f, t0, alvo in g['falas']:
        arq, a, b = F[f]; a -= .03; b += .05; tempo = (b - a) / (alvo + .08) if alvo else 1.0
        y = le(arq, a, b, tempo); assert abs(len(y) / SR - (b - a) / tempo) < .07, (f, len(y) / SR)
        poe(borda(y), t0 - .03 / tempo, ganho[arq])
    poe(borda(ca, 15), C)
    for tipo, t0 in g['sfx']:
        y, p = sopro(); poe(y, t0 - p / SR, ref * 2.2)
    pico = float(np.abs(x).max()); x = np.clip(x * .7, -.98, .98); wav = 'g/ad-%s.wav' % ad
    with wave.open(wav, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.repeat(x[:, None], 2, 1) * 32767).astype('<i2').tobytes())
    arq, ini, atraso = CORPO[cn]; x0 = C + atraso; sai = 'g/ad-%s.mp4' % ad
    f = ('[0:v]settb=AVTB,fps=30,format=yuv420p[a];[1:v]trim=start=%.4f,setpts=PTS-STARTPTS,settb=AVTB,fps=30,format=yuv420p[b];'
         '[a][b]xfade=transition=fade:duration=0.2:offset=%.4f[v];[2:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[au]') % (ini + atraso, x0)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'g/p-%s.mp4' % gn, '-i', arq, '-i', wav, '-filter_complex', f, '-map', '[v]', '-map', '[au]',
                    '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '160k', '-t', '%.3f' % total, '-movflags', '+faststart', sai], check=True)
    d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size', '-of', 'csv=p=0', sai], capture_output=True, text=True).stdout.strip()
    print(sai, d, 'corte %.2f  pico %.2f' % (C, pico), flush=True)
if __name__ == '__main__':
    for a in sys.argv[1:]: monta(a)
