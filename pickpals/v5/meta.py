import json,sys,subprocess
U='https://vvlzverpxojrecxysmhm.supabase.co/storage/v1/object/public/videos/pick-pals/'
TAG_W="which one is right, good habits for kids, kids quiz, preschool learning, toddler learning, kids cartoon, pick pals, bo the bunny"
M={
'pp-009':(9,'2026-11-29T12:00:00Z',"Which One Is Right? #1 🤔 Toothpaste, Towel & Bedtime | Good Habits for Kids",
 "Which one is right? Point to A or B before 3, 2, 1! 🪥 How much toothpaste? 🛁 Bath is done: drip or dry? 🌙 Bedtime: pajamas and a book, or jump, jump, jump? Play along with Bo the bunny and learn good habits. New Pick Pals every day!\n\n#goodhabits #kidslearning #whichoneisright #preschool #shorts",
 TAG_W+", bedtime routine for kids, brushing teeth for kids, bath time for kids"),
'pp-010':(10,'2026-11-29T16:00:00Z',"Which One Is Right? #2 🤔 Napkin, Shopping Cart & Bath Toys | Good Habits for Kids",
 "Which one is right? Point to A or B before 3, 2, 1! 🍝 Spaghetti hands: shirt or napkin? 🛒 At the store: stay by the cart or hide in the pile? 🛁 Bath toys: leave them in the tub or put them in the basket? Play along with Bo the bunny. New Pick Pals every day!\n\n#goodhabits #kidslearning #whichoneisright #preschool #shorts",
 TAG_W+", table manners for kids, shopping with kids, clean up for kids"),
'pp-011':(11,'2026-11-29T22:00:00Z',"Don't Leave Your Toys on the Floor! 🧸 Clean Up Song for Kids",
 "Toys on the floor, toys by the door... and here comes Tripsy! Sing along with Bo and Coach Kiwi: pick it up, put it back, every toy in its stack! An original clean up song about tidying toys. New Pick Pals every day!\n\n#cleanupsong #goodhabits #kidssongs #shorts",
 "clean up song, tidy up song for kids, don't leave your toys on the floor, good habits for kids, kids songs, toddler songs, preschool songs, clean up time, pick pals, bo the bunny"),
'pp-012':(12,'2026-11-30T12:00:00Z',"Which One Is Right? #3 🤔 Chewing, Snacks & Brushing Time | Good Habits for Kids",
 "Which one is right? Point to A or B before 3, 2, 1! 🍝 At the table: chew with your mouth closed or talk with your mouth full? 🛒 At the store: open the snack now or pay first? 🪥 Brushing: two seconds or two minutes? Play along with Bo the bunny. New Pick Pals every day!\n\n#goodhabits #kidslearning #whichoneisright #preschool #shorts",
 TAG_W+", table manners for kids, brushing teeth for kids, shopping with kids"),
'pp-013':(13,'2026-11-30T16:00:00Z',"Which One Is Right? #4 🤔 Bedtime, Dinner & Waiting in Line | Good Habits for Kids",
 "Which one is right? Point to A or B before 3, 2, 1! 🌙 Bedtime: teddy and lights out, or cookies in bed? 🍽️ Dinner time: help set the table or shout FOOD? 🛒 At the checkout: wait your turn or cut the line? Play along with Bo the bunny. New Pick Pals every day!\n\n#goodhabits #kidslearning #whichoneisright #preschool #shorts",
 TAG_W+", bedtime routine for kids, helping at home for kids, manners for kids, waiting your turn"),
'pp-014':(14,'2026-11-30T22:00:00Z',"Don't Talk With Your Mouth Full! 🍝 Table Manners Song for Kids",
 "Talk, talk, talk with a mouth full of food... and here comes Crumbo! Sing along with Bo and Coach Kiwi: chew, chew, chew, then I talk to you! An original table manners song for kids. New Pick Pals every day!\n\n#tablemanners #goodhabits #kidssongs #shorts",
 "table manners song, don't talk with your mouth full, manners for kids, good habits for kids, kids songs, toddler songs, preschool songs, dinner time song, pick pals, bo the bunny"),
}
q=lambda s:"'"+s.replace("'","''")+"'"
ids=sys.argv[1:]
rows=[]
for vid in ids:
    n,when,tit,desc,tags=M[vid]
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/mnt/user-data/outputs/{vid}.mp4'],capture_output=True,text=True).stdout)
    rows.append(f"({q(vid)},'pick-pals',{n},{q(tit)},{q(U+vid+'.mp4')},{q(U+vid+'.jpg')},jsonb_build_array(jsonb_build_object('url',{q(U+vid+'.jpg')})),{dur:.1f},{q(tit+' #shorts')},{q(desc)},{q(tags)},{q(tit+chr(10)+chr(10)+desc)},{q(tit+' '+desc.split(chr(10))[0][:150])},'pendente','pendente','pendente','revisao',{q(when)},{q(when)},{q(vid+'.mp4')},'Made for Kids (conteúdo para crianças). Pick Pals v5, 28/11.')")
print("insert into videos(id,canal,numero,titulo,video_url,capa_url,capas,duracao,yt_titulo,yt_descricao,yt_tags,ig_legenda,tt_legenda,yt_status,ig_status,tt_status,yt_etapa,publicar_em,yt_programado_para,arquivo,notas) values\n"+",\n".join(rows)+"\non conflict (id) do update set titulo=excluded.titulo,video_url=excluded.video_url,capa_url=excluded.capa_url,capas=excluded.capas,duracao=excluded.duracao,yt_titulo=excluded.yt_titulo,yt_descricao=excluded.yt_descricao,yt_tags=excluded.yt_tags,ig_legenda=excluded.ig_legenda,tt_legenda=excluded.tt_legenda,publicar_em=excluded.publicar_em,yt_programado_para=excluded.yt_programado_para,notas=excluded.notas;")
