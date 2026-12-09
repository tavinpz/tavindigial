#!/usr/bin/env python3
"""metro_viral.py — régua do Ecoom para medir QUALQUER vídeo (cópia do doc codigo/metro_viral.py do projeto).
Uso: python3 metro_viral.py video.mp4 saida/ [--tipo short|longo] [--words words.json] [--ref outro.mp4]
"""
import json, os, subprocess, sys, argparse
import numpy as np
from PIL import Image, ImageDraw

METAS = {
    "short": {
        "eventos_10s": (10, None, "Ricks/gringos 13 a cada 10 s; o canal que travou tinha 4 (vídeo 16)"),
        "parado_pct": (None, 25, "câmera da referência fica parada só ~10% dos quadros (vídeo 17)"),
        "maior_parada_s": (None, 0.8, "nenhuma espera parada; toda espera tem zoom lento (vídeo 17)"),
        "voz_inicio_s": (None, 0.15, "voz começa no quadro 1-4, sem vinheta (vídeo 17)"),
        "lufs": (-15.5, -12.5, "referência a -14 LUFS (vídeo 17)"),
        "lra": (None, 5.0, "referência LRA ~2,4 (muito comprimido)"),
        "buracos_som": (None, 0, "entre as falas o som não pode cair >8 dB por >=250 ms (vídeo 16: caía 10-16 dB)"),
        "palavras_s": (3.3, 4.2, "narrador rápido 3,5-4,1 palavras/s, mediana 3,7 (vídeo 17)"),
        "duracao_s": (25, 75, "referências entre 31 e 78 s; o viral do vídeo 16 tinha 49 s"),
        "loop_diff": (None, 25, "último quadro emendando no primeiro (vídeo 16); quanto menor, melhor"),
    },
    "longo": {
        "eventos_10s": (3, None, "mudança visual a cada 3-5 s (MrBeast, vídeo 07)"),
        "parado_pct": (None, 40, "nada de imagem parada enquanto o narrador fala (vídeo 19)"),
        "maior_parada_s": (None, 4.0, "nenhum plano morto acima de ~4 s"),
        "voz_inicio_s": (None, 0.5, "abrir direto na promessa, sem vinheta (vídeos 07/08)"),
        "lufs": (-15.5, -12.5, "padrão YouTube -14 LUFS"),
        "lra": (None, 8.0, ""),
        "buracos_som": (None, 0, "sem buraco de som entre as falas (vídeo 16)"),
        "palavras_s": (2.4, 3.6, "longo pode respirar mais"),
        "duracao_s": (480, 2400, "8 a 40 min (prioridade do projeto)"),
        "loop_diff": (None, None, "não se aplica"),
    },
}

def run(*a):
    return subprocess.run(a, capture_output=True, text=True)

def probe(vid):
    pr = json.loads(run("ffprobe", "-v", "error", "-show_entries",
                        "stream=codec_type,width,height,r_frame_rate:format=duration", "-of", "json", vid).stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    num, den = v["r_frame_rate"].split("/")
    has_audio = any(s["codec_type"] == "audio" for s in pr["streams"])
    return int(v["width"]), int(v["height"]), float(num) / float(den), float(pr["format"]["duration"]), has_audio

def audio_metrics(vid, dur):
    out = {}
    e = run("ffmpeg", "-nostats", "-i", vid, "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-").stderr
    tail = e[e.rfind("Summary:"):]
    for line in tail.splitlines():
        s = line.strip()
        if s.startswith("I:"): out["lufs"] = float(s.split()[1])
        elif s.startswith("LRA:"): out["lra"] = float(s.split()[1])
        elif s.startswith("Peak:"): out["true_peak_db"] = float(s.split()[1])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", vid, "-map", "0:a:0", "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    win = 800
    n = len(a) // win
    if n < 10:
        return out
    rms = np.sqrt((a[: n * win].reshape(n, win) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms + 1e-9)
    fala = float(np.percentile(db, 80))
    out["nivel_fala_db"] = round(fala, 1)
    above = np.where(db > fala - 15)[0]
    out["voz_inicio_s"] = round(float(above[0]) * 0.05, 2) if len(above) else None
    low = db < fala - 8
    holes, i = [], 6
    while i < n - 6:
        if low[i]:
            j = i
            while j < n - 6 and low[j]: j += 1
            if j - i >= 5:
                holes.append({"t": round(i * 0.05, 2), "dur_s": round((j - i) * 0.05, 2),
                              "queda_db": round(fala - float(db[i:j].mean()), 1)})
            i = j
        else:
            i += 1
    out["buracos_som"] = len(holes)
    out["buracos_lista"] = holes[:30]
    out["pior_queda_db"] = max([h["queda_db"] for h in holes], default=0)
    return out

def video_metrics(vid, fps, dur, outdir, tipo):
    sfps = fps if dur <= 200 else 10.0
    W, H = 90, 160
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", vid, "-vf", f"fps={sfps},scale={W}:{H}:flags=area",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.int16)
    n = len(F)
    d = np.abs(np.diff(F, axis=0)).mean(axis=(1, 2, 3))
    k = max(3, int(round(sfps * 0.25)))
    med = np.array([np.median(d[max(0, i - 3 * k):i + 3 * k + 1]) for i in range(len(d))])
    ev, last = [], -10 ** 9
    for i in range(1, len(d) - 1):
        if d[i] >= d[i - 1] and d[i] >= d[i + 1] and d[i] > max(2.2 * med[i], med[i] + 2.5, 3.0) and i - last >= int(sfps * 0.2):
            ev.append(i); last = i
    cuts = [i for i in range(len(d)) if d[i] > 28]
    held = d < 0.35
    longest, cur = 0, 0
    for h in held:
        cur = cur + 1 if h else 0
        longest = max(longest, cur)
    m = {
        "eventos_10s": round(len(ev) / dur * 10, 1),
        "cortes_secos": len(cuts),
        "parado_pct": round(float(held.mean()) * 100, 1),
        "maior_parada_s": round(longest / sfps, 2),
        "loop_diff": round(float(np.abs(F[-1] - F[0]).mean()), 1) if tipo == "short" else None,
    }
    m["eventos_por_janela"] = [{"de_s": t0, "eventos": sum(1 for i in ev if t0 <= i / sfps < t0 + 10)} for t0 in range(0, int(dur) + 1, 10)]
    return m

def words_metrics(path):
    w = json.load(open(path))
    if isinstance(w, dict): w = w.get("words", [])
    if not w: return {}
    span = w[-1]["end"] - w[0]["start"]
    return {"palavras_s": round(len(w) / max(span, 1e-6), 2)}

def medir(vid, outdir, tipo, words=None):
    os.makedirs(outdir, exist_ok=True)
    w, h, fps, dur, has_audio = probe(vid)
    M = {"arquivo": os.path.basename(vid), "resolucao": f"{w}x{h}", "fps": round(fps, 2), "duracao_s": round(dur, 2)}
    M.update(video_metrics(vid, fps, dur, outdir, tipo))
    if has_audio: M.update(audio_metrics(vid, dur))
    if words: M.update(words_metrics(words))
    return M

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("saida"); ap.add_argument("--tipo", default="longo"); ap.add_argument("--words")
    a = ap.parse_args(); M = medir(a.video, a.saida, a.tipo, a.words)
    print(json.dumps({k: v for k, v in M.items() if k not in ("eventos_por_janela", "buracos_lista")}, ensure_ascii=False, indent=1))
