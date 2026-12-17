import json, os
class Ep:
    def __init__(s, n, pasta, placa="TAG"): s.n, s.pasta, s.placa, s.B = n, pasta, placa, []
    def bloco(s, id, cap, falas, tenso=0): s.B.append({"id": id, "cap": cap, "tenso": tenso, "falas": falas})
    def fim(s, **k):
        os.makedirs("/home/claude/ben/eps", exist_ok=True)
        json.dump({"n": s.n, "pasta": s.pasta, "placa": s.placa, "blocos": s.B, **k}, open(f"/home/claude/ben/eps/ep{s.n:02d}.json", "w"), ensure_ascii=False, indent=1)
        fl = [f for b in s.B for f in b["falas"]]; pal = sum(len(f[0].split()) for f in fl)
        print(f"ep{s.n}: {len(fl)} falas, {pal} palavras, ≈ {pal/2.8/60:.1f} min")
