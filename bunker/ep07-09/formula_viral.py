#!/usr/bin/env python3
"""formula_viral.py — cópia da nota viral do Ecoom (doc 103, codigo/formula_viral.py), lógica idêntica, só com o perfil do Ben.
Mudança em 09/12: dur do ben-ueberlebt passou de (420, 720) para (900, 1500), porque o doc 124 mandou episódios de 15–25 min
(POVY: vídeos de 20+ min têm mediana de 21 mil views, doc 125).
uso: python3 formula_viral.py nota --canal ben-ueberlebt --titulo ".." --capa ".." --words words.json --video v.mp4 --hospedeiro ".."
     python3 formula_viral.py metas --canal ben-ueberlebt
"""
import argparse, json, os, re, sys

PERFIS = {
    "ben-ueberlebt": dict(tipo="longo", idioma="de", dur=(900, 1500), wps=(2.3, 3.1), ev=3.0, parado=40, parada=4.0,
                          promessa_s=6, titulo_max=55, capa_max=3, ctr=3.0, assistido=30, ret30=60,
                          termos_proibidos_inicio=["willkommen", "teil", "abonnier", "heute zeige", "bunker besteht aus"],
                          nota="94%→29% até 0:33 (apresentação do bunker). Começar no meio da crise; sem 'Teil'."),
}
PESOS = dict(hospedeiro=15, titulo=10, capa=10, gancho=20, ritmo=20, som=10, final=10, duracao=5)
GATILHOS_FINAL = {"de": ["abonnier", "kommentier", "glocke"]}
PALAVRAS_VAZIAS = set("the a an of to and in on for is are was were be your you why how what this that with de da do o a os as e em um uma que por para no na der die das und ist ein eine zu im mit".split())

def palavras(s): return re.findall(r"[\wÀ-ÿ']+", (s or "").lower())

def tempo_promessa(titulo, words):
    chaves = [p for p in palavras(titulo) if p not in PALAVRAS_VAZIAS and len(p) > 2]
    for x in words:
        p = re.sub(r"[^\wÀ-ÿ']", "", str(x.get("word", "")).lower())
        if p and any(p.startswith(c[:5]) for c in chaves):
            return float(x["start"]), p
    return None, None

def nota(a):
    P = PERFIS[a.canal]; lin, pts = [], {}
    pts["hospedeiro"] = PESOS["hospedeiro"] if a.hospedeiro else 0
    lin.append(("hospedeiro", a.hospedeiro or "—", "OK" if a.hospedeiro else "FALHA"))
    t = a.titulo or ""; n = len(t); temas = len(re.findall(r"\b(vs|versus|and|e)\b", t.lower()))
    ok_t = n <= P["titulo_max"] and temas == 0
    pts["titulo"] = PESOS["titulo"] if ok_t else (PESOS["titulo"] // 2 if n <= P["titulo_max"] + 10 else 0)
    lin.append(("titulo", f"{n} car.", "OK" if ok_t else "FALHA"))
    nc = len(palavras(a.capa)); spoiler = bool(a.capa and any(k in a.capa.lower() for k in ["because", "answer", "porque", "→", "->", "weil"]))
    ok_c = 0 < nc <= P["capa_max"] and not spoiler
    pts["capa"] = PESOS["capa"] if ok_c else 0
    lin.append(("capa", f"{nc} palavras", "OK" if ok_c else "FALHA"))
    words = json.load(open(a.words)) if a.words else []
    g = PESOS["gancho"]; mot = []
    inicio = " ".join(str(x.get("word", "")) for x in words if x.get("start", 99) < 15).lower()
    proib = [p for p in P["termos_proibidos_inicio"] if p in inicio]
    if proib: g -= 8; mot.append("proibido nos 15 s: " + ", ".join(proib))
    tp, pal = tempo_promessa(a.titulo, words)
    if tp is None or tp > P["promessa_s"]: g -= 8; mot.append(f"promessa em {tp} s")
    if words and words[0]["start"] > 0.5: g -= 4; mot.append(f"voz começa em {words[0]['start']:.2f} s")
    pts["gancho"] = max(0, g); lin.append(("gancho", f"termo '{pal}' em {tp} s", "OK" if not mot else "FALHA: " + "; ".join(mot)))
    f = PESOS["final"]; mf = []
    if words:
        dur_fala = words[-1]["end"]
        cedo = [x for x in words if any(str(x.get("word", "")).lower().startswith(gg) for gg in GATILHOS_FINAL["de"]) and x["start"] < 0.85 * dur_fala]
        if cedo: f -= 6; mf.append(f"CTA antes dos 85% (em {cedo[0]['start']:.0f} s)")
    pts["final"] = max(0, f); lin.append(("final", "", "OK" if not mf else "FALHA: " + "; ".join(mf)))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import metro_viral as mv
    M = mv.medir(a.video, a.saida or "/tmp/qa", "longo")
    r = PESOS["ritmo"]; mr = []
    if M.get("eventos_10s", 0) < P["ev"]: r -= 8; mr.append(f"eventos {M['eventos_10s']}/10 s")
    if M.get("parado_pct", 0) > P["parado"]: r -= 6; mr.append(f"parado {M['parado_pct']}%")
    if M.get("maior_parada_s", 0) > P["parada"]: r -= 6; mr.append(f"maior parada {M['maior_parada_s']} s")
    pts["ritmo"] = max(0, r); lin.append(("ritmo", f"{M.get('eventos_10s')} ev/10s · {M.get('parado_pct')}% parado · {M.get('maior_parada_s')} s", "OK" if not mr else "FALHA: " + "; ".join(mr)))
    s = PESOS["som"]; ms = []
    if M.get("lufs") is not None and not (-15.5 <= M["lufs"] <= -12.5): s -= 5; ms.append(f"{M['lufs']} LUFS")
    if M.get("buracos_som", 0) > 0: s -= 5; ms.append(f"{M['buracos_som']} buracos")
    pts["som"] = max(0, s); lin.append(("som", f"{M.get('lufs')} LUFS · {M.get('buracos_som')} buracos", "OK" if not ms else "FALHA: " + "; ".join(ms)))
    d = M.get("duracao_s", 0); lo, hi = P["dur"]
    pts["duracao"] = PESOS["duracao"] if lo <= d <= hi else 0; lin.append(("duracao", f"{d:.0f} s", "OK" if lo <= d <= hi else f"FALHA alvo {lo}-{hi}"))
    total = sum(pts.values())
    out = [f"# Nota viral — {a.canal}: **{total}/100** ({'PODE SUBIR' if total >= 80 else 'NÃO SOBE'})", "", "| Parte | Valor | Resultado |", "|---|---|---|"] + [f"| {k} | {v} | {r} |" for k, v, r in lin]
    out += ["", "Pontos: " + " · ".join(f"{k} {v}/{PESOS[k]}" for k, v in pts.items())]
    print("\n".join(out))
    if a.saida: open(os.path.join(a.saida, "nota_viral.md"), "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="modo", required=True)
    n = sp.add_parser("nota")
    for k in ("canal", "titulo", "capa", "words", "video", "hospedeiro", "saida"): n.add_argument(f"--{k}")
    m = sp.add_parser("metas"); m.add_argument("--canal", required=True)
    a = ap.parse_args()
    if a.modo == "metas": print(json.dumps(PERFIS[a.canal], ensure_ascii=False, indent=1))
    else: nota(a)
