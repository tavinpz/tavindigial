# Ben überlebt · ep08 "Eingeschneit: 48 Stunden im Auto" (DE). Gera ep08.json.
# Espinha (diferente do Blackout e do Atom): o TANQUE é o relógio. Começa na hora 14, no meio; vai em frente sem flashback longo.
# 1º bloco = S (quebra a crença: "o perigo não é a fome, é o combustível e o escapamento").
# Virada (~70%): Ben decide andar até a saída e quase se perde no branco.
import json

B = []
def bloco(id, cap, falas, tenso=0): B.append({"id": id, "cap": cap, "tenso": tenso, "falas": falas})
A = lambda **k: dict({"c": "auto"}, **k)

bloco("gancho", "Stunde 14", tenso=1, falas=[
 ["Eingeschneit. Stunde vierzehn auf der Autobahn. Minus zwölf Grad. Und mein Tank ist fast halb leer.", A(h="p", sn=0.55, li=0.3, d=14, rot="STUNDE", kalt=1, tmp="DRAUSSEN −12 °C", amb="auto")],
 ["Vor mir eine Schlange aus Lastwagen, die sich seit gestern Abend nicht bewegt hat. Hinter mir auch.", {"c": "bahn", "quer": 1, "lz": 1}],
 ["Und das Gefährlichste in diesem Auto ist nicht der Hunger. Es ist die Frage, wie lange meine Wärme noch reicht.", {"c": "obj", "o": "tank", "pct": 0.42, "val": "15 L", "h": "p", "n": 1}],
 ["Ich rechne dir vor, wie lange ein Auto im Schnee warm bleibt. Und welche zwei Fehler hier draußen wirklich töten.", A(h="c", sn=0.55, li=0.3)],
 ["Einen davon habe ich in Stunde dreißig fast selbst gemacht.", A(h="m", sn=0.6, li=0.2)],
])

bloco("wie", "Wie ich hier gelandet bin", falas=[
 ["Gestern, siebzehn Uhr. Ich fahre von Kassel nach Hause. Der Wetterbericht sagt Schnee. Ich denke: Das schaffe ich noch.", {"c": "bahn", "dia": 1, "lz": 0}],
 ["Kurz nach einer Steigung stellt sich ein Lastwagen quer. Dann ein zweiter. Hinter ihnen bleibt alles stehen.", {"c": "bahn", "quer": 1, "lz": 1, "t": "LKW QUER", "tc": "r"}],
 ["Das ist kein erfundenes Szenario. Im Februar zweitausendeinundzwanzig standen Autofahrer auf der A2 bei Bielefeld bis zu sechzehn Stunden fest.", {"c": "obj", "o": "zahl", "val": "16 h", "sub": "A2 · FEBRUAR 2021", "h": "n"}],
 ["Auf der A4 in Osthessen waren es fünfzehn. Die Leute haben die ganze Nacht in ihren Autos verbracht.", {"c": "obj", "o": "zahl", "val": "15 h", "sub": "A4 · OSTHESSEN", "h": "n"}],
 ["Ich spiele das weiter. Was, wenn es nicht sechzehn Stunden sind, sondern achtundvierzig?", A(h="c", sn=0.4, li=0.4)],
])

bloco("tank", "Die Tank-Rechnung", falas=[
 ["Die erste Rechnung, und sie ist die wichtigste: Wie lange läuft mein Motor noch?", {"c": "obj", "o": "tank", "pct": 0.42, "val": "15 L", "h": "c", "n": 1}],
 ["Im Leerlauf braucht ein Benziner laut ADAC etwa null Komma acht bis null Komma neun Liter pro Stunde.", {"c": "lousa", "it": ["Leerlauf: ≈ 0,9 L/h", "Tank: 15 L", "= ≈ 17 Stunden"], "q": [0.05, 0.5, 2], "mex": 1, "h": "n"}],
 ["Ich habe noch fünfzehn Liter. Wenn der Motor durchläuft, ist der Tank in etwa siebzehn Stunden leer.", {"c": "lousa", "it": ["Leerlauf: ≈ 0,9 L/h", "Tank: 15 L", "= ≈ 17 Stunden"], "q": [-1, -1, 0.2], "mex": 1, "h": "p"}],
 ["Siebzehn Stunden. Und dann? Dann sitze ich bei minus zwölf Grad in einer Blechkiste. Ohne Heizung.", A(h="m", sn=0.55, li=0.2)],
 ["Also mache ich, was Fernfahrer seit Jahrzehnten machen: Ich heize in Intervallen.", A(h="s", sn=0.55, li=0.4, g=0.6)],
 ["Denn die Heizung im Auto hat keine eigene Wärmequelle. Sie nimmt die Abwärme vom Motor. Motor aus heißt: Heizung aus.", A(h="n", sn=0.55, li=0.3)],
 ["Zehn Minuten pro Stunde Motor an. Dann wieder aus.", {"c": "lista", "tt": "INTERVALLE", "it": ["+10 Min Motor an", "+50 Min Motor aus", "+Jede Stunde"], "q": [0.1, 0.4, 0.7], "h": "s"}],
 ["Zehn Minuten sind ein Sechstel der Stunde. Statt null Komma neun Litern brauche ich nur noch etwa null Komma fünfzehn.", {"c": "lousa", "it": ["0,9 L ÷ 6", "≈ 0,15 L pro Stunde", "15 L = ≈ 100 Stunden"], "q": [0.05, 0.4, 0.75], "mex": 1, "h": "s"}],
 ["Aus siebzehn Stunden werden so rund hundert. Mit demselben Tank.", {"c": "obj", "o": "zahl", "val": "17 → 100 h", "sub": "GLEICHER TANK", "h": "s"}],
 ["Der Preis: In den fünfzig Minuten dazwischen wird es kalt. Richtig kalt.", A(h="p", sn=0.55, li=0.2, mo=0)],
])

bloco("vorher", "Was ich vorher hätte tun sollen", falas=[
 ["Wenn ich ehrlich bin, hat das Problem nicht in Stunde null angefangen. Sondern an der Tankstelle, an der ich vorbeigefahren bin.", {"c": "bahn", "dia": 1, "lz": 0}],
 ["Der ADAC sagt es seit Jahren: Im Winter auf langen Fahrten den Tank voll halten. Damit man im Stau heizen kann.", {"c": "obj", "o": "tank", "pct": 0.95, "val": "VOLL", "h": "c", "n": 1}],
 ["Dazu Decken, Handschuhe, Mütze, warme Getränke und ein Radio. Die Liste ist kurz. Und fast niemand hat sie im Auto.", {"c": "lista", "tt": "WINTER-AUTO", "it": ["+Voller Tank", "+Decke, Mütze, Handschuhe", "+Thermoskanne + Radio"], "q": [0.05, 0.4, 0.7], "h": "n"}],
 ["Ich hatte eine Decke, weil ich mal umgezogen bin. Und eine Thermoskanne, weil ich morgens Kaffee mitnehme. Reines Glück.", A(h="c", sn=0.6, li=0.3)],
])

bloco("nachbarn", "Stunde 16: Das Auto hinter mir", falas=[
 ["Stunde sechzehn. Im Auto hinter mir brennt seit Stunden kein Licht mehr. Und der Motor läuft auch nicht.", {"c": "bahn", "lz": 0.3, "d": 16}],
 ["Ich klopfe an die Scheibe. Drinnen sitzt eine Frau mit ihrem Sohn. Er ist vielleicht sechs.", A(h="p", sn=0.6, li=0.2)],
 ["Sie heißt Frau Yilmaz. Ihr Tank ist leer. Sie ist mit dem letzten Strich losgefahren, weil sie nur kurz zur Oma wollte.", {"c": "obj", "o": "tank", "pct": 0.02, "val": "0 L", "h": "m", "n": 1}],
 ["Ihr Auto hat jetzt fünf Grad. Und es wird mit jeder Stunde kälter.", {"c": "obj", "o": "thermo", "val": "5 °C", "pct": 0.22, "h": "m", "n": 1}],
 ["Ich mache das Einzige, was Sinn ergibt: Ich hole die beiden zu mir ins Auto.", A(h="s", sn=0.6, li=0.4, g=0.7)],
 ["Und das ist nicht nur nett. Das ist Physik.", A(h="s", sn=0.6, li=0.4)],
 ["Ein ruhender Mensch gibt rund hundert Watt Wärme ab. Drei Menschen in einem Auto sind dreihundert Watt. Wie ein kleiner Heizlüfter, der nie ausgeht.", {"c": "lousa", "it": ["1 Mensch ≈ 100 W", "3 Menschen ≈ 300 W", "= kleiner Heizlüfter"], "q": [0.05, 0.4, 0.75], "mex": 1, "h": "s"}],
 ["Mein Benzin reicht jetzt für drei. Und das Auto kühlt zwischen den Intervallen langsamer aus.", {"c": "obj", "o": "tank", "pct": 0.4, "val": "14 L", "h": "s", "n": 1}],
 ["Emil sitzt hinten, eingewickelt in meine Decke. Er fragt: Warum machst du den Motor immer wieder aus?", A(h="n", sn=0.6, li=0.4)],
 ["Ich erkläre es ihm. Und merke, wie mich das selbst beruhigt.", A(h="s", sn=0.6, li=0.4)],
])

bloco("auspuff", "Stunde 15: Der Auspuff", tenso=1, falas=[
 ["Stunde fünfzehn. Bevor ich den Motor anlasse, steige ich aus. Jedes Mal.", {"c": "heck", "zu": 0.7, "h": "p", "d": 15}],
 ["Denn hier lauert Fehler Nummer eins. Der Schnee wächst. Und irgendwann liegt er über dem Auspuff.", {"c": "heck", "zu": 0.95, "h": "m", "t": "AUSPUFF ZU", "tc": "r"}],
 ["Dann können die Abgase nicht mehr weg. Sie drücken sich unter das Auto und kriechen durch jede Ritze nach innen.", {"c": "heck", "zu": 0.95, "h": "m"}],
 ["Abgase enthalten Kohlenmonoxid. Und wer es einatmet, wird müde, bekommt Kopfschmerzen und schläft ein. Manchmal für immer.", {"c": "obj", "o": "visor", "r": "CO", "val": "ALARM", "cor": "r", "h": "m", "n": 1}],
 ["Also räume ich vor jedem Start den Schnee hinter dem Auto weg. Mit den Händen, mit dem Eiskratzer, mit allem, was ich habe.", {"c": "heck", "zu": 0.3, "frei": 1, "h": "n", "g": 0.7}],
 ["Und solange der Motor läuft, mache ich das Fenster auf der windabgewandten Seite einen Spalt auf.", A(h="n", sn=0.5, li=0.6, mo=1)],
 ["Zwei Handgriffe. Jede Stunde. Sie kosten fünf Minuten in der Kälte. Und sie sind der Unterschied zwischen Aufwachen und nicht mehr aufwachen.", {"c": "lista", "tt": "VOR JEDEM START", "it": ["+Auspuff freischaufeln", "+Fenster einen Spalt auf", "+Nie mit Motor schlafen"], "q": [0.05, 0.35, 0.65], "h": "p"}],
])

bloco("kaelte", "Stunde 17: Wie schnell ein Auto auskühlt", falas=[
 ["Stunde siebzehn. Motor aus. Ich schaue auf das Thermometer im Armaturenbrett.", A(h="p", sn=0.6, li=0.3, d=17, tmp="IM AUTO 18 °C")],
 ["Achtzehn Grad. Nach zehn Minuten: zwölf. Nach einer halben Stunde: sechs.", {"c": "obj", "o": "thermo", "val": "6 °C", "pct": 0.25, "h": "m", "n": 1, "tmp": "IM AUTO 6 °C"}],
 ["Ein Auto ist im Grunde eine Kiste aus Blech und Glas. Glas hält kaum Wärme. Die Scheiben ziehen sie einfach nach draußen.", A(h="c", sn=0.6, li=0.3)],
 ["Aber die Kälte draußen ist nicht mein einziger Gegner. Der zweite ist der Wind.", {"c": "bahn", "lz": 1}],
 ["Bei minus zwölf Grad und dreißig Kilometern pro Stunde Wind fühlt sich die Haut an wie bei etwa minus zweiundzwanzig.", {"c": "lousa", "it": ["Luft: −12 °C", "Wind: 30 km/h", "Gefühlt: ≈ −22 °C"], "q": [0.05, 0.35, 0.7], "mex": 1, "h": "p"}],
 ["Im Auto bin ich vor dem Wind geschützt. Das ist der Grund, warum alle Experten dasselbe sagen: Bleib im Fahrzeug.", A(h="s", sn=0.6, li=0.3, a=0.7)],
 ["Merk dir diesen Satz. Ich werde ihn in ein paar Stunden vergessen.", A(h="p", sn=0.6, li=0.3)],
])

bloco("schichten", "Stunde 18: Was ich anziehe", falas=[
 ["Stunde achtzehn. Ich mache eine Inventur. Alles, was im Auto ist, wird jetzt Kleidung.", A(h="n", sn=0.6, li=0.3, d=18)],
 ["Eine Wolldecke aus dem Kofferraum. Eine Warnweste. Zwei Paar Socken aus der Sporttasche. Und eine alte Zeitung.", {"c": "lista", "tt": "IM KOFFERRAUM", "it": ["+Wolldecke", "+Socken × 2", "+Zeitung"], "q": [0.1, 0.4, 0.7], "h": "s"}],
 ["Die Zeitung kommt unter den Pullover. Zerknülltes Papier hält Luft fest. Und stehende Luft isoliert.", A(h="s", sn=0.6, li=0.3, g=0.5, kalt=2)],
 ["Am meisten Wärme verliere ich über Kopf, Hände und Füße. Also: Mütze auf, Handschuhe an, Füße hoch vom kalten Boden.", {"c": "lista", "tt": "WÄRME HALTEN", "it": ["+Kopf bedecken", "+Hände in die Achseln", "+Füße vom Boden weg"], "q": [0.1, 0.4, 0.7], "h": "n"}],
 ["Und ich nehme die Decke nicht um die Schultern. Ich wickle sie um meine Beine und um die Füße. Dort ist es im Auto am kältesten.", A(h="n", sn=0.6, li=0.3)],
])

bloco("eis", "Stunde 19: Eis auf der Innenseite", falas=[
 ["Stunde neunzehn. Ich wache aus einem kurzen Schlaf auf, und die Scheiben sind von innen weiß.", A(h="c", sn=0.65, li=0.3, d=19, da=1)],
 ["Kein Schnee. Eis. Auf der Innenseite.", A(h="p", sn=0.65, li=0.3, da=1)],
 ["Das kommt von uns. Jeder Mensch atmet am Tag etwa ein bis anderthalb Liter Wasser aus. Wir sind zu dritt in einem kleinen Auto.", {"c": "lousa", "it": ["1 Mensch: ≈ 1–1,5 L/Tag", "× 3 Personen", "= bis 4,5 L Wasser"], "q": [0.05, 0.4, 0.75], "mex": 1, "h": "n"}],
 ["Die feuchte Luft trifft auf das eiskalte Glas, und das Wasser friert fest. Kondenswasser, nur bei minus zwölf.", A(h="n", sn=0.65, li=0.3, da=1)],
 ["Das Problem ist nicht nur, dass man nichts sieht. Die Feuchtigkeit zieht in Jacken und Decken. Und nasser Stoff wärmt viel schlechter.", A(h="p", sn=0.65, li=0.3, da=1)],
 ["Also lassen wir während der Heizphase ein Fenster einen Spalt offen. Ein bisschen Wärme geht verloren. Aber die nasse Luft geht mit.", A(h="s", sn=0.65, li=0.6, mo=1)],
])

bloco("wasser", "Stunde 20: Schnee essen?", falas=[
 ["Stunde zwanzig. Ich habe Durst. Und draußen liegen Tonnen von Wasser.", A(h="c", sn=0.7, li=0.3, d=20)],
 ["Die Versuchung ist groß, einfach eine Handvoll Schnee zu essen. Und genau das sollte man nicht tun.", {"c": "obj", "o": "garrafa", "h": "c", "n": 1}],
 ["Um ein Kilo Schnee zu schmelzen, braucht man etwa dreihundertdreißig Kilojoule. Danach muss das Wasser noch auf Körpertemperatur.", {"c": "lousa", "it": ["1 kg Schnee schmelzen", "≈ 334 kJ ≈ 80 kcal", "+ auf 37 °C ≈ 37 kcal"], "q": [0.05, 0.4, 0.8], "mex": 1, "h": "n"}],
 ["Zusammen sind das über hundert Kilokalorien. Die holt sich der Körper aus meiner Wärme. Genau die Wärme, die ich gerade verteidige.", {"c": "obj", "o": "zahl", "val": "≈ 117 kcal", "sub": "PRO LITER SCHNEE", "h": "p"}],
 ["Also schmelze ich den Schnee mit dem Auto. Flasche voll Schnee, vor die Lüftung, wenn der Motor läuft.", A(h="s", sn=0.7, li=0.6, mo=1)],
 ["Das Auto bezahlt die Energie aus dem Tank. Nicht mein Körper.", A(h="s", sn=0.7, li=0.6, mo=1, g=0.6)],
 ["Zu essen habe ich: eine Tüte Studentenfutter und zwei Äpfel. Das ist nicht viel. Aber es ist Brennstoff.", {"c": "obj", "o": "lata", "cor2": "#e2b33c", "h": "n", "n": 1}],
 ["Der Körper verbrennt Essen zu Wärme. Wer friert, braucht mehr davon. Ich teile mir alles in kleine Portionen ein.", A(h="n", sn=0.7, li=0.3)],
])

bloco("trinken", "Stunde 21: Nicht aufhören zu trinken", falas=[
 ["Stunde einundzwanzig. Frau Yilmaz trinkt fast nichts. Ich frage sie, warum.", A(h="c", sn=0.7, li=0.3, d=21)],
 ["Sie sagt: Wo soll ich denn hier aufs Klo gehen?", A(h="n", sn=0.7, li=0.3)],
 ["Genau so denken viele im Stau. Und es ist ein Fehler.", A(h="p", sn=0.7, li=0.3)],
 ["Wer zu wenig trinkt, hat weniger Blut, das Wärme in Hände und Füße bringt. Kälte und Durst verstärken sich gegenseitig.", {"c": "lista", "tt": "DURST + KÄLTE", "it": ["-Weniger Blutvolumen", "-Kalte Hände, Füße", "-Schlechtere Laune"], "q": [0.1, 0.4, 0.7], "h": "p"}],
 ["Also bauen wir eine Lösung. Eine leere Flasche mit Deckel für Emil. Für uns Große: die Leitplanke, hinter einem Lastwagen, mit Warnweste.", {"c": "obj", "o": "garrafa", "h": "s", "n": 1}],
 ["Peinlich? Vielleicht. Aber nach achtundvierzig Stunden interessiert das niemanden mehr.", A(h="s", sn=0.7, li=0.3, g=0.6)],
])

bloco("handy", "Stunde 23: Akku und Licht", falas=[
 ["Stunde dreiundzwanzig. Mein Handy hat noch zwanzig Prozent.", {"c": "obj", "o": "handy", "val": "20 %", "h": "p", "d": 23, "n": 1}],
 ["Kälte frisst Akkus. Also stecke ich das Handy in die Innentasche, direkt an den Körper.", A(h="n", sn=0.75, li=0.3)],
 ["Laden nur, wenn der Motor läuft. Sonst ziehe ich die Autobatterie leer, und dann springt der Motor gar nicht mehr an.", {"c": "lista", "tt": "STROM SPAREN", "it": ["-Laden bei Motor aus", "+Handy am Körper", "+Warnblinker nur kurz"], "q": [0.1, 0.4, 0.7], "h": "p"}],
 ["Im Radio sagen sie: Räumfahrzeuge kommen nicht durch, die Lastwagen müssen erst geborgen werden. Bleiben Sie in Ihren Fahrzeugen.", A(h="p", sn=0.75, li=0.3)],
 ["Ich schreibe meiner Schwester eine Nachricht: Mir geht es gut. Ich stehe auf der A7. Ich melde mich alle sechs Stunden.", {"c": "obj", "o": "handy", "val": "SMS", "h": "s", "n": 1}],
 ["Dann schalte ich es aus. Ein Akku, der morgen noch funktioniert, ist mehr wert als zwei Stunden Videos heute.", A(h="s", sn=0.75, li=0.2)],
])

bloco("bilanz", "Stunde 24: Ein Tag Bilanz", falas=[
 ["Stunde vierundzwanzig. Ein ganzer Tag auf der Autobahn. Zeit für eine ehrliche Bilanz.", {"c": "obj", "o": "tank", "pct": 0.34, "val": "12 L", "h": "n", "n": 1, "d": 24}],
 ["Im Tank sind noch zwölf Liter. Davon brauchen wir pro Stunde etwa null Komma fünfzehn.", {"c": "lousa", "it": ["12 L ÷ 0,15 L/h", "= ≈ 80 Stunden", "Reicht bis Sonntag"], "q": [0.05, 0.45, 0.8], "mex": 1, "h": "s"}],
 ["Das reicht für mehr als drei Tage. Der Sprit ist nicht mehr das Problem.", A(h="s", sn=0.75, li=0.3)],
 ["Essen: Die Äpfel sind weg. Das Studentenfutter reicht noch für einen Tag, wenn wir es zu dritt teilen.", {"c": "obj", "o": "lata", "cor2": "#e2b33c", "h": "p", "n": 1}],
 ["Wasser: zwei Flaschen geschmolzener Schnee. Gut.", {"c": "obj", "o": "garrafa", "h": "s", "n": 1}],
 ["Und wir drei? Müde, kalt, aber klar im Kopf. Noch.", A(h="p", sn=0.75, li=0.3)],
 ["Dieses Noch macht mir am meisten Sorgen. Denn Kälte macht nicht nur den Körper langsam. Sie macht auch das Denken langsam.", A(h="m", sn=0.75, li=0.2)],
])

bloco("nacht2", "Stunde 26: Die zweite Nacht", tenso=1, falas=[
 ["Stunde sechsundzwanzig. Die zweite Nacht. Ich habe kaum geschlafen.", A(h="p", sn=0.85, li=0.1, d=26, kalt=2, tmp="IM AUTO 2 °C")],
 ["Ich zittere. Das ist gut und schlecht zugleich.", A(h="m", sn=0.85, li=0.1)],
 ["Gut, weil Zittern die letzte Heizung ist, die der Körper selbst anschaltet. Schlecht, weil sie Energie verbrennt, die ich kaum noch habe.", {"c": "obj", "o": "zahl", "val": "ZITTERN", "sub": "HEIZT, ABER KOSTET", "h": "p"}],
 ["Sinkt die Körpertemperatur unter fünfunddreißig Grad, beginnt die Unterkühlung. Man wird langsam, verwirrt und trifft schlechte Entscheidungen.", {"c": "obj", "o": "thermo", "val": "35 °C", "pct": 0.5, "h": "m", "n": 1, "t": "KÖRPER", "tc": "r"}],
 ["Schlechte Entscheidungen. Darauf komme ich gleich zurück.", A(h="m", sn=0.85, li=0.1)],
 ["Ich mache Übungen im Sitzen. Arme kreisen. Füße gegen den Boden pressen. Zehn Mal, Pause, zehn Mal.", A(h="n", sn=0.85, li=0.1, g=0.9)],
 ["Nicht so viel, dass ich schwitze. Nasser Stoff wärmt kaum noch. Nur so viel, dass das Blut in den Füßen bleibt.", A(h="n", sn=0.85, li=0.1, g=0.5)],
])

bloco("batterie", "Stunde 28: Springt er noch an?", tenso=1, falas=[
 ["Stunde achtundzwanzig. Ich drehe den Schlüssel. Der Anlasser stöhnt. Einmal. Zweimal.", A(h="m", sn=0.85, li=0.1, d=28)],
 ["Kälte ist Gift für Autobatterien. Die Chemie darin wird träge. Bei starkem Frost liefert sie deutlich weniger Strom, und der kalte Motor braucht mehr.", {"c": "lista", "tt": "BATTERIE IM FROST", "it": ["-Weniger Leistung", "-Zäher Motor", "+Regelmäßig starten"], "q": [0.1, 0.4, 0.7], "h": "p"}],
 ["Beim dritten Mal springt er an. Ich atme aus.", A(h="s", sn=0.85, li=0.5, mo=1)],
 ["Ab jetzt weiß ich: Die zehn Minuten pro Stunde sind nicht nur für die Wärme. Sie laden auch die Batterie nach.", A(h="s", sn=0.85, li=0.5, mo=1, g=0.5)],
 ["Licht, Warnblinker, Handy laden, alles läuft nur noch, wenn der Motor an ist. Sonst steht hier in ein paar Stunden ein toter Kasten.", A(h="n", sn=0.85, li=0.5, mo=1)],
])

bloco("fehler", "Stunde 30: Der Fehler", tenso=1, falas=[
 ["Stunde dreißig. Emil hustet. Der Morgen kommt. Und mit ihm die dümmste Idee, die ich je hatte.", {"c": "bahn", "dia": 1, "lz": 0.4, "d": 30}],
 ["Auf meinem Navi ist die nächste Ausfahrt nur sechs Kilometer entfernt. Dort ist ein Dorf. Mit Häusern. Mit Heizungen.", {"c": "obj", "o": "zahl", "val": "6 KM", "sub": "BIS ZUR AUSFAHRT", "h": "c"}],
 ["Sechs Kilometer. Das sind zu Fuß vielleicht eineinhalb Stunden. Das schaffe ich doch.", A(h="s", sn=0.85, li=0.4)],
 ["Ich sage Frau Yilmaz: Ich hole Hilfe für Emil. Ich steige aus. Ich gehe los, am Rand der Fahrbahn, an den Lastwagen vorbei.", {"c": "bahn", "dia": 1, "lz": 0.4}],
 ["Nach zweihundert Metern kommt der Wind. Und mit ihm eine Wand aus Schnee.", {"c": "obj", "o": "zahl", "val": "−22 °C", "sub": "GEFÜHLT, IM WIND", "h": "m"}],
 ["Ich sehe meine eigenen Hände nicht mehr. Ich sehe die Lastwagen nicht mehr. Ich sehe nur noch Weiß.", {"c": "weiss", "h": "m"}],
 ["Und dann merke ich: Ich weiß nicht mehr, wo mein Auto steht.", {"c": "weiss", "h": "m", "t": "WO IST DAS AUTO?", "tc": "r"}],
 ["Mein Herz rast. Genau so sterben Menschen in Schneestürmen. Nicht im Auto. Auf dem Weg weg vom Auto.", {"c": "obj", "o": "coracao", "h": "m"}],
 ["Ich bleibe stehen. Ich drehe mich nicht im Kreis. Ich gehe meine eigenen Spuren zurück, Schritt für Schritt, solange der Wind sie noch nicht zugeweht hat.", {"c": "bahn", "dia": 1, "lz": 1}],
 ["Und dann höre ich etwas. Eine Hupe. Kurz, lang, kurz. Immer wieder.", {"c": "weiss", "h": "p"}],
 ["Frau Yilmaz. Sie hat gesehen, wie ich im Weiß verschwunden bin. Und sie hupt jede halbe Minute.", {"c": "weiss", "h": "p", "t": "HUPE", "tc": "y"}],
 ["Ich gehe dem Geräusch nach. Nach zehn Minuten sehe ich ein rotes Licht. Mein Warnblinker. Dann mein Auto.", A(h="p", sn=0.85, li=0.5, d=31)],
 ["Wer sich im Schneesturm verirrt, sollte stehen bleiben und sich bemerkbar machen, statt blind weiterzulaufen. Ich hatte Glück, dass jemand gehupt hat.", {"c": "lista", "tt": "VERIRRT IM SCHNEE", "it": ["+Stehen bleiben", "+Spuren zurück", "+Rufen, Licht, 112"], "q": [0.1, 0.4, 0.7], "h": "n"}],
 ["Erinnerst du dich an den Satz von vorhin? Bleib im Fahrzeug. Ich hatte ihn vergessen. Weil mein Kopf vor Kälte schon nicht mehr klar war.", A(h="p", sn=0.85, li=0.3)],
])

bloco("aufwaermen", "Stunde 31: Richtig aufwärmen", falas=[
 ["Stunde einunddreißig. Ich sitze wieder im Auto. Meine Hände sind weiß und taub.", A(h="m", sn=0.85, li=0.5, d=31, kalt=2)],
 ["Frau Yilmaz will sie mit Schnee abreiben. Das hat ihr Opa so gemacht.", A(h="c", sn=0.85, li=0.5)],
 ["Das ist ein alter Mythos. Reiben verletzt das gefrorene Gewebe zusätzlich, und Schnee kühlt noch weiter.", {"c": "lista", "tt": "AUFWÄRMEN", "it": ["-Mit Schnee reiben", "+Unter die Achseln", "+Warm trinken"], "q": [0.1, 0.4, 0.7], "h": "n"}],
 ["Richtig ist: langsam aufwärmen. Hände unter die eigenen Achseln. Motor an. Ein Schluck Tee aus der Thermoskanne, die ich mir aufgehoben hatte.", A(h="s", sn=0.85, li=0.6, mo=1)],
 ["Nach zwanzig Minuten kribbeln die Finger. Es tut weh. Und das ist ein gutes Zeichen. Das Blut kommt zurück.", A(h="p", sn=0.85, li=0.6, mo=1)],
 ["Emil sieht mich an und sagt: Du hast doch selbst gesagt, man soll im Auto bleiben. Er hat recht.", A(h="c", sn=0.85, li=0.5)],
])

bloco("warum", "Warum Bleiben fast immer richtig ist", falas=[
 ["Warum ist das Auto so wichtig? Drei Gründe.", {"c": "lista", "tt": "IM AUTO BLEIBEN", "it": ["+Schutz vor Wind", "+Retter finden dich", "+Wärme im Tank"], "q": [0.05, 0.4, 0.7], "h": "s"}],
 ["Erstens: Es hält den Wind ab. Und der Wind macht aus minus zwölf gefühlte minus zweiundzwanzig.", {"c": "lousa", "it": ["Draußen + Wind: −22", "Im Auto, Motor aus: ≈ 0", "Mit Motor: ≈ 15"], "q": [0.05, 0.4, 0.75], "mex": 1, "h": "s"}],
 ["Zweitens: Ein Auto ist groß und rot und hat Licht. Einen einzelnen Menschen im Schneesturm findet niemand.", A(h="s", sn=0.85, li=0.5)],
 ["Und drittens: Im Tank steckt Wärme für viele Stunden. Draußen habe ich nur das, was ich am Körper trage.", {"c": "obj", "o": "tank", "pct": 0.3, "val": "11 L", "h": "s", "n": 1}],
])

bloco("emil", "Stunde 35: Ein Spiel gegen die Zeit", falas=[
 ["Stunde fünfunddreißig. Emil langweilt sich. Und ein gelangweiltes Kind in einem kalten Auto ist ein unruhiges Kind.", A(h="n", sn=0.9, li=0.3, d=35)],
 ["Also erfinden wir ein Spiel. Jede Stunde darf Emil den Motor anlassen. Aber nur, wenn er vorher die Rechnung kann.", A(h="s", sn=0.9, li=0.4, g=0.6)],
 ["Wie viel Benzin brauchen zehn Minuten? Ein Sechstel von null Komma neun. Er rechnet mit den Fingern. Null Komma fünfzehn.", {"c": "lousa", "it": ["0,9 L ÷ 6", "= 0,15 L", "Emil: richtig!"], "q": [0.05, 0.45, 0.8], "mex": 1, "h": "s"}],
 ["Er strahlt. Und für zehn Minuten vergisst er, dass er friert.", A(h="s", sn=0.9, li=0.6, mo=1)],
 ["Das ist der Teil, den keine Liste erklärt. Wer etwas zu tun hat, hält länger durch.", A(h="n", sn=0.9, li=0.5)],
])

bloco("helfer", "Stunde 38: Klopfen an der Scheibe", falas=[
 ["Stunde achtunddreißig. Es klopft an der Scheibe.", A(h="m", sn=0.9, li=0.3, d=38)],
 ["Ein Helfer vom Roten Kreuz. Auf einem Quad, zwischen den Lastwagen. Er verteilt heißen Tee und Decken.", {"c": "bahn", "dia": 1, "helfer": 1, "lz": 1}],
 ["Genau so haben es Feuerwehr, Rotes Kreuz und THW auch in den echten Schnee-Staus gemacht. Heißgetränke von Auto zu Auto.", {"c": "bahn", "dia": 1, "helfer": 1, "lz": 1, "t": "TEE + DECKEN", "tc": "g"}],
 ["Er schaut sich Emil an, misst bei ihm Fieber, gibt ihm einen zweiten Tee. Nur eine Erkältung. Dann fragt er mich, ob mein Auspuff frei ist.", A(h="s", sn=0.9, li=0.5)],
 ["Ich sage ja. Zum ersten Mal seit Stunden bin ich stolz auf mich.", A(h="s", sn=0.9, li=0.5, g=0.6)],
 ["Er sagt: Die Lastwagen werden gerade geborgen. Noch ein paar Stunden. Bleiben Sie im Auto.", A(h="s", sn=0.9, li=0.5, a=0.7)],
 ["Diesmal muss mir das niemand zweimal sagen.", A(h="s", sn=0.9, li=0.5)],
])

bloco("zehen", "Stunde 42: Die Zehen", falas=[
 ["Stunde zweiundvierzig. Ich ziehe einen Schuh aus und schaue mir meine Zehen an.", A(h="p", sn=0.9, li=0.4, d=42)],
 ["Erfrierungen beginnen leise. Die Haut wird blass, fühlt sich wachsartig an und wird taub.", {"c": "lista", "tt": "ERFRIERUNG", "it": ["-Blass, wachsartig", "-Taub", "-Hart beim Drücken"], "q": [0.1, 0.4, 0.7], "h": "p"}],
 ["Meine Zehen sind rot und kalt, aber ich spüre sie. Glück gehabt.", A(h="s", sn=0.9, li=0.4)],
 ["Die nassen Socken vom Ausflug in Stunde dreißig kommen auf das Armaturenbrett, vor die Lüftung. Die trockenen aus der Sporttasche an die Füße.", A(h="n", sn=0.9, li=0.6, mo=1)],
 ["Trockene Socken. Es klingt lächerlich. Aber in einem eingeschneiten Auto sind sie mehr wert als ein voller Kühlschrank zu Hause.", A(h="s", sn=0.9, li=0.6, mo=1, g=0.6)],
])

bloco("frage", "Deine Meinung", falas=[
 ["Kurze Frage an dich: Wärst du in Stunde dreißig auch losgelaufen? Ehrlich?", {"c": "pergunta", "h": "n"}],
 ["Schreib es in die Kommentare. Ich glaube, mehr Leute hätten es versucht, als zugeben würden.", {"c": "pergunta", "h": "s"}],
])

bloco("bergung", "Stunde 45: Warum es so lange dauert", falas=[
 ["Stunde fünfundvierzig. Warum dauert das alles so lange? Emil fragt es zum zehnten Mal. Und diesmal kann ich es ihm erklären.", {"c": "bahn", "dia": 1, "quer": 1, "lz": 1, "d": 45}],
 ["Ein querstehender Lastwagen wiegt bis zu vierzig Tonnen. Den schiebt man nicht einfach weg. Er muss mit einem Kran oder einem schweren Abschleppwagen geborgen werden.", {"c": "obj", "o": "zahl", "val": "40 t", "sub": "PRO LASTWAGEN", "h": "n"}],
 ["Und der Abschleppwagen steckt selbst im Stau. Genau wie das Räumfahrzeug. Die Rettungsgasse ist zugeschneit.", {"c": "bahn", "dia": 1, "quer": 1, "lz": 1}],
 ["Also arbeiten sie sich von vorne nach hinten durch. Lastwagen für Lastwagen. Bei jedem fällt neuer Schnee.", {"c": "bahn", "dia": 1, "quer": 1, "lz": 1, "t": "LKW FÜR LKW", "tc": "y"}],
 ["Emil nickt. Dann schläft er ein. Mit der Mütze über den Augen.", A(h="s", sn=0.9, li=0.4)],
])

bloco("ende", "Stunde 48: Der Räumdienst", falas=[
 ["Stunde achtundvierzig. Ein Brummen, das langsam lauter wird. Orange Lichter im Schnee.", {"c": "bahn", "dia": 1, "raeum": 1, "lz": 1, "d": 48}],
 ["Der Räumdienst. Hinter ihm fahren die ersten Lastwagen wieder an.", {"c": "bahn", "dia": 1, "raeum": 1, "lz": 1, "t": "FREI", "tc": "g"}],
 ["Ich habe noch acht Liter im Tank. Mit Dauerbetrieb wäre er seit über einem Tag leer. Frau Yilmaz und Emil steigen in einen Bus des Roten Kreuzes. Emil winkt.", {"c": "obj", "o": "tank", "pct": 0.22, "val": "8 L", "h": "s", "n": 1}],
 ["Achtundvierzig Stunden. Seit Stunde vierzehn sieben Liter Benzin verbraucht, statt über dreißig. Drei Menschen in einem Auto statt zwei in zwei kalten. Und ein Ausflug, der fast mein letzter gewesen wäre.", {"c": "lousa", "it": ["7 L statt > 30 L", "3 Menschen ≈ 300 W", "1 Ausflug zu viel"], "q": [0.05, 0.4, 0.75], "mex": 1, "h": "s"}],
 ["Was ich gelernt habe, passt in drei Sätze.", A(h="s", sn=0.7, li=0.6, mo=1)],
 ["Erstens: Heize in Intervallen. Zweitens: Halte den Auspuff frei. Drittens: Bleib im Auto, auch wenn dein Kopf etwas anderes sagt.", {"c": "lista", "tt": "IM SCHNEE-STAU", "it": ["+Intervalle: 10 Min/h", "+Auspuff frei", "+Im Auto bleiben"], "q": [0.05, 0.35, 0.65], "h": "s"}],
 ["Und im Winter fahre ich nie mehr mit halbem Tank los. Eine Decke, Wasser und etwas zu essen liegen jetzt immer im Kofferraum.", {"c": "lista", "tt": "IM KOFFERRAUM", "it": ["+Voller Tank", "+Decke + Mütze", "+Wasser + Essen"], "q": [0.05, 0.35, 0.65], "h": "s"}],
 ["Wenn du sehen willst, welche Krise Ben als Nächstes durchrechnet, abonnier den Kanal.", {"c": "fim", "tt": "48 STUNDEN", "sem": 1}],
 ["Ich starte den Motor. Und diesmal lasse ich ihn laufen.", A(h="s", sn=0.4, li=0.8, mo=1)],
])

FATOS = [
 "Februar 2021: Auf der A2 bei Bielefeld steckten Autofahrer bis zu 16 Stunden im Schnee-Stau, auf der A4 in Osthessen bis zu 15 Stunden (dpa via wetter.at, Berliner Kurier).",
 "Leerlaufverbrauch: Benziner ca. 0,8 bis 0,9 L/h, Diesel ca. 0,5 bis 0,7 L/h (ADAC-Experte in Auto Bild); allgemein 0,5 bis 1 L/h (ADAC).",
 "ADAC-Rat für den Winter-Stau: Tank voll, Decken, warme Getränke, Radio hören, Fahrzeug nicht verlassen (t-online / ADAC).",
 "Ist der Auspuff zugeschneit, können Abgase in den Innenraum gelangen; Lebensgefahr durch Kohlenmonoxid.",
 "Schmelzwärme von Eis: ca. 334 kJ pro Kilogramm; Wasser von 0 auf 37 °C erwärmen: ca. 155 kJ pro Kilogramm.",
 "Windchill nach der Formel des kanadischen Wetterdienstes: −12 °C bei 30 km/h fühlen sich an wie ca. −22 °C.",
 "Unterkühlung beginnt unter 35 Grad Körpertemperatur (MSD Manual).",
 "In echten Schnee-Staus verteilten Feuerwehr, DRK und THW Heißgetränke an die Wartenden (hessenschau, Volksstimme).",
 "48 Stunden sind ein durchgerechnetes Szenario, kein echter Fall.",
]
FONTES = ["dpa / wetter.at: Schneechaos, Autofahrer steckten 16 Stunden im Stau (09.02.2021)", "Berliner Kurier: A4 Osthessen, 15 Stunden", "ADAC: Sprit sparen (Leerlaufverbrauch)", "Auto Bild: E-Autos und Kälte, Leerlaufverbrauch Verbrenner (ADAC-Experte)", "t-online: Stau im Schneechaos, ADAC-Tipps", "MSD Manual: Unterkühlung", "Environment and Climate Change Canada: Wind Chill Index", "hessenschau: Hunderte stecken über Nacht im Stau auf A5 fest"]
EP = {"n": 8, "id": "bunker008-eingeschneit", "pasta": "v08", "placa": "STUNDE",
      "titulos": ["Eingeschneit: 48 Stunden im Auto auf der Autobahn", "Schnee-Stau: Wie lange bleibt ein Auto warm?", "48 Stunden im Auto: Mein Fehler in Stunde 30"],
      "hospedeiro": "KrisenKarlo Minus 100 Grad: 100 Stunden (90 mil) · POVY Extremkälte -55 °C: 72 Stunden im Nachtzug (3,2 mil/dia)",
      "gancho_desc": "Eingeschneit auf der Autobahn, minus 12 Grad, halber Tank. Ben rechnet Stunde für Stunde: Wie lange bleibt ein Auto warm? Warum man keinen Schnee essen sollte. Und warum der gefährlichste Moment der ist, in dem man aussteigt.",
      "coment": "Wärst du in Stunde 30 auch losgelaufen?",
      "tags": "eingeschneit, Schnee Stau, Autobahn Schnee, im Auto übernachten, Winter Auto, Auspuff Schnee, Kohlenmonoxid Auto, Unterkühlung, 48 Stunden, Überleben, Survival Animation, Ben überlebt, Krisenvorsorge, Winter Notfall",
      "fatos": FATOS, "fontes": FONTES, "blocos": B}
json.dump(EP, open("/home/claude/ben/eps/ep08.json", "w"), ensure_ascii=False, indent=1)
pal = sum(len(f[0].split()) for b in B for f in b["falas"])
print("falas", sum(len(b["falas"]) for b in B), "palavras", pal, "≈ min", round(pal / 2.82 / 60, 1))
