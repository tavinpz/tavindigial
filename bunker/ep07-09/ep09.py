# Ben überlebt · ep09 "Öffentlicher Bunker: 14 Tage mit 300 Fremden" (DE). Gera ep09.json.
# Espinha (diferente dos outros): 5 problemas em ordem (Platz, Luft, Hitze, Wasser/WC, Menschen); abre no dia 5 com o calor e volta ao dia 0 só por 2 falas.
# Final: o grupo se organiza; reflexão sobre os 579 abrigos.
import json

B = []
def bloco(id, cap, falas, tenso=0): B.append({"id": id, "cap": cap, "tenso": tenso, "falas": falas})
M = lambda **k: dict({"amb": "menge"}, **k)

bloco("gancho", "Tag 5: 31 Grad", tenso=1, falas=[
 ["Bunker. Tag fünf. Draußen ist Dezember. Und hier drin sind es einunddreißig Grad.", M(c="obj", o="thermo", val="31 °C", pct=0.92, sobe=1, h="m", d=5, amb="heiss")],
 ["Dreihundert Menschen in einem Betonklotz. Und jeder von uns ist eine kleine Heizung.", dict(c="ben", h="p", amb="heiss")],
 ["Die meisten denken: Im Bunker friert man. Das Gegenteil ist das Problem. Und es kann gefährlicher werden als die Kälte draußen.", dict(c="obj", o="zahl", val="300", sub="MENSCHEN · 1 BUNKER", h="m", amb="heiss")],
 ["Neben mir liegt eine alte Frau auf dem Boden, nasse Tücher auf der Stirn. Ein Junge fächelt ihr mit einem Pappkarton Luft zu.", dict(c="ben", h="m", a=0.6, amb="heiss")],
 ["Ich rechne dir vor, warum es so weit gekommen ist. Mit echten Zahlen. Und was wir gemacht haben, damit hier am Ende niemand stirbt.", dict(c="ben", h="c", amb="heiss")],
])

bloco("tag0", "Tag 0: Die Tür geht zu", falas=[
 ["Fünf Tage vorher. Sirenen. Eine Warnung aufs Handy: Suchen Sie sofort Schutz.", dict(c="obj", o="warn", w1="LUFTALARM", w2="Sofort Schutz suchen", h="m", d=0, amb="")],
 ["In meiner Stadt gibt es einen alten Hochbunker aus dem Krieg. Er wurde vor ein paar Monaten wieder hergerichtet. Ich renne hin.", dict(c="obj", o="relogio", vel=18, h="p", amb="")],
 ["Und schon hier lerne ich die erste harte Zahl.", dict(c="ben", h="c", amb="menge")],
])

bloco("platz", "Problem 1: Der Platz", falas=[
 ["In ganz Deutschland gibt es noch fünfhundertneunundsiebzig öffentliche Schutzräume. Mit rund vierhundertachtundsiebzigtausend Plätzen.", dict(c="obj", o="zahl", val="579", sub="ÖFFENTLICHE SCHUTZRÄUME", h="n")],
 ["Das ist ungefähr ein halbes Prozent der Bevölkerung. Einer von zweihundert.", dict(c="lousa", it=["478.000 Plätze", "÷ 83 Mio Menschen", "≈ 0,6 %"], q=[0.05, 0.4, 0.75], mex=1, h="p")],
 ["Und laut Bundesregierung ist keiner davon im Moment wirklich einsatzbereit. Mein Bunker in dieser Geschichte ist also ein Glücksfall.", dict(c="ben", h="c")],
 ["Zum Vergleich: Die Schweiz hat Schutzplätze für praktisch jeden Einwohner.", dict(c="obj", o="zahl", val="≈ 100 %", sub="SCHWEIZ", h="n")],
 ["Vor dem Bunker steht schon eine Schlange. Leute mit Rucksäcken, Kinderwagen, Haustieren. Niemand rennt. Alle haben Angst, dass Rennen die anderen in Panik versetzt.", M(c="ben", h="p", n=1)],
 ["An der Tür steht ein Mann vom Katastrophenschutz mit einem Zählgerät. Bei dreihundert schließt er.", M(c="ben", h="m", n=1)],
 ["Hinter mir stehen noch Leute. Die Tür geht trotzdem zu. Das ist der Moment, über den keiner gern redet.", M(c="escuro", k=1, h="m")],
 ["Drinnen: lange Bänke, Pritschen in drei Etagen, nackter Beton. Pro Person etwa ein Sitzplatz und ein halber Quadratmeter Luft zum Atmen.", M(c="ben", h="p")],
])

bloco("regeln", "Tag 0: Die ersten Regeln", falas=[
 ["Stunde zwei. Der Mann vom Katastrophenschutz steigt auf eine Bank und liest drei Regeln vor.", M(c="ben", h="n", d=0)],
 ["Erstens: Kein offenes Feuer. Keine Kerzen, kein Gaskocher, keine Zigaretten. In einem geschlossenen Raum verbraucht jede Flamme Sauerstoff und macht Abgase.", dict(c="lista", tt="REGELN", it=["-Kein Feuer, keine Kerzen", "-Nicht rauchen", "+Ruhe ab 22 Uhr"], q=[0.1, 0.4, 0.7], h="n")],
 ["Zweitens: Nicht rauchen. Drei Männer stöhnen laut. Einer von ihnen wird in den nächsten Tagen der unruhigste Mensch im ganzen Bunker sein.", M(c="ben", h="c")],
 ["Drittens: Ab zehn Uhr abends ist Ruhe. Und dann sagt er etwas, das mir im Kopf bleibt: Ich bin einer, ihr seid dreihundert. Ohne euch funktioniert das hier nicht.", M(c="ben", h="s")],
 ["Damals habe ich das für eine Floskel gehalten. Fünf Tage später wusste ich, dass er recht hatte.", M(c="ben", h="p")],
])

bloco("tag1", "Tag 1: Ankommen", falas=[
 ["Tag eins. Dreihundert Menschen, und jeder hat etwas anderes mitgebracht.", M(c="ben", h="n", d=1)],
 ["Eine Familie hat einen Rollkoffer voller Konserven. Ein Student hat nur sein Laptop und ein Ladekabel. Eine alte Frau hat eine Thermoskanne und ein Kissen.", dict(c="lista", tt="MITGEBRACHT", it=["+Konserven", "-Laptop ohne Strom", "+Kissen + Thermoskanne"], q=[0.1, 0.4, 0.7], h="c")],
 ["Der Bunker selbst hat Wasser, Pritschen und Decken. Aber nicht genug von allem für zwei Wochen.", M(c="estoque", h="p")],
 ["Und es ist laut. Dreihundert Menschen husten, flüstern, schnarchen. Babys weinen. Irgendwo läuft ein Radio.", M(c="ben", h="p", g=0.4)],
 ["Die alte Frau mit der Thermoskanne sitzt neben mir. Sie heißt Frau Berger. Sie ist siebenundachtzig. Und sie ist die Ruhigste von allen.", M(c="ben", h="s")],
 ["Ich frage sie, warum. Sie lächelt nur und sagt: Erzähle ich dir später.", M(c="ben", h="c")],
])

bloco("schlaf", "Tag 2: Schlafen zwischen 300 Menschen", falas=[
 ["Tag zwei. Ich habe vielleicht drei Stunden geschlafen. Auf der mittleren Pritsche, zwischen einem Schnarcher und einem Baby.", M(c="cama", n=1, de=1, h="p", d=2)],
 ["Im Bunker brennt das Licht die ganze Nacht. Niemand will im Dunkeln sein. Und so weiß der Körper nicht mehr, wann Nacht ist.", M(c="ben", h="p")],
 ["Also schlagen die Sprecher etwas vor: Um zehn Uhr abends wird das Licht gedimmt. Um sieben Uhr morgens geht es wieder an. Wie draußen.", dict(c="lista", tt="TAG UND NACHT", it=["+22 Uhr: Licht gedimmt", "+7 Uhr: Licht an", "+Nachts: flüstern"], q=[0.1, 0.4, 0.7], h="s")],
 ["Klingt banal. Aber nach zwei Nächten schlafen die meisten wieder fünf, sechs Stunden. Und wer schläft, streitet weniger.", M(c="ben", h="s")],
])

bloco("luft", "Problem 2: Die Luft", tenso=1, falas=[
 ["Das zweite Problem riecht man schon nach einer Stunde. Die Luft.", M(c="duto", ar=0, h="p", d=1)],
 ["Ein Mensch atmet am Tag rund fünfhundert Liter Kohlendioxid aus. Dreihundert Menschen: hundertfünfzigtausend Liter. Jeden Tag.", dict(c="lousa", it=["1 Mensch: 500 L CO₂/Tag", "× 300", "= 150.000 L/Tag"], q=[0.05, 0.4, 0.75], mex=1, h="n")],
 ["Mein Bunker hat ungefähr dreitausend Kubikmeter Luft. Klingt nach viel. Das sind drei Millionen Liter.", dict(c="obj", o="zahl", val="3.000 m³", sub="LUFT IM BUNKER", h="n")],
 ["Hundertfünfzigtausend Liter Kohlendioxid in drei Millionen Litern Luft. Das sind jeden Tag fünf Prozent mehr. Ohne Lüftung.", dict(c="lousa", it=["150.000 L ÷ 3.000.000 L", "= 5 % pro Tag", "Atemnot ab 2–3 %"], q=[0.05, 0.45, 0.8], mex=1, h="m")],
 ["Ab zwei bis drei Prozent bekommt man Atemnot und Kopfschmerzen. Ohne Lüftung wären wir hier nach einem halben Tag alle krank.", M(c="obj", o="visor", r="CO₂", val="1,8 %", cor="y", h="m")],
 ["Deshalb haben Schutzräume eine Schutzbelüftung. Ein großer Lüfter saugt Luft von draußen an. Durch einen Sandfilter, der Staub und Splitter abfängt.", M(c="duto", ar=1, h="s")],
 ["Und jetzt das Wichtige: Fällt der Strom aus, gibt es für diese Lüfter einen Antrieb mit Handkurbel oder Pedalen.", dict(c="bici", h="s", t="LÜFTUNG", tc="g")],
 ["In Schweizer Schutzräumen wird jedes Jahr geprüft, ob die Handkurbel noch da ist. Weil im Ernstfall Menschen die Luft mit ihren Armen und Beinen bewegen.", dict(c="lista", tt="SCHUTZBELÜFTUNG", it=["+Motor", "+Handkurbel", "+Sandfilter"], q=[0.1, 0.4, 0.7], h="n")],
])

bloco("geruechte", "Tag 4: Gerüchte", falas=[
 ["Tag vier. Ein Gerücht macht die Runde: Draußen sei alles zerstört. Niemand komme uns holen.", M(c="ben", h="m", d=4)],
 ["Niemand weiß, wer es zuerst gesagt hat. Aber nach einer Stunde glauben es die halben Bänke.", M(c="ben", h="p", n=1)],
 ["Angst breitet sich in einem Bunker schneller aus als jedes Virus. Und sie macht genau die Fehler, die gefährlich sind: Leute wollen raus, Leute horten Wasser.", dict(c="lista", tt="WAS ANGST MACHT", it=["-Raus wollen", "-Wasser horten", "-Streit"], q=[0.1, 0.4, 0.7], h="m")],
 ["Die Lösung ist einfach: Das Kurbelradio kommt in die Mitte. Zweimal am Tag hören alle gemeinsam die Nachrichten. Und danach wird nur weitergegeben, was im Radio gesagt wurde.", M(c="obj", o="kurbel", glow=1, h="s", t="NUR WAS IM RADIO KAM", tc="y")],
 ["Das Gerücht ist am nächsten Tag verschwunden.", M(c="ben", h="s")],
])

bloco("strom", "Tag 3: Der Strom fällt aus", tenso=1, falas=[
 ["Tag drei, kurz nach Mittag. Ein Knacken. Dann wird es dunkel. Nur die Notbeleuchtung glimmt grün.", M(c="escuro", k=1, h="m", d=3)],
 ["Dreihundert Menschen halten gleichzeitig die Luft an. Und mit dem Licht verstummt auch das Brummen der Lüftung.", M(c="duto", ar=0, h="m", n=1)],
 ["Erst nach ein paar Minuten findet jemand den Kasten mit der Handkurbel. Eingeschweißt in Plastik, mit einer Anleitung von neunzehnhundertachtzig.", dict(c="obj", o="kurbel", glow=0.4, h="p", t="HANDKURBEL", tc="y")],
 ["Ein Mann aus Reihe zwei steckt sie auf. Er kurbelt. Und die Luft fängt wieder an zu fließen.", dict(c="bici", h="s")],
 ["Aber nach zwanzig Minuten ist er nass geschwitzt. Und da wird klar: Das schafft niemand allein.", dict(c="bici", h="p", lento=1)],
])
bloco("hitze", "Problem 3: Die Hitze", tenso=1, falas=[
 ["Und ohne den elektrischen Lüfter beginnt das dritte Problem. Das, mit dem dieses Video angefangen hat.", M(c="ben", h="m", amb="heiss")],
 ["Ein ruhender Mensch gibt rund hundert Watt Wärme ab. Dreihundert Menschen sind dreißigtausend Watt.", dict(c="lousa", it=["1 Mensch ≈ 100 W", "× 300", "= 30.000 W"], q=[0.05, 0.4, 0.75], mex=1, h="p")],
 ["Dreißig Kilowatt. Das ist so viel wie fünfzehn Heizlüfter auf höchster Stufe, die Tag und Nacht laufen.", dict(c="obj", o="zahl", val="30 kW", sub="≈ 15 HEIZLÜFTER", h="m")],
 ["In einem Einfamilienhaus würde man bei dieser Leistung im Winter das Fenster aufreißen. Hier gibt es keine Fenster.", M(c="ben", h="p", amb="heiss")],
 ["Man könnte denken: Beton ist doch kalt. Draußen sind minus fünf Grad. Warum kühlt der Bunker nicht von selbst?", M(c="ben", h="c", amb="heiss")],
 ["Weil die Wände eines Hochbunkers bis zu zwei Meter dick sind. Sie schützen gegen Bomben. Und sie lassen Wärme kaum durch. In beide Richtungen.", dict(c="obj", o="schicht", nn=4, mat="2 m BETON", h="p", amb="heiss")],
 ["Beton speichert die Wärme. Tag drei: vierundzwanzig Grad. Tag vier: achtundzwanzig. Tag fünf: einunddreißig.", dict(c="obj", o="thermo", val="31 °C", pct=0.92, sobe=1, h="m", amb="heiss")],
 ["Und es ist nicht nur warm. Es ist feucht. Jeder Mensch gibt am Tag über einen Liter Wasser an die Luft ab. Dreihundert Menschen sind mehrere hundert Liter.", dict(c="lousa", it=["1 Mensch ≈ 1–1,5 L/Tag", "× 300", "≈ 300–450 L Wasser"], q=[0.05, 0.4, 0.75], mex=1, h="p", amb="heiss")],
 ["Die Wände tropfen. Die Kleidung trocknet nicht mehr. Und in feuchter Hitze kann der Körper sich kaum noch durch Schwitzen kühlen.", M(c="ben", h="m", amb="heiss")],
 ["Schweiß kühlt nur, wenn er verdunstet. Ist die Luft schon voll Wasser, läuft er einfach herunter. Der Körper heizt weiter auf.", dict(c="lista", tt="FEUCHTE HITZE", it=["-Schweiß verdunstet nicht", "-Körper kühlt nicht", "-Kreislauf versagt"], q=[0.1, 0.4, 0.7], h="m", amb="heiss")],
 ["Die Warnzeichen kennt jeder Sanitäter: Kopfschmerzen, Schwindel, Übelkeit, ein rotes, heißes Gesicht. Und irgendwann Verwirrung.", dict(c="lista", tt="HITZE-ALARM", it=["-Kopfschmerz, Schwindel", "-Übelkeit", "-Verwirrung"], q=[0.1, 0.4, 0.7], h="m", amb="heiss")],
 ["Am Nachmittag von Tag fünf bricht neben mir eine ältere Frau zusammen. Es ist Frau Berger.", M(c="ben", h="m", n=1, amb="heiss")],
])

bloco("kurbel", "Die Lösung: Kurbeln in Schichten", falas=[
 ["Wir legen sie auf den Boden, Beine hoch, nasse Tücher auf Stirn und Nacken, kleine Schlucke Wasser. Nach ein paar Minuten kommt sie zu sich.", M(c="ben", h="p", g=0.5, amb="heiss")],
 ["Und dann stehe ich auf eine Bank und sage etwas, das ich mich vorher nie getraut hätte.", M(c="ben", h="s", g=0.8, amb="heiss")],
 ["Wir brauchen eine Liste. Wer kurbelt wann.", dict(c="lista", tt="KURBEL-PLAN", it=["+Je 4 Personen", "+20 Minuten", "+Rund um die Uhr"], q=[0.1, 0.4, 0.7], h="s", amb="heiss")],
 ["Vier Leute pro Schicht, zwanzig Minuten. Bei dreihundert Menschen ist jeder nur ein paar Mal am Tag dran.", dict(c="lousa", it=["24 h = 72 Schichten", "× 4 Leute = 288", "≈ 1 Schicht pro Kopf"], q=[0.05, 0.4, 0.75], mex=1, h="s", amb="heiss")],
 ["Mehr frische Luft heißt: Die warme, feuchte Luft wird nach draußen gedrückt, und kühle, trockene Dezemberluft kommt herein.", M(c="duto", ar=1, h="s", amb="heiss")],
 ["Dazu: Alle, die nicht kurbeln, liegen still. Wer sich bewegt, macht mehr Wärme. Ein Mensch beim Treppensteigen gibt ein Vielfaches ab.", M(c="ben", h="n", amb="heiss")],
 ["Am Abend von Tag sechs zeigt das Thermometer siebenundzwanzig Grad. Am Tag sieben: vierundzwanzig.", dict(c="obj", o="thermo", val="24 °C", pct=0.7, h="s", d=7, amb="menge")],
])

bloco("kurbelnacht", "Tag 6: Meine Schicht um drei Uhr", falas=[
 ["Tag sechs, drei Uhr nachts. Meine Schicht an der Kurbel.", dict(c="bici", h="n", d=6, t="03:00", tc="y", lento=1)],
 ["Neben dem Lüfter hängt ein kleiner Luftmengenmesser. Eine rote Marke zeigt, wie schnell man kurbeln muss, damit genug Luft kommt.", M(c="obj", o="visor", r="LUFT", val="OK", cor="g", h="n")],
 ["Zwanzig Minuten klingen kurz. Nach zehn brennen die Arme. Ich kurbele trotzdem weiter. Unter mir schlafen dreihundert Menschen, und jeder Atemzug von ihnen hängt ein bisschen an meinen Armen.", dict(c="bici", h="p")],
 ["Neben mir kurbelt ein Junge, vielleicht vierzehn. Er zählt laut mit. Wir reden kein Wort. Aber als die Schicht vorbei ist, klatschen wir ab.", dict(c="bici", h="s")],
 ["Seitdem zeigt das Thermometer jeden Morgen ein bisschen weniger.", dict(c="obj", o="thermo", val="26 °C", pct=0.8, h="s", amb="heiss")],
])

bloco("hygiene", "Tag 7: Ohne Dusche", falas=[
 ["Tag sieben. Duschen gibt es nicht. Das Wasser reicht gerade zum Trinken und Händewaschen.", M(c="ben", h="c", d=7)],
 ["Also: ein nasser Lappen am Abend. Gesicht, Achseln, Füße. Und frische Socken, wenn man welche hat.", dict(c="lista", tt="KATZENWÄSCHE", it=["+Gesicht", "+Achseln", "+Füße"], q=[0.1, 0.4, 0.7], h="n")],
 ["Klingt eklig. Aber bei dreißig Grad und dreihundert Menschen ist Hautpflege kein Luxus. Wunde Haut entzündet sich schnell, und es gibt keinen Arzt.", M(c="ben", h="p")],
 ["Der Geruch? Nach dem zweiten Tag riecht man ihn nicht mehr. Die Nase gewöhnt sich an fast alles.", M(c="ben", h="s", g=0.4)],
])
bloco("wasser", "Problem 4: Wasser und Toiletten", falas=[
 ["Problem vier ist weniger spannend. Aber es entscheidet, ob es nach einer Woche Krankheiten gibt.", M(c="ben", h="c", d=8)],
 ["Wasser: Wer schwitzt, braucht mehr. Normal rechnet man mit zwei Litern pro Person und Tag. Bei dreißig Grad deutlich mehr.", dict(c="lousa", it=["2 L × 300 × 14 Tage", "= 8.400 Liter", "+ Hitze: mehr"], q=[0.05, 0.45, 0.8], mex=1, h="n")],
 ["Der Bunker hat Wassertanks. Aber niemand hat sie vorher gezählt. Also teilen wir zu: Jeder bekommt morgens und abends eine Flasche.", M(c="agua", h="p")],
 ["Wer zu wenig trinkt, merkt es erst spät. Dunkler Urin, Kopfschmerzen, Müdigkeit. Bei dieser Hitze ist Durst ein schlechter Ratgeber. Man muss trinken, bevor man Durst hat.", dict(c="lista", tt="ZU WENIG WASSER", it=["-Dunkler Urin", "-Kopfschmerzen", "-Müdigkeit"], q=[0.1, 0.4, 0.7], h="p")],
 ["Und die Toiletten. Acht Stück für dreihundert Menschen. Mit wenig Wasser zum Spülen.", dict(c="obj", o="zahl", val="8 WC", sub="FÜR 300 MENSCHEN", h="c")],
 ["Die wichtigste Regel im ganzen Bunker ist am Ende keine Regel über Strahlung oder Luft. Sondern: Hände waschen. Mit einem Kanister Wasser und Seife an jedem Ausgang der Toiletten.", dict(c="lista", tt="GEGEN KRANKHEIT", it=["+Hände waschen", "+Eigene Flasche", "+Kranke getrennt"], q=[0.1, 0.4, 0.7], h="s")],
 ["Auf engem Raum verbreitet sich ein Magen-Darm-Virus in Stunden. Und bei dieser Hitze ist Durchfall wirklich gefährlich, weil der Körper noch mehr Wasser verliert.", M(c="ben", h="p")],
])

bloco("essen", "Tag 8: Das Essen einteilen", falas=[
 ["Tag acht. Wir zählen den Vorrat. Und rechnen.", dict(c="estoque", h="c", d=8)],
 ["Ein Erwachsener braucht in Ruhe etwa zweitausend Kilokalorien am Tag. Das Bundesamt für Bevölkerungsschutz rechnet beim Notvorrat mit zweitausendzweihundert.", dict(c="lousa", it=["≈ 2.200 kcal pro Tag", "× 300 Menschen", "= 660.000 kcal pro Tag"], q=[0.05, 0.4, 0.75], mex=1, h="n")],
 ["Sechshundertsechzigtausend Kilokalorien. Jeden Tag. Das ist ein voller Lastwagen Essen pro Woche.", dict(c="obj", o="zahl", val="660.000", sub="KCAL PRO TAG", h="p")],
 ["Wir haben weniger. Also gibt es ab heute zwei Mahlzeiten statt drei. Wer still liegt, braucht weniger. Wer kurbelt, bekommt eine Extraportion.", dict(c="lista", tt="ESSEN", it=["+2 Mahlzeiten", "+Kurbler: Extra", "+Kinder zuerst"], q=[0.1, 0.4, 0.7], h="n")],
 ["Hungrig sind alle. Aber verhungern wird in vierzehn Tagen niemand. Ein gesunder Mensch hält ohne Essen deutlich länger durch als ohne Wasser.", M(c="ben", h="s")],
])

bloco("kinder", "Tag 9: Die Kinder", falas=[
 ["Tag neun. Im Bunker sind vierzig Kinder. Und Kinder halten Stillsitzen nicht vierzehn Tage aus.", M(c="ben", h="n", d=9)],
 ["Eine Lehrerin aus Reihe fünf gründet eine Schule. Zwei Stunden am Vormittag. Ohne Tafel, ohne Hefte. Rechnen mit den Zahlen aus dem Bunker.", M(c="lousa", it=["300 × 2 Liter", "= 600 Liter", "pro Tag"], q=[0.05, 0.4, 0.75], mex=1, h="s")],
 ["Die Kinder rechnen aus, wie viel Wasser wir brauchen, wie viele Schichten an der Kurbel nötig sind und wie viel Wärme wir alle zusammen machen.", M(c="ben", h="s")],
 ["Ein Junge sagt: Dann sind wir ja ein Kraftwerk. Alle lachen. Zum ersten Mal seit Tagen.", M(c="ben", h="s", g=0.7)],
])

bloco("menschen", "Problem 5: Die Menschen", tenso=1, falas=[
 ["Problem fünf hat mich am meisten überrascht. Nicht die Technik. Die Menschen.", M(c="ben", h="p", d=9)],
 ["Am Tag neun fehlt eine Packung Kekse aus dem gemeinsamen Vorrat. Und plötzlich schreien sich zwei erwachsene Männer an.", M(c="ben", h="m", n=1)],
 ["Dreihundert Fremde, wenig Schlaf, Hitze, Angst. Ein kleiner Funke reicht.", dict(c="obj", o="coracao", h="m")],
 ["Was hilft, ist nicht Härte. Sondern Ordnung, die jeder sehen kann.", M(c="ben", h="c", g=0.5)],
 ["Der Vorrat kommt in eine Ecke, die immer zwei Leute zusammen bewachen. Jeden Abend wird laut vorgelesen, was noch da ist.", dict(c="estoque", h="n", t="FÜR ALLE SICHTBAR", tc="y")],
 ["Jede Gruppe von zwanzig Leuten wählt eine Sprecherin. Die Sprecherinnen treffen sich zweimal am Tag.", dict(c="lista", tt="ORDNUNG", it=["+Vorrat offen zählen", "+Gruppen à 20", "+2 Treffen am Tag"], q=[0.1, 0.4, 0.7], h="s")],
 ["Klingt nach Schulklasse. Aber ab Tag zehn gibt es keinen Streit mehr über Essen.", M(c="ben", h="s", g=0.6)],
 ["Und der Mann, der nicht rauchen durfte? Er wird der beste Kurbler im ganzen Bunker. Er sagt, das Kurbeln sei das Einzige, was gegen die Unruhe hilft.", dict(c="bici", h="s")],
 ["Und die Kinder? Bekommen Aufgaben. Wasserflaschen verteilen, Schichten an der Kurbel ausrufen, die Liste führen. Kinder, die etwas zu tun haben, haben weniger Angst.", M(c="ben", h="s")],
])

bloco("krank", "Tag 10: Fieber in Reihe drei", tenso=1, falas=[
 ["Tag zehn. In Reihe drei haben vier Menschen Durchfall und Fieber.", M(c="ben", h="m", d=10)],
 ["Genau davor hatte ich Angst. Auf engem Raum steckt ein Magen-Darm-Virus in kurzer Zeit Dutzende an.", dict(c="obj", o="zahl", val="4 → 40?", sub="WENN NIEMAND HANDELT", h="m")],
 ["Wir richten eine Ecke für Kranke ein. Eigene Toilette, eigener Eimer, eigene Flaschen. Wer hilft, wäscht sich danach die Hände. Jedes Mal.", dict(c="lista", tt="ECKE FÜR KRANKE", it=["+Eigene Toilette", "+Eigene Flaschen", "+Danach Hände waschen"], q=[0.1, 0.4, 0.7], h="n")],
 ["Die Kranken bekommen die doppelte Wasserration. Bei Durchfall verliert der Körper Wasser und Salz, und bei dieser Wärme ist das schnell gefährlich.", M(c="agua", h="p")],
 ["Eine Krankenpflegerin aus Reihe sieben mischt Wasser mit etwas Zucker und Salz. Nach drei Tagen sind alle vier wieder auf den Beinen. Und es werden nicht mehr.", M(c="ben", h="s", g=0.6)],
])
bloco("licht", "Tag 11: Das Licht", falas=[
 ["Tag elf. Der Strom ist immer noch weg. Die Notbeleuchtung läuft über Batterien, und die werden schwächer.", M(c="escuro", k=1, h="p", d=11)],
 ["Wir sammeln alle Taschenlampen ein. Siebenundzwanzig Stück. Und wir legen fest: Pro Reihe brennt nachts nur eine.", dict(c="lista", tt="LICHT SPAREN", it=["+27 Taschenlampen", "+1 pro Reihe", "+Kurbellampe für die Toilette"], q=[0.1, 0.4, 0.7], h="n")],
 ["Auf dem Weg zur Toilette hängt eine Kurbellampe. Wer sie benutzt, kurbelt dreißig Mal für den Nächsten.", M(c="obj", o="kurbel", glow=1, h="s")],
 ["Es ist erstaunlich, wie viele Probleme verschwinden, wenn jede Regel einen kleinen, fairen Mechanismus hat.", M(c="ben", h="s", g=0.5)],
])

bloco("berger", "Tag 12: Frau Berger", falas=[
 ["Tag zwölf. Frau Berger erzählt mir endlich, warum sie so ruhig ist.", M(c="ben", h="n", d=12)],
 ["Sie war schon einmal hier. In genau diesem Bunker. Im Winter neunzehnhundertvierundvierzig. Da war sie fünf.", dict(c="obj", o="zahl", val="1944", sub="SCHON EINMAL HIER", h="s")],
 ["Sie sagt: Damals waren wir doppelt so viele. Es gab kein Licht, keine Kurbel, keinen Plan. Und die Erwachsenen haben sich um das Brot geprügelt.", M(c="escuro", k=1, h="p")],
 ["Diesmal, sagt sie, ist es anders. Diesmal hat jemand eine Liste gemacht.", M(c="ben", h="s")],
 ["Sie erzählt, dass ihre Mutter damals jede Nacht ein Lied gesungen hat, damit die Kinder nicht auf die Einschläge hören.", M(c="ben", h="p")],
 ["Am Abend singt Frau Berger dieses Lied in Reihe vier. Leise. Und nach und nach wird es im ganzen Bunker still.", M(c="ben", h="s", n=1)],
 ["Ich weiß nicht, was ich darauf sagen soll. Also gebe ich ihr meine Hälfte der Kekse. Sie nimmt nur einen.", M(c="ben", h="s", g=0.5)],
])

bloco("tuer", "Tag 13: Die Tür bleibt zu", falas=[
 ["Tag dreizehn. Eine Gruppe junger Männer will die Tür öffnen. Sie sagen: Draußen ist es seit Tagen ruhig.", M(c="ben", h="m", d=13)],
 ["Der Mann vom Katastrophenschutz stellt sich vor die Tür. Er sagt nur einen Satz: Wir gehen raus, wenn das Radio es sagt. Nicht vorher.", M(c="escuro", k=1, h="p")],
 ["Ich verstehe beide Seiten. Dreizehn Tage Hitze und Enge machen jeden verrückt. Aber wer die Tür zu früh öffnet, öffnet sie für alle dreihundert.", M(c="ben", h="c")],
 ["Am Ende stimmen die Sprecherinnen ab. Die Tür bleibt zu. Und die jungen Männer übernehmen freiwillig die Nachtschicht an der Kurbel.", M(c="bici", h="s")],
])

bloco("frage", "Deine Meinung", falas=[
 ["Kurze Frage an dich: Wenn die Tür bei dreihundert zugeht und du bist Nummer dreihundertundeins. Was würdest du tun?", dict(c="pergunta", h="n")],
 ["Schreib es in die Kommentare. Ich habe darauf bis heute keine gute Antwort.", dict(c="pergunta", h="p")],
])

bloco("tag14", "Tag 14: Die Tür geht auf", falas=[
 ["Tag vierzehn. Morgens um sieben geht das Licht an, wie jeden Tag. Aber diesmal kommt über das Kurbelradio die Durchsage: Die Gefahr ist vorbei. Sie können die Schutzräume verlassen.", M(c="obj", o="kurbel", glow=1, h="s", d=14)],
 ["Die Stahltür öffnet sich. Kalte Dezemberluft strömt herein. Dreihundert Menschen atmen gleichzeitig ein.", M(c="duto", ar=1, h="s")],
 ["Niemand drängelt. Die Kranken gehen zuerst, dann die Familien mit Kindern, dann der Rest. Genau so, wie es die Sprecherinnen am Abend vorher besprochen haben.", M(c="ben", h="s")],
 ["Frau Berger geht an meinem Arm die Treppe hoch. Oben bleibt sie stehen, schaut in den grauen Himmel und sagt: Diesmal war es besser.", M(c="ben", h="s", g=0.6)],
 ["Vierzehn Tage. Niemand ist gestorben. Drei sind kollabiert, alle drei wegen der Hitze. Nicht wegen der Kälte, nicht wegen der Bomben.", dict(c="lousa", it=["14 Tage · 300 Menschen", "0 Tote", "3 Kollapse: Hitze"], q=[0.05, 0.4, 0.75], mex=1, h="s")],
 ["Was ich gelernt habe: Ein Bunker ist kein Hotel. Er ist eine Maschine. Und die Maschine läuft nur, wenn dreihundert Menschen zusammen arbeiten.", M(c="ben", h="s", g=0.7)],
 ["Drei Zahlen nehme ich mit. Hundert Watt pro Mensch. Fünfhundert Liter Kohlendioxid pro Tag. Und fünfhundertneunundsiebzig Schutzräume für dreiundachtzig Millionen Menschen.", dict(c="lista", tt="3 ZAHLEN", it=["+100 W pro Mensch", "+500 L CO₂ pro Tag", "+579 Schutzräume"], q=[0.05, 0.4, 0.7], h="s")],
 ["Die letzte Zahl ist die, über die man in Deutschland gerade viel zu wenig redet.", dict(c="obj", o="zahl", val="579", sub="FÜR 83 MIO MENSCHEN", h="c")],
 ["Für die meisten von uns heißt das: Im Ernstfall ist der beste Schutzraum der eigene Keller oder ein Raum in der Mitte des Hauses, ohne Fenster. Und ein Vorrat für zehn Tage.", dict(c="lista", tt="WAS DU TUN KANNST", it=["+Keller oder Hausmitte", "+Vorrat für 10 Tage", "+Kurbelradio"], q=[0.05, 0.4, 0.7], h="s")],
 ["Wenn du sehen willst, welche Krise Ben als Nächstes durchrechnet, abonnier den Kanal.", dict(c="fim", tt="14 TAGE", sem=1)],
 ["Draußen liegt Schnee. Nach vierzehn Tagen bei dreißig Grad fühlt er sich an wie ein Geschenk.", dict(c="ben", h="s", amb="")],
])

FATOS = [
 "In Deutschland gibt es noch 579 öffentliche Schutzräume mit rund 478.000 Plätzen (BBK/BImA; Bundestag hib 40/2025).",
 "Laut Bundesregierung (hib 591/2026) sind diese Schutzräume aktuell weder funktions- noch einsatzbereit; das Bezirksamt Berlin Tempelhof-Schöneberg schreibt dasselbe.",
 "Die Schweiz hat rund 370.000 private und öffentliche Schutzräume, genug für praktisch alle Einwohner (kommunal.de).",
 "Schutzbelüfter haben neben dem Elektromotor einen Handkurbel- oder Fußpedalantrieb für Stromausfälle; Sandfilter reinigen die Luft (Schutzraum-Bauvorschriften, Schweizer Unterhaltsmerkblätter).",
 "Ein Mensch atmet am Tag rund 500 Liter CO₂ aus (National Academies, SMAC).",
 "Ein ruhender Mensch gibt rund 100 Watt Wärme ab (StMWi Bayern, DIN EN ISO 7730).",
 "Ein Mensch gibt am Tag etwa 1,0 bis 1,5 Liter Wasser an die Raumluft ab (Stadt Münster, Gesundheitsamt).",
 "Vorrat: 2 Liter Flüssigkeit pro Person und Tag (BBK).",
 "Die Geschichte ist ein durchgerechnetes Szenario. Temperaturen und Ausstattung des Bunkers sind ein Beispiel.",
]
FONTES = ["Deutscher Bundestag, hib 40/2025 und hib 591/2026: Öffentliche Schutzräume", "ZDFheute: Wie es um deutsche Bunker bestellt ist", "Bezirksamt Tempelhof-Schöneberg: Schutz suchen in Krisenfällen", "kommunal.de: Schutzräume, Kommunen gesucht", "Kanton Aargau / Luzern: Merkblatt Unterhalt von Schutzräumen (Handkurbel)", "National Academies: SMAC Vol. 2 (CO₂)", "StMWi Bayern: Raumklima (Wärmeabgabe)", "Stadt Münster: Feuchtigkeit in Wohnräumen", "BBK: Vorsorgen für Krisen und Katastrophen"]
EP = {"n": 9, "id": "bunker009-schutzraum", "pasta": "v09", "placa": "TAG",
      "titulos": ["Öffentlicher Bunker: 14 Tage mit 300 Fremden", "Warum es im Bunker 31 Grad heiß wird", "Bunker: Was nach 5 Tagen mit 300 Menschen passiert"],
      "hospedeiro": "galactichighway3000 5 Jahre Bunker-Überleben (450 mil) · POVY 30 Tage eingesperrt im Bunker (73 mil)",
      "gancho_desc": "14 Tage in einem öffentlichen Bunker mit 300 Fremden. Ben rechnet durch, warum nicht die Kälte, sondern die Hitze zum größten Problem wird. Luft, Wasser, Toiletten und Streit: mit echten Zahlen.",
      "coment": "Die Tür geht bei 300 zu und du bist Nummer 301. Was tust du?",
      "tags": "Bunker, Schutzraum, öffentlicher Bunker, 14 Tage im Bunker, Zivilschutz, Hochbunker, 579 Schutzräume, Luftalarm, Überleben, Survival Animation, Ben überlebt, Krisenvorsorge",
      "fatos": FATOS, "fontes": FONTES, "blocos": B}
json.dump(EP, open("/home/claude/ben/eps/ep09.json", "w"), ensure_ascii=False, indent=1)
pal = sum(len(f[0].split()) for b in B for f in b["falas"])
print("falas", sum(len(b["falas"]) for b in B), "palavras", pal, "≈ min", round(pal / 2.82 / 60, 1))
