"""Pick Pals v4 (28/11/2026): áudio + data.json para "Which One Is Right? #N" e "Don't X!".
Uso: python3 pp2.py wr01   (lê eps/wr01.json, escreve ppw/public/pp/wr01/{audio.wav,data.json,words.json})
Regras da régua: voz no quadro 1, trilha nunca some (sem buraco), -14 LUFS, fala 3,3-4,2 palavras/s.
"""
import hashlib, json, os, subprocess, sys
import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

SR = 48000
ROOT = os.path.dirname(os.path.abspath(__file__))
CACHE = f'{ROOT}/cache'
os.makedirs(CACHE, exist_ok=True)
_k = None
rng = np.random.default_rng(7)
mf = lambda m: 440 * 2 ** ((m - 69) / 12)


def say(text, who, speed=None):
    """Kokoro local. n = narradora, b = Bo (aguda), k = Coach Kiwi."""
    global _k
    voice, sp0 = {'n': ('af_heart', 1.12), 'b': ('am_puck', 1.08), 'k': ('am_michael', 1.1)}[who]
    sp = speed or sp0
    key = hashlib.md5(f'v4|{who}|{sp}|{text}'.encode()).hexdigest()[:16]
    p = f'{CACHE}/{key}.wav'
    if not os.path.exists(p):
        if _k is None:
            from kokoro_onnx import Kokoro
            _k = Kokoro('/home/claude/tts/kokoro-v1.0.onnx', '/home/claude/tts/voices-v1.0.bin')
        s, sr = _k.create(text, voice=voice, speed=sp, lang='en-us')
        s = np.asarray(s, dtype=np.float64)
        if who == 'b':
            s = resample_poly(s, 20, 26)
        elif who == 'k':
            s = resample_poly(s, 23, 25)
        s = resample_poly(s, SR, 24000)
        idx = np.where(np.abs(s) > 0.012)[0]
        s = s[max(0, idx[0] - 120): idx[-1] + 600] if len(idx) else s
        sf.write(p, s, SR)
    return sf.read(p)[0]


# ---------------- efeitos
def env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / r)


def tone(f, d, r=0.2, h=(1,), a=0.004):
    n = int(d * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * (i + 1) * t) * g for i, g in enumerate(h)) * env(n, a, r)


def sweep(f0, f1, d, r=0.08):
    n = int(d * SR)
    return np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, n)) / SR) * env(n, 0.002, r)


def noise(d, r=0.1, a=0.002):
    n = int(d * SR)
    return rng.normal(0, 1, n) * env(n, a, r)


def lp(x, k=8):
    return np.convolve(x, np.ones(k) / k, 'same')


FX = {
    'pop': sweep(300, 900, 0.12, 0.05) * 0.8,
    'pop2': sweep(500, 1300, 0.1, 0.04) * 0.7,
    'tick': tone(1800, 0.06, 0.015, (1, .3)) * 0.7,
    'ding': (tone(1318, 1.0, 0.45, (1, .4, .2)) + tone(1976, 1.0, 0.3, (1, .3))) * 0.35,
    'yes': np.concatenate([tone(f, 0.1, 0.1, (1, .5, .25)) for f in (784, 988, 1175)] + [tone(1568, 0.5, 0.3, (1, .5, .2))]) * 0.45,
    'no': np.concatenate([tone(330, 0.2, 0.16, (1, .6, .3, .2)), tone(262, 0.4, 0.28, (1, .6, .3, .2))]) * 0.35,
    'whoosh': (lambda n: rng.normal(0, 1, n) * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.22)(int(0.3 * SR)),
    'boing': (lambda n: np.sin(2 * np.pi * np.cumsum(220 + 120 * np.sin(np.linspace(0, 18, n)) * np.exp(-np.linspace(0, 4, n))) / SR) * env(n, .003, .25) * .5)(int(.6 * SR)),
    'sparkle': sum(np.pad(tone(f, 0.3, 0.1, (1, .3)), (int(i * 0.05 * SR), int(1.0 * SR)))[:int(1.0 * SR)] for i, f in enumerate([2093, 2637, 3136, 2637, 3520, 4186])) * 0.18,
    'squish': (lambda n: lp(rng.normal(0, 1, n), 30) * np.sin(np.linspace(0, np.pi, n)) * 3.0)(int(.35 * SR)),
    'foam': (lambda n: sum(np.pad(sweep(600 + 90 * i, 1400 + 120 * i, 0.07, 0.03), (int(i * 0.07 * SR), n))[:n] for i in range(14)) * 0.35)(int(1.1 * SR)),
    'drip': np.concatenate([np.pad(sweep(900, 1700, 0.06, 0.03), (0, int(.16 * SR))) for _ in range(5)]) * 0.6,
    'splash': lp(noise(0.5, 0.18), 3) * 0.5,
    'rub': (lambda n: lp(rng.normal(0, 1, n), 4) * np.abs(np.sin(np.linspace(0, 18, n))) * 0.35)(int(1.0 * SR)),
    'boingx3': np.concatenate([(lambda n: np.sin(2 * np.pi * np.cumsum(180 + 160 * np.exp(-np.linspace(0, 5, n))) / SR) * env(n, .003, .12) * .5)(int(.32 * SR)) for _ in range(3)]),
    'yawn': (lambda n: np.sin(2 * np.pi * np.cumsum(np.interp(np.arange(n), [0, n * .4, n], [300, 420, 220])) / SR) * np.sin(np.linspace(0, np.pi, n)) * 0.25)(int(1.0 * SR)),
    'snore': (lambda n: lp(rng.normal(0, 1, n), 20) * np.sin(np.linspace(0, np.pi, n)) ** 2 * np.abs(np.sin(np.linspace(0, 6, n))) * 1.6)(int(1.2 * SR)),
    'thud': (sweep(140, 50, 0.3, 0.12) + noise(0.3, 0.03) * 0.3) * 0.9,
    'squeak': np.concatenate([sweep(1400, 2200, 0.09, 0.05), sweep(2200, 1500, 0.09, 0.05)]) * 0.5,
    'roll': (lambda n: lp(rng.normal(0, 1, n), 12) * (0.6 + 0.4 * np.sin(np.linspace(0, 40, n))) * np.linspace(1, 0.2, n) * 1.4)(int(1.2 * SR)),
    'wheels': (lambda n: lp(rng.normal(0, 1, n), 6) * np.abs(np.sin(np.linspace(0, 30, n))) * 0.4)(int(1.2 * SR)),
    'wipe': (lambda n: lp(rng.normal(0, 1, n), 3) * np.sin(np.linspace(0, 3 * np.pi, n)) ** 2 * 0.3)(int(.6 * SR)),
    'clink': (tone(2400, 0.25, 0.08, (1, .6, .3)) + tone(3100, 0.25, 0.06)) * 0.4,
    'slam': (sweep(120, 50, 0.35, 0.15) + noise(0.35, 0.04) * 0.3) * 0.9,
    'clack': (tone(900, 0.08, 0.03, (1, .5)) + noise(0.08, 0.01)[:int(0.08*SR)] * 0.4) * 0.7,
    'tada': np.concatenate([tone(f, 0.11, 0.1, (1, .5)) for f in (523, 659, 784)] + [tone(1047, 0.6, 0.35, (1, .5, .3))]) * 0.4,
}


# ---------------- trilha contínua (C G Am F), marimba + baixo + chimbal
def music(dur, bpm=112, drums=False, lead=None, lead_from=0.0):
    beat = 60 / bpm; n = int(dur * SR); out = np.zeros(n)
    prog = [(48, 64, 67, 72), (43, 62, 67, 71), (45, 64, 69, 72), (41, 65, 69, 72)]
    def put(seg, t):
        s = int(t * SR)
        if 0 <= s < n: out[s:s + len(seg)] += seg[:n - s]
    i = 0; t = 0.0
    while t < dur:
        ch = prog[(i // 8) % 4]
        put(tone(mf(ch[0] if i % 2 == 0 else ch[0] + 7), beat * 0.9, 0.18, (1, .5, .2)) * 0.30, t)
        for k, m in enumerate(ch[1:]):
            tt = t + (k * 0.5 * beat if i % 2 == 0 else (k * 0.5 + 0.25) * beat)
            put(tone(mf(m + 12 * (i % 4 == 3)), 0.3, 0.09, (1, 0, .25)) * 0.13, tt)
        put(noise(0.05, 0.015) * 0.05, t + beat / 2)
        if i % 8 == 0:  # pad sustentado: cama contínua, sem buraco
            dd = 8 * beat; nn = int(dd * SR); tt = np.arange(nn) / SR
            pad = sum(np.sin(2 * np.pi * mf(m) * tt) + 0.3 * np.sin(2 * np.pi * mf(m) * 2.004 * tt) for m in ch[1:])
            put(pad * np.minimum(1, tt / 0.3) * np.minimum(1, (dd - tt) / 0.3) * 0.045, t)  # chimbal no contratempo: ninguém fica em silêncio
        if drums:
            if i % 2 == 0: put(sweep(110, 45, 0.25, 0.1) * 0.55, t)       # bumbo
            else: put(lp(noise(0.18, 0.05), 2) * 0.28, t)                  # palma
        t += beat; i += 1
    if lead:  # melodia original (lista de (beat, midi, dur_beats))
        for b, m, d in lead:
            put((tone(mf(m), d * beat, 0.25, (1, .35, .12), 0.01) + tone(mf(m) * 2.003, d * beat, 0.15, (1,), 0.01) * 0.15) * 0.16, lead_from + b * beat)
    return out


def loudnorm(src, dst):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-af',
                    'acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-14:LRA=4:TP=-1.5', '-ar', str(SR), dst], check=True)


def build(ep, script, fx_fn, out, music_kw=None, place=None, min_dur=0.0):
    """script: lista (key, quem, texto, pausa_depois). place: dict key->tempo fixo (para canção)."""
    t = 0.04
    beats, voz = {}, []
    for key, who, text, pause, *opt in script:
        y = say(text, who, opt[0] if opt else None)
        if place and key in place: t = place[key]
        d = len(y) / SR
        beats[key] = {'t0': round(t, 3), 't1': round(t + d, 3), 'txt': text, 'who': who}
        voz.append((t, y))
        t += d + pause
    dur = round(max(t + 0.05, min_dur), 3)
    n = int(dur * SR); nq = int(np.ceil(dur * 30))
    boca = [0.0] * nq; quem = [''] * nq
    hop = SR // 30
    for (key, who, *_), (t0, y) in zip(script, voz):
        for i in range(len(y) // hop):
            q = int(t0 * 30) + i
            if q < nq:
                r = float(np.sqrt(np.mean(y[i * hop:(i + 1) * hop] ** 2)))
                if r > boca[q]: boca[q] = r; quem[q] = who
    m = max(boca) or 1
    boca = [round(min(1, (b / m) ** 0.6 * 1.25), 2) for b in boca]
    vt = np.zeros(n)
    for t0, y in voz:
        s = int(t0 * SR); vt[s:s + len(y)] += y[:n - s]
    ft = np.zeros(n)
    for when, name, gain in fx_fn(beats, dur):
        s = int(when * SR); y = FX[name] * gain
        if 0 <= s < n: ft[s:s + len(y)] += y[:n - s]
    mus = music(dur, **(music_kw or {}))
    envv = np.convolve((np.abs(vt) > 0.02).astype(float), np.ones(int(.3 * SR)) / int(.3 * SR), 'same')
    duck = 1 - 0.4 * np.clip(envv * 3, 0, 1)   # ~6 dB sob a voz, volta nas pausas (nunca some)
    mix = vt + ft * 0.9 + mus * duck * 0.9
    mix = mix / max(1e-6, np.max(np.abs(mix))) * 0.9
    os.makedirs(out, exist_ok=True)
    sf.write(f'{out}/raw.wav', np.stack([mix, mix], 1), SR)
    loudnorm(f'{out}/raw.wav', f'{out}/audio.wav'); os.remove(f'{out}/raw.wav')
    # tempo por palavra (proporcional às letras dentro de cada fala)
    words = []
    for k, b in beats.items():
        ws = b['txt'].split(); tot = sum(len(w) + 1 for w in ws); acc = 0
        for w in ws:
            s0 = b['t0'] + (b['t1'] - b['t0']) * acc / tot; acc += len(w) + 1
            words.append({'word': w, 'start': round(s0, 3), 'end': round(b['t0'] + (b['t1'] - b['t0']) * acc / tot, 3), 'k': k})
    json.dump(words, open(f'{out}/words.json', 'w'))
    json.dump({'dur': dur, 'quadros': nq, 'beats': beats, 'boca': boca, 'quem': ''.join(q or '-' for q in quem), 'ep': ep}, open(f'{out}/data.json', 'w'), indent=1)
    print('ok', ep['id'], dur, 's')
    for k, b in beats.items(): print(f"  {k:6s} {b['t0']:6.2f}-{b['t1']:6.2f} {b['who']} {b['txt']}")


# ---------------- "Which One Is Right? #N"
def which(ep):
    S = [('hook', 'n', f"Which one is right? Number {ep['num']}! Point fast!", 0.05)]
    for i, s in enumerate(ep['sits']):
        S += [(f't{i}', 'b', s['tema'], 0.12),
              (f'a{i}', 'n', 'A! ' + s['a'], 0.3), (f'ra{i}', 'b', s['ra'], 0.55),
              (f'b{i}', 'n', 'Or B! ' + s['b'], 0.3), (f'rb{i}', 'b', s['rb'], 0.55),
              (f'c{i}', 'n', 'Three!', 0.3), (f'd{i}', 'n', 'Two!', 0.3), (f'e{i}', 'n', 'One!', 0.2),
              (f'r{i}', 'n', s['ans'], 0.1),
              (f'y{i}', 'b', s.get('yay', 'Good habit!'), 0.35)]
    S += [('end', 'n', 'Ready? Again!', 0.1)]

    def fx(b, dur):
        t = lambda k, d=0.0: b[k]['t0'] + d
        L = [(0.0, 'pop', .8), (t('hook', 0.6), 'whoosh', .6)]
        for i, s in enumerate(ep['sits']):
            good, bad = (f'a{i}', f'b{i}') if s['right'] == 'A' else (f'b{i}', f'a{i}')
            L += [(t(f't{i}') - 0.1, 'whoosh', .8), (t(f't{i}'), 'pop2', .7),
                  (t(f'a{i}') - 0.05, 'pop', .7), (t(f'b{i}') - 0.05, 'pop', .7)]
            for k, nm, g in s.get('fxA', []): L.append((t(f'a{i}', k), nm, g))
            for k, nm, g in s.get('fxB', []): L.append((t(f'b{i}', k), nm, g))
            for j, kk in enumerate(('c', 'd', 'e')): L.append((t(f'{kk}{i}'), 'tick', 1.0 + 0.2 * (j == 2)))
            L += [(t(f'r{i}') - 0.1, 'yes', 1), (t(f'r{i}') - 0.05, 'sparkle', 1), (t(f'r{i}', 0.25), 'no', .35), (t(f'y{i}'), 'tada', .5)]
        L += [(t('end') - 0.1, 'whoosh', .7), (t('end', 0.5), 'boing', .6)]
        return L
    return S, fx, {}


# ---------------- "Don't X!" (fala ritmada sobre canção em código)
def dont(ep):
    bpm = ep.get('bpm', 104); beat = 60 / bpm; bar = 4 * beat
    S, place = [], {}
    for j, (key, who, text, at_bar, spd) in enumerate(ep['linhas']):
        S.append((key, who, text, 0.0, spd)); place[key] = round(0.04 + at_bar * bar, 3)
    # melodia original simples (pentatônica de dó), 2 compassos que se repetem
    motif = [(0, 72, 1), (1, 74, 0.5), (1.5, 76, 0.5), (2, 79, 1), (3, 76, 1), (4, 74, 1), (5, 72, 0.5), (5.5, 74, 0.5), (6, 76, 2)]
    nbars = int(ep['bars'])
    lead = [(b + 8 * r, m, d) for r in range(nbars // 2 + 1) for b, m, d in motif]

    def fx(b, dur):
        L = [(0.0, 'pop', .8)]
        for at, nm, g in ep.get('fx', []):
            L.append(((b[at[0]]['t0'] + at[1]) if isinstance(at, list) else 0.04 + at * bar, nm, g))
        return L
    return S, fx, {'bpm': bpm, 'drums': True, 'lead': lead, 'lead_from': 0.04}, place


if __name__ == '__main__':
    eid = sys.argv[1]
    ep = json.load(open(f'{ROOT}/eps/{eid}.json'))
    out = f'/home/claude/ppw/public/pp/{eid}'
    if ep['tipo'] == 'which':
        S, fx, mk = which(ep); build(ep, S, fx, out, mk)
    else:
        S, fx, mk, place = dont(ep)
        build(ep, S, fx, out, mk, place, ep['bars'] * 4 * 60 / ep.get('bpm', 104) + 0.04)
