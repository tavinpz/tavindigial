import sys; sys.path.insert(0,'/home/claude/estudio/bunker/ep11-15')
import subprocess,re,metro_viral as m
r=m.medir(sys.argv[1],'/tmp/qa','longo'); print({k:r.get(k) for k in ('lufs','lra','buracos_som','eventos_10s','duracao_s')}, r.get('buracos_lista',[])[:4])
