import json,sys,subprocess
G='https://raw.githubusercontent.com/tavinpz/tavindigial/envio-videos/envio/pick-pals/'
U='https://vvlzverpxojrecxysmhm.supabase.co/storage/v1/object/public/videos/pick-pals/'
TAG_W="which one is right, good habits for kids, kids quiz, preschool learning, toddler learning, kids cartoon, pick pals, bo the bunny"
END="Play along with Bo the bunny. New Pick Pals every day!\n\n#goodhabits #kidslearning #whichoneisright #preschool #shorts"
M={
'pp-018':(18,'2026-12-01T23:45:00Z',"Which One Is Right? #7 🤔 Backpack, Hands Up & Crayons | Good Habits",
 "Which one is right? Point to A or B before 3, 2, 1! 🎒 School tomorrow: pack your bag tonight or wait for the morning? ✋ In class: shout it out or raise your hand? 🖍️ Art time: put the crayons back or leave them out? "+END,
 TAG_W+", school habits for kids, back to school for kids, classroom manners, tidy up for kids"),
'pp-019':(19,'2026-12-02T12:40:00Z',"Which One Is Right? #8 🤔 Slide, Swing & Home Time | Good Habits",
 "Which one is right? Point to A or B before 3, 2, 1! 🛝 The big slide: cut the line or wait your turn? 🎠 Swing time: share the swing or keep it all day? 🏠 Time to go: run away or come when called? "+END,
 TAG_W+", playground manners, sharing for kids, taking turns for kids, listening for kids"),
'pp-020':(20,'2026-12-02T16:55:00Z',"Which One Is Right? #9 🤔 Raincoat, Umbrella & Boots | Good Habits",
 "Which one is right? Point to A or B before 3, 2, 1! 🌧️ Rainy day: raincoat on or go out like that? ☂️ Back inside: drip everywhere or close the umbrella? 👢 Muddy boots: boots off or stomp inside? "+END,
 TAG_W+", rainy day for kids, rain safety for kids, clean house for kids"),
'pp-021':(21,'2026-12-02T23:10:00Z',"Which One Is Right? #10 🤔 Plants, Flowers & Muddy Hands | Good Habits",
 "Which one is right? Point to A or B before 3, 2, 1! 🪴 Thirsty plant: forget it or water it? 🌸 A pretty flower: smell it or pull it out? 🧼 Muddy hands: eat a snack now or wash them first? "+END,
 TAG_W+", caring for plants kids, nature for kids, hand washing for kids"),
'pp-022':(22,'2026-12-03T11:25:00Z',"Which One Is Right? #11 🤔 Screen Time, Dinner & Bedtime | Good Habits",
 "Which one is right? Point to A or B before 3, 2, 1! ⏰ Screen time is over: turn it off or keep playing? 🍽️ Dinner time: tablet at the table or tablet away? 🌙 Bedtime: tablet on the charger or play in bed? "+END,
 TAG_W+", screen time for kids, healthy habits for kids, bedtime routine for kids, family dinner"),
'pp-023':(23,'2026-12-03T15:50:00Z',"Which One Is Right? #12 🤔 Sorry, Sharing & Helping | Good Habits",
 "Which one is right? Point to A or B before 3, 2, 1! 💥 Oops, a bump: run away or say sorry? 🚗 Kiwi's toy car: give it back or hide it? 🤕 Kiwi fell down: laugh or help him up? "+END,
 TAG_W+", saying sorry for kids, kindness for kids, being a good friend, manners for kids"),
'pp-024':(24,'2026-12-03T22:35:00Z',"Which One Is Right? #13 🤔 Bed, Pajamas & Good Morning | Good Habits",
 "Which one is right? Point to A or B before 3, 2, 1! 🛏️ Good morning: make your bed or leave the mess? 👕 Pajamas off: throw them or fold them? ☀️ Breakfast: say good morning or grumpy face? "+END,
 TAG_W+", morning routine for kids, tidy room for kids, manners for kids"),
}
q=lambda s:"'"+s.replace("'","''")+"'"
rows=[]
for vid in sys.argv[1:]:
    n,when,tit,desc,tags=M[vid]
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/mnt/user-data/outputs/{vid}.mp4'],capture_output=True,text=True).stdout)
    rows.append(f"({q(vid)},'pick-pals',{n},{q(tit)},{q(G+vid+'.mp4')},{q(U+vid+'.jpg')},jsonb_build_array(jsonb_build_object('url',{q(U+vid+'.jpg')})),{dur:.1f},{q(tit+' #shorts')},{q(desc)},{q(tags)},{q(tit+chr(10)+chr(10)+desc)},{q(tit+' '+desc.split(chr(10))[0][:150])},'agendado','pendente','pendente','revisao',{q(when)},{q(when)},{q(vid+'.mp4')},'Made for Kids (conteúdo para crianças). Pick Pals v5, lote 4 (01/12).')")
print("insert into videos(id,canal,numero,titulo,video_url,capa_url,capas,duracao,yt_titulo,yt_descricao,yt_tags,ig_legenda,tt_legenda,yt_status,ig_status,tt_status,yt_etapa,publicar_em,yt_programado_para,arquivo,notas) values\n"+",\n".join(rows)+"\non conflict (id) do update set titulo=excluded.titulo,video_url=excluded.video_url,capa_url=excluded.capa_url,capas=excluded.capas,duracao=excluded.duracao,yt_titulo=excluded.yt_titulo,yt_descricao=excluded.yt_descricao,yt_tags=excluded.yt_tags,ig_legenda=excluded.ig_legenda,tt_legenda=excluded.tt_legenda,publicar_em=excluded.publicar_em,yt_programado_para=excluded.yt_programado_para,yt_status=excluded.yt_status,notas=excluded.notas;")
