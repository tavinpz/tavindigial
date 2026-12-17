# Mix do Ben com sons REAIS (Mixkit) no lugar dos sintetizados do sfx.py. Regra do Tavin de 14/12.
# uso: python3 som.py 11   -> public/bunker/vNN/mix.m4a (-14 LUFS)
# Os arquivos do Mixkit ficam só em /home/claude/sons/mixkit (nunca em repositório público). Grava creditos_som.txt ao lado do roteiro.
import sys, json, glob, os, subprocess, re
import numpy as np
from scipy.signal import butter, sosfiltfilt
N = int(sys.argv[1]); EP = json.load(open(f"/home/claude/ben/eps/ep{N:02d}.json")); D = f"/home/claude/render-videos/public/bunker/{EP['pasta']}"
SR = 48000; T = json.load(open(D + "/tempos.json")); n = int(T["total"] * SR); usados = set()
def ler(f, ss=0, t=None):
    c = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
C = {}
def som(i, tipo="sfx"):
    if (i, tipo) not in C:
        f = glob.glob(f"/home/claude/sons/mixkit/{tipo}/{i}.*")[0]; x = ler(f); m = np.abs(x).max() + 1e-9; C[(i, tipo)] = x / m; usados.add((tipo, i))
    return C[(i, tipo)]
voz = ler(D + "/voz.wav")[:n]; V = np.zeros((n, 2), np.float32); V[:len(voz)] = voz
fx = np.zeros((n, 2), np.float32); amb = np.zeros((n, 2), np.float32); mus = np.zeros((n, 2), np.float32)
def poe(i, t, db, dur=None, pico=False, dest=None):
    x = som(i); dest = fx if dest is None else dest
    if dur: x = x[:int(dur * SR)].copy(); k = min(len(x), int(0.15 * SR)); x[-k:] *= np.linspace(1, 0, k)[:, None]
    a = int(t * SR) - (int(np.argmax(np.abs(x).max(1))) if pico else 0)
    if a < 0: x = x[-a:]; a = 0
    x = x[: max(0, n - a)]; dest[a:a + len(x)] += x * 10 ** (db / 20)
def laco(i, t0, t1, db, fade=0.8):
    x = som(i); m = int((t1 - t0) * SR)
    if m <= 0: return
    k = min(int(0.5 * SR), len(x) // 4); base = x.copy(); y = np.zeros((m + len(x), 2), np.float32); p = 0; r = np.linspace(0, 1, k)[:, None]
    while p < m:
        z = base.copy()
        if p: z[:k] *= r
        z[-k:] *= r[::-1]; y[p:p + len(z)] += z[: len(y) - p]; p += len(z) - k
    y = y[:m]; f = min(int(fade * SR), m // 2); q = np.linspace(0, 1, f)[:, None]; y[:f] *= q; y[-f:] *= q[::-1]
    a = int(t0 * SR); amb[a:a + m] += (y * 10 ** (db / 20))[: n - a]
# ---- ambiente por lugar ----
AMB = {"wohn:bruch": (2658, -27), "wohn:zu": (1177, -30), "wohn:schnee": (1175, -30), "wohn:gas": (2504, -36), "wohn:xdunkel": (1175, -31), "wohn:dunkel": (1237, -34), "wohn:plane": (1157, -32),
       "flur": (2504, -38), "ubahn": (2504, -32), "strasse": (2658, -24), "strasse:schnee": (1175, -22), "": (2504, -34)}
def achar(a): return AMB.get(a) or AMB.get(a.split(":")[0]) or (2504, -40)
F = T["falas"]; FULL = {"sky": (2658, -25), "karte": None, "bahn": (1175, -26), "weiss": (1175, -18), "heck": (1175, -24), "auto": (2504, -30)}
seg = []; a = ""
for q in F:
    v = q.get("v") or {}; a = v.get("amb", a); c = v.get("c")
    e = FULL[c] if c in FULL else achar(a)
    if c == "sky" and v.get("ceu") in ("rot", "gas") and v.get("feuer"): e = (1331, -24)
    if not v and seg: e = seg[-1][2]
    if seg and seg[-1][2] == e: seg[-1][1] = None
    else: seg.append([q["ini"], None, e])
for i, s in enumerate(seg):
    if s[2]: laco(s[2][0], max(0, s[0] - 0.3), seg[i + 1][0] + 0.3 if i + 1 < len(seg) else n / SR, s[2][1])
def nivel(x, jan=2.5):
    # iguala o volume da trilha ao longo do tempo (janela de 2,5 s) para não sumir nos trechos calmos
    w = int(jan * SR); p = np.concatenate([[0], np.cumsum((x.astype(np.float64) ** 2).mean(1))]); i = np.arange(len(x)); a, b = np.maximum(0, i - w // 2), np.minimum(len(x), i + w // 2); e = np.sqrt((p[b] - p[a]) / (b - a)).astype(np.float32) + 1e-4
    return x * np.clip(1 / e, 0, 14)[:, None]
# ---- trilha: uma faixa por trecho, troca nos blocos ----
B = T["blocos"]; calm, tens = EP.get("mus_calma", [188, 588, 139]), EP.get("mus_tensa", [612, 565])
tr = []
for i, b in enumerate(B):
    tipo = "t" if b["tenso"] else "c"
    if tr and tr[-1][0] == tipo and b["ini"] - tr[-1][1] < 150: continue
    tr.append([tipo, b["ini"]])
ic = it = 0
for i, (tipo, ini) in enumerate(tr):
    fim = tr[i + 1][1] if i + 1 < len(tr) else n / SR
    if tipo == "t": m = tens[it % len(tens)]; it += 1
    else: m = calm[ic % len(calm)]; ic += 1
    x = nivel(som(m, "mus")); g = 10 ** (-19 / 20); L = int((fim - ini + 1.5) * SR)
    off = int((8 if len(x) > 100 * SR else 0) * SR); y = np.resize(x[off:], (L, 2)).copy(); k = min(int(1.5 * SR), L // 2); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]
    p = int(ini * SR); mus[p:p + L] += (y * g)[: n - p]
# ---- efeitos por diretiva ----
for i, b in enumerate(B):
    if i: poe(1490 if i % 2 else 2608, b["ini"] - 0.15, -21, pico=True)
    if b["tenso"] and i: poe(498, b["ini"], -13)
ant = None
for i, q in enumerate(F):
    p = q.get("v")
    if not p: continue
    t0 = q["ini"]; fimD = next((x["ini"] for x in F[i + 1:] if x.get("v")), n / SR); c = p.get("c"); o = p.get("o"); dur = q["fim"] - t0; novo = (c, o) != ant; ant = (c, o)
    Q = lambda z: t0 + z * dur
    if p.get("blitz"): poe(1143, t0 + 0.05, -5, pico=True); poe(784, t0 + 0.4, -14)
    if c == "bruch" and p.get("q", 0.1) <= 1 and not (p.get("q") == 0.0):
        tq = Q(p.get("q", 0.1)); poe(1686, tq, -3, pico=True); poe(1278, tq + 0.1, -9)
        if not p.get("flur"): poe(759, tq + 0.02, -5, pico=True); poe(759, tq + 0.28, -10, pico=True); poe(172, tq + 0.6, -11)
        else: poe(2945, tq + 0.5, -16); poe(3141, tq + 0.9, -13)
    if c == "karte" and not p.get("semr"):
        poe(916 if os.path.exists("/home/claude/sons/mixkit/sfx/916.wav") else 1117, t0, -24); k = 0
        while t0 + k < min(fimD, t0 + 9): poe(1117, t0 + k, -20); k += 1
    if novo and c == "obj" and o not in ("visor", "warn", "coracao"): poe(1530, t0, -22)
    if c == "lista":
        for x in p.get("q") or [0.1]:
            if 0 <= x <= 1: poe(2568, Q(x), -21)
    if c == "lousa":
        for x in p.get("q") or [0.1]:
            if 0 <= x <= 1: poe(2380 if glob.glob("/home/claude/sons/mixkit/sfx/2380.*") else 1104, Q(x), -20)
    if p.get("t") and c not in ("karte",): poe(1104, t0 + 0.4, -20)
    if o == "zahl": poe(2908, t0 + 0.1, -17, dur=2.2)
    if c == "escuro" and novo: poe(196 if p.get("k") else 498, t0, -13)
    if o == "coracao" or (p.get("h") == "m" and p.get("n") == 2): laco(495, t0, min(fimD, t0 + 7), -17)
    if o == "kurbel": laco(1446, t0, min(fimD, t0 + 3.2), -25); poe(2557, t0, -20)
    if o == "warn": laco(1651, t0, min(fimD, t0 + 8), -20)
    if p.get("sirene"): laco(1651, t0, fimD, -21)
    if o == "handy": poe(2595 if p.get("sem") else 1393, t0 + 0.2, -20, dur=1.6)
    if o == "relogio": poe(992, t0 + 0.2, -26, dur=2)
    if o in ("gota",): laco(3126, t0, min(fimD, t0 + 5), -22)
    if o in ("garrafa",) or c == "agua": poe(2826, t0 + 0.2, -20, dur=3)
    if o == "visor":
        k = 0.0; pas = 0.12 if p.get("cor") == "r" else 0.3 if p.get("cor") == "y" else 0.7
        while k < min(fimD - t0, 4): poe(1117, t0 + k, -23); k += pas * (0.6 + 0.8 * abs(np.sin(k * 37)))
    if o in ("grill", "teelicht"): laco(1330, t0, fimD, -22)
    if c == "pergunta" and novo: poe(1117, t0 + 0.2, -14); poe(1490, t0, -18, pico=True)
    if c == "fim": poe(561, t0, -16, dur=4)
    if p.get("sfx"):
        for s in p["sfx"]: poe(s[0], Q(s[1]), s[2], dur=s[3] if len(s) > 3 else None)
# ---- mix: música e ambiente abaixam sob a voz ----
mono = np.abs(V).max(1); w = int(0.02 * SR); env = np.convolve(mono, np.ones(w) / w, "same"); fala = (env > 0.012).astype(np.float32)
w = int(0.13 * SR); fala = np.clip(np.convolve(fala, np.ones(w) / w, "same") * 1.6, 0, 1)
vr = np.sqrt((V[env > 0.012] ** 2).mean()); V *= 10 ** (-17 / 20) / vr
g = (1 - 0.5 * fala)[:, None]; out = V + mus * (1 - 0.6 * fala)[:, None] + amb * g * 1.3 + fx * (1 - 0.3 * fala)[:, None]
# respiros: onde o som cai mais de ~6,5 dB abaixo da voz, sobe a própria trilha (nada sintetizado)
cam = mus * (1 - 0.6 * fala)[:, None] + amb * g * 1.3; W5 = int(0.05 * SR); nw = n // W5
rw = np.sqrt((out[:nw * W5].reshape(nw, -1) ** 2).mean(1) + 1e-10); cw = np.sqrt((cam[:nw * W5].reshape(nw, -1) ** 2).mean(1) + 1e-10)
alvo = np.percentile(rw, 80) * 10 ** (-6 / 20); gg = np.where(rw < alvo, np.clip((alvo - rw) / cw, 0, 3.5), 0)
gg = np.maximum(gg, np.convolve(gg, np.ones(3) / 3, "same")); out += cam * np.interp(np.arange(n), np.arange(nw) * W5 + W5 / 2, gg).astype(np.float32)[:, None]
del cam
k = int(0.5 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]
out = np.tanh(out * 0.9) / 0.9
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", D + "/mix.wav"], stdin=subprocess.PIPE); p.communicate(out.astype(np.float32).tobytes())
o = subprocess.run(["ffmpeg", "-hide_banner", "-i", D + "/mix.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]); G = -14 - I
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", D + "/mix.wav", "-af", f"volume={G:.2f}dB,alimiter=limit=0.84:level=false", "-t", f"{T['total']:.3f}", "-c:a", "aac", "-b:a", "192k", D + "/mix.m4a"], check=True)
open(f"/home/claude/ben/eps/som{N:02d}.txt", "w").write("Mixkit: " + ", ".join(f"{a} {b}" for a, b in sorted(usados)))
print("ok", EP["pasta"], round(T["total"], 1), "s | LUFS antes", I, "| trilhas", tr.__len__(), "| sons", len(usados))
