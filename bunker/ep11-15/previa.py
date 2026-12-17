# tempos estimados (sem voz) para conferir quadros antes da narração: python3 previa.py 11 -> public/bunker/vNNp
import json,sys,os,math
N=int(sys.argv[1]);E=json.load(open(f"/home/claude/ben/eps/ep{N:02d}.json"));t=0;F=[];B=[]
for b in E["blocos"]:
    B.append({"id":b["id"],"cap":b["cap"],"tenso":b["tenso"],"ini":round(t,3)})
    for i,f in enumerate(b["falas"]):
        v=dict(f[1]) if len(f)>1 else None;d=max(0.9,len(f[0].split())/2.75);q={"id":f"{b['id']}_{i+1}","ini":round(t,3),"fim":round(t+d,3),"t":f[0]}
        if v:
            if "d" in v:q["d"]=v.pop("d")
            q["v"]=v
        F.append(q);t+=d+0.4
D=f"/home/claude/render-videos/public/bunker/{E['pasta']}p";os.makedirs(D,exist_ok=True)
json.dump({"teil":N,"placa":E["placa"],"dorf":E.get("dorf",0),"dur":t,"total":math.ceil(t*30+75)/30,"blocos":B,"falas":F,"boca":[0.4 if (i//4)%2 else 0.1 for i in range(int(t*30))]},open(D+"/tempos.json","w"),ensure_ascii=False)
alvo=sys.argv[2:] ; 
print(" ".join(str(int((q["ini"]+(q["fim"]-q["ini"])*0.8)*30)) for q in F if not alvo or (q.get("v") or {}).get("c") in alvo))
