#!/usr/bin/env python3
# Junta gancho filmado + corpo narrado aprovado (voz Finn) e monta o som: python3 montar-g.py <gancho>[:curto] ...
# Som: falas do Beto esticadas para o tempo da boca, narração contínua, cama de ruído, sopro nos giros e baque no "Para."
import sys, subprocess, os, json, wave
import numpy as np
from ganchos import G, F, dur, S3
aqui = os.path.dirname(os.path.abspath(__file__)); os.chdir(aqui)
SR = 48000
T = json.load(open('voz/finn.json'))['T']
_cache = {}
def le(arq, a=None, b=None, tempo=1.0):
    # decodifica o arquivo inteiro uma vez e corta na memória (cortar com -ss/-to nesses WAV devolve trecho errado)
    if arq not in _cache:
        _cache[arq] = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', arq, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, dtype=np.float32).astype(np.float64)
    x = _cache[arq]
    if a is not None: x = x[max(0, int(round(a * SR))):int(round(b * SR))]
    if abs(tempo - 1) > .004:
        r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'atempo=%.4f' % tempo, '-f', 'f32le', '-'], input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
        x = np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)
    return x
def ativo(x):  # RMS só dos trechos com fala
    n = len(x) // 480; e = (x[:n * 480].reshape(n, 480) ** 2).mean(1) + 1e-12; m = e > e.max() / 1000
    return float(np.sqrt(e[m].mean()))
def borda(x, ms=12):
    n = int(SR * ms / 1000); x = x.copy(); r = np.linspace(0, 1, n); x[:n] *= r; x[-n:] *= r[::-1]; return x
N = le('sai/v3-finn.mp4'); FIM = len(N) / SR
ref = ativo(N); piso = float(np.sqrt((N[int(2.64 * SR):int(2.90 * SR)] ** 2).mean()))
ganho = {v: ref * 1.06 / ativo(le(v)) for v in ('voz/dub-beto2.wav', 'voz/dub-beto3.wav')}
rng = np.random.default_rng(11)
def rosa(n):
    W = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); W[1:] /= np.sqrt(f[1:]); W[0] = 0
    y = np.fft.irfft(W, n); return y / np.sqrt((y ** 2).mean())
def sopro(d=0.46, pico=0.56):
    n = int(d * SR); W = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR) + 1; t = np.arange(n) / n
    def faixa(lo, hi): return np.fft.irfft(W * np.exp(-0.5 * ((np.log(f) - np.log((lo * hi) ** .5)) / (np.log(hi / lo) / 2.4)) ** 2), n)
    def env(c, l): return np.exp(-0.5 * ((t - c) / l) ** 2)
    y = faixa(250, 900) * env(pico - .13, .17) / 1.0 + faixa(700, 2600) * env(pico, .15) * 3.0 + faixa(2200, 7000) * env(pico + .08, .11) * 4.0
    y *= np.sin(np.pi * t) ** .6
    return y / np.abs(y).max(), int(pico * n)
def baque(d=0.30):
    n = int(d * SR); t = np.arange(n) / SR
    f = 52 + 90 * np.exp(-t / .03); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .075)
    y += .35 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / .03)
    return y / np.abs(y).max(), int(.004 * SR)

def som(nome, g, narr):
    total = max(o + ((b or FIM) - a) for a, b, o in narr)
    x = np.zeros(int(round(total * SR)) + 8)
    def poe(y, t0, k=1.0):
        i = int(round(t0 * SR)); i0 = max(0, i); y = y[i0 - i:]; m = min(len(y), len(x) - i0); x[i0:i0 + m] += k * y[:m]
    ini_narr = min(o for a, b, o in narr)
    cama = rosa(int((ini_narr + .05) * SR)) * piso; cama[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR)); poe(cama, 0)
    for f, t0, alvo in g['falas']:
        arq, a, b = F[f]; a -= .03; b += .05; tempo = (b - a) / (alvo + .08) if alvo else 1.0
        y = le(arq, a, b, tempo); assert abs(len(y) / SR - (b - a) / tempo) < .06, (f, len(y) / SR)
        poe(borda(y), t0 - .03 * (1 / tempo), ganho[arq])
    for a, b, o in narr:
        poe(borda(N[int(a * SR):int((b or FIM) * SR)], 15), o)
    for tipo, t0 in g['sfx']:
        y, p = sopro() if tipo == 'sopro' else baque()
        poe(y, t0 - p / SR, ref * (2.2 if tipo == 'sopro' else 1.6))
    pico = float(np.abs(x).max()); x = np.clip(x * .7, -.98, .98); arq = 'g/%s.wav' % nome; print('   pico da mistura %.2f' % pico)
    with wave.open(arq, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.repeat(x[:, None], 2, 1) * 32767).astype('<i2').tobytes())
    return arq, total

def monta(chave):
    nome, _, modo = chave.partition(':'); g = G[nome]; C = g['C']; x0 = C + 0.1667
    if modo == 'curto':   # gancho + "o cloro tá aí" + app, preço e chamada
        cortes = [(S3 + 0.1667, T['s4']), (T['s7'], FIM)]
        narr = [(a, b, o) for a, b, o in g['narr'] if a != S3] + [(S3, T['s4'], C), (T['s7'], None, C + T['s4'] - S3)]
        sai = 'g/%s-curto.mp4' % nome
    else:
        cortes = [(S3 + 0.1667, FIM)]; narr = g['narr']; sai = 'g/%s.mp4' % nome
    wav, total = som(nome + ('-curto' if modo else ''), g, narr)
    f = '[0:v]settb=AVTB,fps=30,format=yuv420p[a];'
    for i, (a, b) in enumerate(cortes): f += '[1:v]trim=%.4f:%.4f,setpts=PTS-STARTPTS,settb=AVTB,fps=30,format=yuv420p[b%d];' % (a, b, i)
    f += ''.join('[b%d]' % i for i in range(len(cortes))) + ('concat=n=%d:v=1:a=0,fps=30[b];' % len(cortes) if len(cortes) > 1 else 'null[b];')
    f += '[a][b]xfade=transition=fade:duration=0.2:offset=%.4f[v];[2:a]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[au]' % x0
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'g/%s-gancho.mp4' % nome, '-i', 'sai/v3-finn.mp4', '-i', wav, '-filter_complex', f, '-map', '[v]', '-map', '[au]',
                    '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '160k', '-t', '%.3f' % total, '-movflags', '+faststart', sai], check=True)
    d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size', '-of', 'csv=p=0', sai], capture_output=True, text=True).stdout.strip()
    print(sai, d, 'som %.2f s' % total, flush=True)

if __name__ == '__main__':
    print('voz ref %.4f  piso %.5f  ganhos %s' % (ref, piso, {k[-9:]: round(v, 2) for k, v in ganho.items()}))
    for c in sys.argv[1:]: monta(c)
