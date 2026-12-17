# Gera descrição (capítulos) e SQL do painel. uso: python3 painel.py 11
import json,sys,hashlib
N=int(sys.argv[1]);M=json.load(open(f'/home/claude/ben/eps/meta{N}.json'));T=json.load(open(f'/home/claude/render-videos/public/bunker/v{N}/tempos.json'))
cap="\n".join(f"{int(b['ini'])//60}:{int(b['ini'])%60:02d} {b['cap']}" for b in T['blocos'])
desc=f"{M['intro']}\n\n{cap}\n\n{M['pergunta']} Schreib es in die Kommentare.\n\nZahlen aus dem Video:\n"+"\n".join("- "+x for x in M['zahlen'])+"\n\nDie Geschichte ist erfunden und dient der Unterhaltung. Sie ersetzt keine Beratung. Im echten Notfall gelten die Warnungen der Behörden (NINA, Radio, Cell Broadcast).\n\n"+M['hash']
open(f'/home/claude/ben/eps/desc{N}.txt','w').write(desc); assert len(desc)<4900,len(desc); assert '<' not in desc and '>' not in desc
q=lambda s:"'"+str(s).replace("'","''")+"'"
id=M['id'];S='https://vvlzverpxojrecxysmhm.supabase.co/storage/v1/object/public/videos/ben-ueberlebt/'
sh={k:hashlib.sha256(open(f'/home/claude/envio-wt/envio/ben-ueberlebt/bunker0{N}-capa-{k}.jpg','rb').read()).hexdigest() for k in 'ab'}
envio="insert into videos_envio(caminho,sha256) values "+",".join(f"('ben-ueberlebt/bunker0{N}-capa-{k}.jpg','{v}')" for k,v in sh.items())+" on conflict do nothing;"
capas=json.dumps([{"url":f"{S}bunker0{N}-capa-{k}.jpg","nome":f"{k.upper()} · {M['capas'][i]} (título {i+1})"} for i,k in enumerate('ab')],ensure_ascii=False)
vid=f"""insert into videos(id,canal,numero,titulo,arquivo,video_url,capa_url,capas,duracao,yt_titulo,yt_titulos,yt_descricao,yt_tags,fontes,comentario_fixado,notas,publicar_em,yt_programado_para,yt_status,ig_status,yt_etapa)
values({q(id)},'ben-ueberlebt',{N},{q(M['titulos'][0])},{q(id+'.mp4')},{q('https://raw.githubusercontent.com/tavinpz/tavindigial/envio-videos/envio/ben-ueberlebt/'+id+'.mp4')},{q(S+f'bunker0{N}-capa-a.jpg')},{q(capas)}::jsonb,{T['total']:.1f},{q(M['titulos'][0])},{q(json.dumps(M['titulos'],ensure_ascii=False))}::jsonb,{q(desc)},{q(M['tags'])},array[{','.join(q(x) for x in M['fontes'])}],{q(M['pergunta'])},{q(M['notas']+' Som: '+open(f'/home/claude/ben/eps/som{N}.txt').read())},{q(M['quando']+' America/Sao_Paulo')}::timestamptz,null,'pendente','pendente','revisao') on conflict (id) do nothing returning id;"""
open(f'/home/claude/ben/eps/envio{N}.sql','w').write(envio);open(f'/home/claude/ben/eps/video{N}.sql','w').write(vid);print(envio);print('====');print(vid)
