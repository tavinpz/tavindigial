# Cama musical sintetizada (pad grave em Lá menor com pulso lento) para tapar os buracos entre falas. Uso: python3 cama_snb.py pasta
import json, sys, wave, numpy as np
P = sys.argv[1]; SR = 48000; T = json.load(open(f'{P}/tempos.json'))['total'] + 0.5
t = np.arange(int(T * SR)) / SR; out = np.zeros_like(t)
acordes = [[110, 130.8, 164.8], [87.3, 110, 130.8], [98, 123.5, 146.8], [82.4, 103.8, 123.5]]
for i, ac in enumerate(acordes):
    m = ((t // 8) % 4 == i).astype(float)
    for f in ac:
        out += m * (np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2*f*t + 0.3) + 0.12*np.sin(2*np.pi*3*f*t))
L = int(SR*0.6); c = np.cumsum(np.concatenate([np.zeros(L//2), out, np.zeros(L - L//2)])); out = (c[L:] - c[:-L])[:len(out)] / L  # média móvel (rápida)
out *= 0.75 + 0.25*np.sin(2*np.pi*t/2.0)**2            # pulso lento
pulso = np.sin(2*np.pi*55*t) * np.exp(-((t % 1.0))*9) * 0.6  # batida grave a 60 bpm
out = out/np.abs(out).max()*0.5 + pulso*0.35
out *= np.minimum(1, t/2) * np.minimum(1, (T-t)/0.4)
w = wave.open(f'{P}/cama.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1)*20000).astype(np.int16).tobytes()); w.close(); print('cama ok', round(T,1))
