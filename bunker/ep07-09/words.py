# words.json aproximado a partir do tempos.json (palavras distribuídas pela duração de cada fala, proporcional ao tamanho)
import json, sys
T = json.load(open(sys.argv[1])); out = []
for f in T["falas"]:
    ws = f["t"].split(); tot = sum(len(w) for w in ws) or 1; t = f["ini"]; dur = f["fim"] - f["ini"]
    for w in ws:
        d = dur * len(w) / tot; out.append({"word": w, "start": round(t, 3), "end": round(t + d, 3)}); t += d
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False)
print(len(out), "palavras")
