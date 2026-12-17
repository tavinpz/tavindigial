# Ben überlebt · ep13 "Was, wenn es 1 Jahr lang nicht aufhört zu schneien?" (20/12/2026)
# Espinha: a régua da neve (metros) sobe; casa vira caverna; a virada é que o pior vem quando PARA de nevar (degelo).
# Contas: 20 cm/dia de neve fresca a 100 kg/m³ = 20 kg/m² por dia. 5 dias = 100 kg/m². 365 dias = 7.300 kg/m² = 7,3 m de água;
# compactada (~450 kg/m³) ≈ 16 m. Comida: 4 pessoas x 2.000 kcal x 365 = 2,92 mi kcal ≈ 830 kg de arroz (3.500 kcal/kg).
# CO2 ~500 L/pessoa/dia; casa 250 m³, 4 pessoas = 0,8 %/dia se fechada. Vento só na superfície; sob a neve ~0 °C.
from base import Ep
e = Ep(13, "v13", placa="TAG"); b = e.bloco
S = lambda h, **k: {"c": "schnitt", "hoch": h, **k}

b("gancho", "Es hört nicht auf", [
 ["Es schneit. Seit elf Monaten. Und über meinem Dach liegen jetzt acht Meter Schnee.", S(15, schacht=1, d=334, dorf=1)],
 ["Ich sitze in meinem Wohnzimmer. Das Fenster ist schwarz. Und über mir knackt der Balken, der das alles trägt.", {"c": "duo", "amb": "wohn:zu", "h": "m", "n": 1, "kalt": 1, "sfx": [[178, 0.7, -5], [3179, 0.85, -7]]}],
 ["Was passiert, wenn ein Schneesturm ein ganzes Jahr lang nicht aufhört? Jeden Tag nur zwanzig Zentimeter. Das klingt fast gemütlich.", {"c": "sky", "ceu": "schnee", "sv": 1.8}],
 ["Ich rechne es dir Tag für Tag vor. Mit echten Zahlen. Und ich sage dir gleich: Das Gefährlichste ist nicht der Schnee.", {"c": "ben", "h": "m", "n": 1}],
 ["Das Gefährlichste ist der Tag, an dem er aufhört.", S(16, schacht=1)],
], tenso=1)

b("tag1", "Tag 1: Alle freuen sich", [
 ["Tag eins. Der erste Schnee. Tom aus dem Nachbarhaus baut einen Schneemann. Er ist acht und hat heute keine Schule.", {"c": "duo", "amb": "strasse:schnee", "kalt": 1, "mk": 1, "wer": [["junge", 1200, "s", 0.8]], "h": "s", "d": 1}],
 ["Tag drei. Sechzig Zentimeter. Der Schneemann ist weg. Er ist nicht geschmolzen. Er ist zugeschneit.", S(0.5, d=3)],
 ["So etwas hat es wirklich gegeben. Zum Jahreswechsel neunzehnhundertachtundsiebzig begrub ein Schneesturm den Norden Deutschlands. Tagelang. Dörfer waren nur noch mit Panzern und Hubschraubern zu erreichen.", {"c": "sky", "ceu": "schnee", "sv": 2.4, "t": "1978", "tc": "y", "sfx": [[1177, 0.6, -14, 6]]}],
 ["Das waren ein paar Tage. Dann kam die Sonne. In meiner Geschichte kommt sie nicht.", {"c": "ben", "h": "p", "amb": "wohn:schnee", "kalt": 0}],
])

b("dach", "Tag 5: Das Dach", [
 ["Tag fünf. Ein Meter Neuschnee. Und nachts höre ich zum ersten Mal dieses Geräusch.", {"c": "duo", "amb": "wohn:schnee", "h": "m", "n": 1, "d": 5, "sfx": [[178, 0.6, -5], [2182, 0.85, -7]]}],
 ["Frischer Schnee ist leicht. Ein Kubikmeter wiegt ungefähr hundert Kilogramm. Aber ein Dach ist groß.", {"c": "lousa", "it": ["1 m³ = 100 kg", "Dach: 120 m²", "= 12 Tonnen"], "q": [0.3, 0.7, 0.95], "mex": 1, "h": "p"}],
 ["Zwölf Tonnen. Das sind acht Autos, die auf meinem Dach parken. Und morgen kommen zweieinhalb Tonnen dazu.", {"c": "obj", "o": "zahl", "val": "12 t", "sub": "AUF MEINEM DACH", "h": "m"}],
 ["Viele Häuser in Deutschland sind für ungefähr siebzig bis hundert Kilogramm pro Quadratmeter gebaut. In den Bergen für viel mehr. Ich wohne nicht in den Bergen.", {"c": "lista", "tt": "WAS HÄLT EIN DACH?", "it": ["Flachland|70–100 kg/m²", "Mein Dach heute|100 kg/m²", "-Morgen|120 kg/m²"], "q": [0.2, 0.75, 0.9], "h": "m"}],
 ["Also muss der Schnee herunter. Ich gehe nicht aufs Dach. Ich schiebe ihn mit einem Brett an einer langen Stange von der Leiter aus herunter. Gesichert mit einem Seil.", {"c": "duo", "amb": "strasse:schnee", "kalt": 1, "h": "p", "a": 1, "g": 0.6}],
 ["Immer auf beiden Seiten gleich viel. Wer nur eine Seite räumt, drückt das Haus schief. So brechen die meisten Dächer.", {"c": "lista", "tt": "DACH RÄUMEN", "it": ["+Vom Rand aus", "+Beide Seiten gleich", "-Allein hochklettern"], "q": [0.02, 0.2, 0.6], "h": "n"}],
 ["Gegen Mittag höre ich einen dumpfen Schlag. Die Lagerhalle vom Baumarkt ist weg. Flachdach. Niemand war drin.", {"c": "sky", "ceu": "schnee", "rauch": 1, "rx": 1200, "sfx": [[1686, 0.25, -6], [1157, 0.3, -14, 4]]}],
], tenso=1)

b("strom", "Tag 7: Die Leitung reißt", [
 ["Tag sieben. Um zehn vor vier am Nachmittag geht das Licht aus. Nasser Schnee klebt an den Stromleitungen, bis sie so dick sind wie mein Arm. Und dann reißen sie.", {"c": "sky", "ceu": "nacht", "aus": 3.2, "sn": 1, "neve": 1, "d": 7, "sfx": [[2600, 0.25, -7]]}],
 ["Normalerweise kommt jetzt ein Reparaturtrupp. Der steht aber selbst im Schnee. Das Licht geht in diesem Jahr nicht mehr an.", {"c": "ben", "h": "p", "amb": "wohn:dunkel", "n": 1}],
 ["Damit fällt auch die Heizung aus. Uns bleibt der alte Holzofen im Wohnzimmer, den ich seit Jahren wegwerfen wollte.", {"c": "obj", "o": "ofen", "h": "s", "n": 1, "claro": 1}],
 ["So ein Ofen braucht für einen Raum ungefähr zehn Kilo Holz am Tag. Für ein Jahr wären das über dreieinhalb Tonnen. Im Schuppen liegt eine.", {"c": "lousa", "it": ["10 kg × 365", "= 3.650 kg", "Da: 1.000 kg"], "q": [0.2, 0.6, 0.85], "mex": 1, "h": "p"}],
 ["Bis dahin denke ich noch: So lange wird es ja nicht dauern.", {"c": "ben", "h": "c", "n": 1}],
])

b("laden", "Tag 9: Der Supermarkt ist leer", [
 ["Tag neun. Einen Meter achtzig sind gefallen. Seit vorgestern kommt kein Lastwagen mehr durch. Und der Supermarkt hat kein Lager. Das Lager ist die Autobahn.", {"c": "bahn", "dia": 1, "quer": 1, "d": 9, "t": "NICHTS GEHT MEHR", "tc": "r"}],
 ["Nach drei Tagen ohne Lieferung sind die Regale leer. Zuerst Brot, dann Nudeln, und dann alles.", {"c": "estoque", "amb": "", "h": "m", "vazias": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]}],
 ["Ich mache die unangenehme Rechnung. Ein Erwachsener braucht ungefähr zweitausend Kilokalorien am Tag. Wir sind vier.", {"c": "ben", "h": "p", "amb": "wohn:schnee", "kalt": 0}],
 ["Denn inzwischen wohnen wir zusammen. Ich, Tom, seine Mutter Aylin, und Frau Behrens, die ihr Dach verloren hat. Ein Haus heizen ist leichter als drei.", {"c": "duo", "wer": [["junge", 860, "p"], ["frau", 1120, "p"], ["oma", 1400, "n"]], "x": 480, "h": "n"}],
 ["Vier Menschen, zweitausend Kalorien, dreihundertfünfundsechzig Tage. Das sind fast drei Millionen. Oder achthundertdreißig Kilo Reis.", {"c": "lousa", "it": ["4 × 2.000 × 365", "= 2,9 Mio. kcal", "≈ 830 kg Reis"], "q": [0.05, 0.6, 0.85], "mex": 1, "h": "m"}],
 ["Wir haben elf.", {"c": "obj", "o": "saco", "st": "REIS", "h": "m", "t": "11 KILO", "tc": "r"}],
 ["Aber drei Kilometer weiter steht ein Getreidesilo. Und das gehört einem Bauern, der gerade kein Futter mehr zu seinen Kühen bekommt.", {"c": "ben", "h": "c", "a": 0.9}],
])

b("tausch", "Tag 12: Das Geschäft", [
 ["Tag zwölf. Wir gehen mit Schneeschuhen, gebaut aus Gartenstühlen. Drei Kilometer. Fünf Stunden.", {"c": "duo", "amb": "strasse:schnee", "kalt": 1, "mk": 1, "lauf2": 1, "wer": [["frau", 1150, "p"]], "h": "p", "d": 12, "sfx": [[539, 0.02, -12, 8]]}],
 ["Wer im Tiefschnee einsinkt, verbrennt bis zum Dreifachen an Energie. Mit einer großen Fläche unter den Füßen trägt der Schnee mich fast.", {"c": "lista", "tt": "IM TIEFSCHNEE", "it": ["-Stiefel|sinken ein", "+Schneeschuh|trägt"], "q": [0.1, 0.6], "h": "n"}],
 ["Der Bauer heißt Jonas. Vierzig Kühe, achtzig Tonnen Getreide, und ein Stalldach, das er allein nicht mehr freibekommt.", {"c": "duo", "mk": 1, "wer": [["arbeiter", 1180, "p", 0.5, 1]], "h": "n"}],
 ["Wir schließen einen Vertrag, per Handschlag. Wir schaufeln sein Dach. Er gibt uns Weizen und Milch. Solange es schneit.", {"c": "duo", "mk": 1, "wer": [["arbeiter", 1000, "s", 0.6]], "h": "s", "a": 0.6}],
 ["Solange es schneit. Wir lachen beide. Wir denken, das sind noch zwei Wochen.", {"c": "duo", "mk": 1, "wer": [["arbeiter", 1000, "s"]], "h": "s"}],
])

b("wasser", "Tag 20: Verdursten im Schnee", [
 ["Tag zwanzig. Die Wasserleitung ist eingefroren. Und wir stehen vor dem größten Witz dieses Winters. Um uns herum liegen Millionen Liter Wasser. Und wir haben Durst.", {"c": "agua", "amb": "wohn:schnee", "h": "c", "d": 20}],
 ["Um einen Liter Schnee zu schmelzen, braucht man fast so viel Energie, wie um einen Liter Wasser von null auf achtzig Grad zu erhitzen. Nur damit er flüssig wird.", {"c": "obj", "o": "eimer", "amb": "strasse:schnee", "kalt": 1, "h": "p"}],
 ["Wir brauchen acht Liter am Tag, nur zum Trinken. Also steht ab jetzt immer ein Topf Schnee auf dem Ofen. Der Ofen brennt sowieso.", {"c": "obj", "o": "ofen", "amb": "wohn:schnee", "kalt": 0, "topf": 1, "h": "s"}],
 ["Den Schnee holen wir von oben, nie von unten, nie grau, nie gelb. Und er kocht einmal richtig auf, bevor jemand trinkt.", {"c": "lista", "tt": "SCHNEE TRINKEN", "it": ["+Frisch, von oben", "+Abkochen", "-Grau oder gelb"], "q": [0.05, 0.7, 0.35], "h": "n"}],
 ["Frau Behrens gibt in jeden Topf eine winzige Prise Salz. Schneewasser schmeckt nach nichts, sagt sie. Und wer nichts schmeckt, trinkt zu wenig.", {"c": "duo", "wer": [["oma", 1180, "s", 0.6, 1]], "h": "s"}],
])

b("tunnel", "Tag 40: Unter der Oberfläche", [
 ["Tag vierzig. Die Haustür geht nicht mehr auf. Der Schnee hat sich gesetzt, aber er steht jetzt drei Meter hoch. Wir steigen oben aus dem Schlafzimmerfenster.", S(3.2, d=40)],
 ["Und da oben ist es die Hölle. Minus zwanzig Grad, und der Wind schneidet im Gesicht.", {"c": "weiss", "h": "m", "kalt": 2, "t": "−20 °C", "tc": "b"}],
 ["Dann stecke ich ein Thermometer einen Meter tief in den Schnee. Und ich glaube der Zahl nicht. Minus drei.", {"c": "obj", "o": "thermo", "amb": "strasse:weit", "val": "−3 °C", "pct": 0.3, "sobe": 1, "h": "s"}],
 ["Schnee besteht zum größten Teil aus Luft. Er dämmt wie eine dicke Daunenjacke. Das, was uns gerade begräbt, hält uns auch warm.", {"c": "obj", "o": "schicht", "nn": 4, "mat": "SCHNEE = LUFT", "h": "s"}],
 ["Deshalb graben wir. Keine Wege, sondern Tunnel. Vom Haus zum Holzschuppen. Vom Schuppen zu Jonas' Feldweg. Aylin ist Bauingenieurin. Sie zeichnet, ich schaufle.", {"c": "duo", "amb": "tunnel", "kalt": 1, "mk": 1, "wer": [["frau", 1180, "s", 0.8]], "h": "s", "a": 0.5}],
 ["Regel eins: Die Decke muss rund sein, nie flach. Regel zwei: Nie allein. Regel drei: Eine Schnur bis nach draußen, damit man dich findet.", {"c": "lista", "tt": "TUNNELREGELN", "it": ["+Runde Decke", "+Nie allein", "+Schnur nach draußen"], "q": [0.05, 0.45, 0.65], "h": "n"}],
])

b("luft", "Tag 71: Die Kerze geht aus", [
 ["Tag einundsiebzig. Beim Abendessen wird die Kerze klein. Dann geht sie aus. Es gibt keinen Wind.", {"c": "escuro", "amb": "wohn:zu", "kalt": 1, "h": "m", "d": 71}],
 ["Aylin gähnt. Tom hat Kopfschmerzen. Frau Behrens ist im Sitzen eingeschlafen. Und ich brauche viel zu lange, um zu verstehen, warum.", {"c": "duo", "wer": [["frau", 880, "p"], ["junge", 1130, "p"], ["oma", 1380, "n"]], "x": 480, "h": "p", "m": 1, "n": 1}],
 ["Das Haus ist dicht. Fast fünf Meter Schnee auf jeder Seite. Wir atmen seit Tagen dieselbe Luft.", S(4.7)],
 ["Ein Mensch atmet am Tag ungefähr fünfhundert Liter Kohlendioxid aus. Vier Menschen: zweitausend Liter. Jeden Tag.", {"c": "lousa", "it": ["500 L × 4", "= 2.000 L CO₂", "pro Tag"], "q": [0.1, 0.6, 0.85], "mex": 1, "h": "p"}],
 ["In unserem Haus steigt der Wert damit um fast ein Prozent am Tag. Ab zwei, drei Prozent bekommt man Kopfschmerzen. Bei sieben bis zehn wird man bewusstlos.", {"c": "lista", "tt": "CO₂ IN DER LUFT", "it": ["2–3 %|Kopfschmerz", "5 %|Atemnot", "-7–10 %|bewusstlos"], "q": [0.35, 0.55, 0.75], "h": "m"}],
 ["Dachluke auf. Ich stoße das längste Regenrohr, das wir haben, nach oben in den Schnee. Noch eins dran. Und noch eins.", {"c": "duo", "amb": "wohn:zu", "h": "m", "a": 1, "g": 0.9, "n": 1, "sfx": [[2182, 0.3, -10], [2182, 0.6, -10], [2182, 0.85, -9]]}],
 ["Dann fällt ein kleiner grauer Lichtpunkt auf den Teppich. Und mit ihm kommt Luft, so kalt, dass sie wehtut. Es ist die beste Luft meines Lebens.", S(4.7, schacht=1)],
 ["Seitdem brennt immer eine Kerze. Nicht wegen des Lichts. Wird die Flamme klein, stimmt etwas mit dem Rohr nicht. Und zwei Rohre sind besser als eins.", {"c": "ben", "h": "s", "n": 1}],
], tenso=1)

b("holz", "Tag 92: Wir verbrennen das Haus", [
 ["Tag zweiundneunzig. Der Schuppen ist leer. Eine Tonne Holz, in achtzig Tagen. Genau wie gerechnet. Ich habe nur gehofft, dass ich mich verrechnet habe.", {"c": "ben", "h": "p", "amb": "wohn:zu", "kalt": 1, "n": 1, "d": 92}],
 ["Aber etwas hat sich verändert. Unter sechs Metern Schnee fällt die Temperatur im Haus kaum noch unter null. Auch wenn oben minus zwanzig Grad sind.", S(6, schacht=1, tunnel=1)],
 ["Wir brauchen den Ofen nur noch zum Kochen und zum Schmelzen. Statt zehn Kilo reichen drei.", {"c": "obj", "o": "ofen", "topf": 1, "h": "s"}],
 ["Drei Kilo am Tag. Das ist an einem Tag ein Stuhl. Am nächsten eine Schublade. Dann das Regal, das ich mit meinem Vater gebaut habe.", {"c": "lista", "tt": "HEIZEN MIT MÖBELN", "it": ["Stuhl|1 Tag", "Schublade|1 Tag", "Regal|5 Tage"], "q": [0.25, 0.4, 0.6], "h": "p"}],
 ["Lackiertes Holz lassen wir liegen. Der Rauch davon ist giftig, und unser Rohr nach oben ist das Einzige, was uns atmen lässt.", {"c": "ben", "h": "m", "a": 0.6}],
 ["Aylin verbrennt ihr Diplom. Nicht weil wir das Papier brauchen. Sie sagt, jetzt weiß sie wenigstens, wofür es gut war.", {"c": "duo", "wer": [["frau", 1180, "s", 0.4, 1]], "h": "s", "n": 1}],
])

b("zahn", "Tag 110: Das Zahnfleisch", [
 ["Tag hundertzehn. Wir essen Weizenbrei, Milch, Weizenbrei. Wir sind satt. Und trotzdem stimmt etwas nicht.", {"c": "obj", "o": "prato", "h": "c", "amb": "wohn:zu", "d": 110}],
 ["Tom zeigt mir seine Zahnbürste. Sie ist rot. Seine Knie tun weh. Und ein Kratzer von vor drei Wochen ist immer noch offen.", {"c": "duo", "wer": [["junge", 1180, "p", 0.5]], "h": "m"}],
 ["Das ist Skorbut. Die Krankheit der Seefahrer. Nach ein bis drei Monaten ohne Vitamin C fängt der Körper an, sich aufzulösen.", {"c": "lista", "tt": "SKORBUT", "it": ["-Zahnfleisch blutet", "-Müde, Gelenke", "-Wunden bleiben offen"], "q": [0.3, 0.6, 0.8], "h": "m"}],
 ["Man kann also verhungern, obwohl der Bauch voll ist.", {"c": "ben", "h": "p"}],
 ["Die Lösung liegt seit Monaten im Sack neben uns. Frau Behrens legt eine Handvoll Weizen auf ein nasses Tuch und wartet.", {"c": "duo", "wer": [["oma", 1180, "s", 0.7]], "h": "c"}],
 ["Nach vier Tagen ist das Tuch grün. Wenn Körner keimen, bilden sie Vitamin C. Aus totem Getreide wird frisches Gemüse. Ohne Sonne, ohne Erde.", {"c": "obj", "o": "keime", "h": "s", "t": "VITAMIN C", "tc": "g"}],
 ["Dazu Sauerkraut aus Jonas' Keller. Nach zwei Wochen ist Toms Zahnbürste wieder weiß. Er findet Sprossen widerlich. Er isst sie trotzdem.", {"c": "duo", "wer": [["junge", 1180, "c", 0.2], ["frau", 1450, "s"]], "h": "s"}],
])

b("hilfe", "Tag 130: Der geheime Reis", [
 ["Tag hundertdreißig. Das Kurbelradio meldet, dass der Staat seine geheimen Lager öffnet. Und ja, die gibt es wirklich.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "c", "amb": "wohn:zu", "d": 130}],
 ["Deutschland lagert an rund hundertfünfzig Orten Weizen, Roggen, Hafer, Reis, Linsen und Kondensmilch. Die Adressen sind geheim.", {"c": "lista", "tt": "STAATLICHE RESERVE", "it": ["+Weizen, Roggen", "+Reis, Linsen", "+Kondensmilch", "-Adresse: geheim"], "q": [0.25, 0.45, 0.65, 0.85], "h": "n"}],
 ["Das Problem ist nicht das Essen. Das Problem sind die letzten fünf Kilometer. Ein Lastwagen kommt nicht durch. Ein Hubschrauber trägt ein paar Tonnen, aber nur bei gutem Wetter. Und gutes Wetter gibt es nicht.", {"c": "sky", "ceu": "schnee", "sv": 2.2, "sfx": [[1177, 0.5, -16, 6]]}],
 ["Einmal hören wir ihn. Ganz leise, irgendwo über uns. Tom rennt zum Rohr und schreit hinein. Das Geräusch wird kleiner. Dann ist es weg.", {"c": "duo", "wer": [["junge", 1180, "m", 1, 1]], "h": "p", "n": 1}],
 ["An diesem Abend male ich unser Haus mit Ruß auf ein Bettlaken. Ganz groß. Falls er wiederkommt.", {"c": "ben", "h": "p", "n": 1, "a": 0.5}],
])

b("einsturz", "Tag 150: Elf Minuten", [
 ["Tag hundertfünfzig. Ich bin im Tunnel zum Schuppen. Hinter mir macht es ein weiches Geräusch. Wie eine Decke, die vom Bett rutscht. Dann ist es dunkel.", {"c": "duo", "amb": "tunnel", "kalt": 1, "h": "m", "ol": -0.8, "d": 150, "n": 1, "sfx": [[1278, 0.55, -5], [2653, 0.6, -8]]}],
 ["Die Decke war an einer Stelle flach geworden. Regel eins. Ich habe sie selbst aufgeschrieben.", {"c": "escuro", "h": "m", "n": 2}],
 ["Lawinenretter kennen die Zahlen. In den ersten zehn Minuten überleben ungefähr neun von zehn Verschütteten. Danach stürzt die Kurve ab, weil die Luft ausgeht.", {"c": "lista", "tt": "VERSCHÜTTET", "it": ["10 Minuten|9 von 10", "-30 Minuten|3 von 10"], "q": [0.3, 0.75], "h": "m"}],
 ["Ich halte beide Hände vors Gesicht und mache mir eine kleine Höhle zum Atmen. Ich schreie nicht. Schreien kostet Luft, und Schnee schluckt jeden Ton.", {"c": "ben", "h": "m", "n": 2, "m": 1}],
 ["Aber um meinen Bauch ist eine Schnur. Und am anderen Ende der Schnur sitzt Tom und merkt, dass sie sich nicht mehr bewegt.", {"c": "duo", "amb": "wohn:zu", "ohne": 1, "wer": [["junge", 760, "m", 0.8], ["frau", 1180, "m", 0.6]]}],
 ["Elf Minuten. Dann ist da eine Hand. Sie ist klein, und sie trägt einen Handschuh mit einem Bären darauf.", {"c": "duo", "amb": "tunnel", "wer": [["junge", 1100, "p", 0.9], ["frau", 1400, "p", 0.5]], "h": "s"}],
], tenso=1)

b("laerm", "Tag 165: Das Haus redet", [
 ["Tag hundertfünfundsechzig. Nachts ächzt das Haus. Und man lernt, die Geräusche zu unterscheiden.", {"c": "escuro", "h": "p", "n": 2, "d": 165}],
 ["Ein kurzes Knacken ist normal. Das ist Holz, das sich bewegt. Schlimm ist ein langes, tiefes Stöhnen, das nicht aufhört.", {"c": "lista", "tt": "DAS HAUS REDET", "it": ["+Kurzes Knacken", "-Langes Stöhnen", "-Tür klemmt plötzlich"], "q": [0.1, 0.6, 0.9], "h": "p"}],
 ["Und das beste Warnzeichen macht gar kein Geräusch. Es sind die Türen. Wenn eine Tür, die gestern noch ging, heute klemmt, drückt das Dach schon auf den Rahmen.", {"c": "ben", "h": "m", "a": 0.8}],
 ["Seitdem öffnet Tom jeden Morgen einmal alle Türen. Er nennt es die Hausvisite. Er horcht sogar mit einem Glas an der Wand.", {"c": "duo", "wer": [["junge", 1160, "s", 0.9]], "h": "s"}],
 ["An diesem Tag klemmt keine. Wir feiern das mit einem Löffel Honig für jeden. Es ist der vorletzte im ganzen Haus. Tom leckt den Löffel so lange ab, bis er sich darin sehen kann.", {"c": "duo", "wer": [["junge", 1120, "s"], ["frau", 1400, "s"]], "h": "s"}],
])

b("kopf", "Tag 180: Kein Morgen mehr", [
 ["Tag hundertachtzig. Ein halbes Jahr. Acht Meter. Wir haben seit Wochen kein Tageslicht im Haus gesehen.", S(8.2, schacht=1, d=180, tunnel=1)],
 ["Ich wache auf und weiß nicht, ob es Morgen ist oder Mitternacht. Aylin weint beim Abwaschen und kann nicht sagen, warum.", {"c": "duo", "amb": "wohn:zu", "wer": [["frau", 1180, "p"]], "h": "p", "n": 1}],
 ["Ohne Licht verliert die innere Uhr ihren Takt. Der Schlaf zerfällt. Und dann die Stimmung. Das passiert auch Menschen auf Forschungsstationen im Polarwinter.", {"c": "obj", "o": "relogio", "vel": 30, "h": "p"}],
 ["Deshalb gibt es ab jetzt einen Plan. Aufstehen um sieben, auch wenn es sieben Uhr nichts bedeutet. Jeder hat eine Aufgabe, die die anderen brauchen.", {"c": "lista", "tt": "DER TAG", "it": ["7:00|Aufstehen", "10:00|Schaufeln", "12:00|Oben ans Licht", "20:00|Vorlesen"], "q": [0.25, 0.5, 0.65, 0.9], "h": "n"}],
 ["Und jeden Mittag klettern alle die Leiter hoch. Zehn Minuten Tageslicht, auch wenn es nur grau ist. Wolkenlicht ist immer noch viel heller als jede Lampe.", {"c": "duo", "amb": "strasse:weit", "kalt": 2, "mk": 1, "wer": [["frau", 900, "s"], ["junge", 1180, "s"], ["oma", 1440, "s"]], "x": 480, "h": "s"}],
 ["Tom führt das Schneebuch. Jeden Tag eine Zahl. Am Tag zweihundert malt er eine Sonne daneben. Nur so, sagt er.", {"c": "obj", "o": "diario", "amb": "wohn:zu", "kalt": 1, "h": "s", "d": 200}],
])

b("geburt", "Tag 215: Besuch", [
 ["Tag zweihundertfünfzehn. Es klopft. An der Decke.", {"c": "escuro", "h": "m", "amb": "wohn:zu", "d": 215, "sfx": [[197, 0.45, -4], [197, 0.75, -4]]}],
 ["Um uns herum liegen neun Meter Schnee. Da oben kann niemand sein. Aber es klopft noch einmal. Am Rohr.", S(9.3, schacht=1, tunnel=1)],
 ["Ich rufe hoch. Eine Stimme ruft zurück. Es ist Jonas. Er hat unser Rohr im Schneesturm gefunden, weil es dampft.", {"c": "duo", "amb": "strasse:weit", "kalt": 2, "mk": 1, "wer": [["arbeiter", 1180, "m", 0.6, 1]], "h": "s"}],
 ["Sein Melkraum ist eingestürzt. Er hat einen Arm in der Schlinge und seit zwei Tagen mit niemandem gesprochen. Nicht die Kälte hat ihn losgeschickt. Die Stille.", {"c": "duo", "amb": "wohn:zu", "kalt": 1, "wer": [["arbeiter", 1060, "p"], ["oma", 1350, "p"]], "x": 480, "h": "p"}],
 ["Seitdem läuft zwischen den Häusern eine Schnur. Einmal ziehen heißt: Alles gut. Zweimal heißt: Komm. Dreimal heißt: Komm schnell.", {"c": "lista", "tt": "DIE SCHNUR", "it": ["1 ×|Alles gut", "2 ×|Komm", "-3 × Komm schnell!"], "q": [0.35, 0.6, 0.78], "h": "n"}],
 ["Jeden Morgen um acht zieht Tom einmal. Und jeden Morgen wartet er mit angehaltenem Atem, bis die Schnur antwortet.", {"c": "duo", "wer": [["junge", 1180, "p", 0.8]], "h": "p", "n": 1}],
])

b("balken", "Tag 260: Der Balken", [
 ["Tag zweihundertsechzig. Wir räumen das Dach schon lange nicht mehr. Es liegt zu tief. Und wenn ich ehrlich bin, verstehe ich nicht, warum es noch hält.", S(11.8, schacht=1, tunnel=1, d=260)],
 ["Aylin versteht es. Alter Schnee wird fest. Er bildet über dem Haus ein Gewölbe, wie eine Brücke aus Stein. Ein Teil der Last geht links und rechts am Haus vorbei.", {"c": "duo", "amb": "wohn:zu", "wer": [["frau", 1180, "n", 0.9, 1]], "h": "c", "n": 1}],
 ["Ein Teil. Nicht alles. In dieser Nacht reißt der Mittelbalken.", {"c": "escuro", "h": "m", "sfx": [[2945, 0.7, -3], [2182, 0.72, -3], [3141, 0.8, -6]]}],
 ["Er ist nicht gebrochen. Aber er hat einen Riss, in den mein Finger passt. Wir haben vielleicht Stunden.", {"c": "ben", "h": "m", "n": 1, "a": 1}],
 ["Wir sägen den Esstisch auseinander. Die Tischbeine, das Bettgestell, die Tür vom Bad. Jede Stütze kommt auf ein breites Brett, damit sie nicht durch den Boden drückt.", {"c": "duo", "wer": [["frau", 1160, "m", 0.8], ["junge", 1430, "p", 0.4]], "h": "m", "g": 0.8, "n": 1, "sfx": [[2182, 0.2, -9], [2182, 0.5, -9], [3179, 0.75, -10]]}],
 ["Frau Behrens ist dreiundachtzig. Sie hält vier Stunden lang die Taschenlampe. Sie zittert kein einziges Mal.", {"c": "duo", "wer": [["oma", 1180, "n", 0.9]], "h": "p", "n": 1}],
 ["Um fünf Uhr früh stehen neun Stützen im Wohnzimmer. Es sieht aus wie ein Bergwerk. Und es knackt nicht mehr.", {"c": "duo", "amb": "stollen", "wer": [["frau", 1080, "s"], ["junge", 1330, "s"], ["oma", 1580, "s"]], "x": 480, "h": "s"}],
], tenso=1)

b("geld", "Tag 280: Was nichts mehr wert ist", [
 ["Tag zweihundertachtzig. Beim Aufräumen finde ich meinen Geldbeutel. Dreihundert Euro, zwei Karten, ein Gutschein für ein Fitnessstudio.", {"c": "ben", "h": "c", "amb": "stollen", "d": 280}],
 ["Im Tunnel zu Jonas hat sich ein kleiner Markt gebildet. Elf Häuser hängen inzwischen an unserem Netz. Und niemand will Geld.", {"c": "duo", "amb": "tunnel", "kalt": 1, "mk": 1, "menge": 7, "wer": [["nachbar", 1180, "n", 0.5]], "h": "n"}],
 ["Ein Glas Honig kostet zwei Stunden Schaufeln. Eine Packung Antibiotikum kostet alles, was man hat. Und eine Geschichte, die noch keiner kennt, kostet eine Tasse Milch.", {"c": "lista", "tt": "PREISE IM TUNNEL", "it": ["Honig|2 h Schaufeln", "Antibiotikum|alles", "Neue Geschichte|1 Milch"], "q": [0.02, 0.35, 0.65], "h": "s"}],
 ["Frau Behrens ist die reichste Frau im Dorf. Sie kennt sehr viele Geschichten.", {"c": "duo", "mk": 1, "wer": [["oma", 1180, "s", 0.7], ["junge", 1450, "s"]], "h": "s"}],
])

b("frage", "Tag 300: Würdest du gehen?", [
 ["Tag dreihundert. Im Radio heißt es, im Süden schneit es weniger. Sechshundert Kilometer. Manche gehen los.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "p", "amb": "stollen", "d": 300}],
 ["Und jetzt du. Bleibst du im Haus, das knackt, aber warm ist? Oder gehst du?", {"c": "pergunta", "h": "p"}],
 ["Schreib mir: bleiben oder gehen. Und ein Wort, warum.", {"c": "pergunta", "h": "n"}],
 ["Wir bleiben. Nicht weil wir mutig sind. Ein Mensch schafft im tiefen Schnee vielleicht fünf Kilometer am Tag. Sechshundert durch fünf sind hundertzwanzig Tage. So viel Essen kann niemand tragen.", {"c": "lousa", "it": ["600 km : 5 km", "= 120 Tage"], "q": [0.55, 0.7], "mex": 1, "h": "p"}],
])

b("stille", "Tag 365: Es hört auf", [
 ["Tag dreihundertfünfundsechzig. Ich wache auf, weil etwas fehlt. Ich brauche eine Minute, bis ich es merke. Das leise Rieseln im Rohr ist weg.", {"c": "ben", "h": "p", "amb": "stollen", "n": 1, "d": 365}],
 ["Wir klettern nach oben. Und da ist er. Der Himmel. Blau. So blau, dass Tom sich die Hände vor die Augen hält.", {"c": "sky", "ceu": "tag", "weit": 1}],
 ["Sechzehn Meter. Aus dem weißen Boden schaut nur noch die Kirchturmspitze. Alle umarmen sich. Frau Behrens tanzt.", S(16, schacht=1, tunnel=1, sonne=1)],
 ["Aylin tanzt nicht. Sie steht da und rechnet.", {"c": "duo", "amb": "strasse:weit", "kalt": 1, "mk": 1, "wer": [["frau", 1180, "m"]], "h": "c"}],
 ["Zwanzig Kilo Schnee pro Quadratmeter. Jeden Tag. Ein Jahr lang. Das sind siebentausenddreihundert Liter Wasser. Auf jedem einzelnen Quadratmeter.", {"c": "lousa", "it": ["20 kg × 365 Tage", "= 7.300 L pro m²", "= 7 Meter Wasser"], "q": [0.05, 0.5, 0.85], "mex": 1, "h": "m"}],
 ["In Deutschland fallen normalerweise ungefähr achthundert Liter im Jahr. Hier liegen neun Jahre Regen. Als Eis. Und jetzt scheint die Sonne.", {"c": "obj", "o": "zahl", "val": "× 9", "sub": "NEUN JAHRE REGEN", "h": "m"}],
 ["Wir wohnen in einem Tal.", S(15, schacht=1, tunnel=1, sonne=1, wasser=0.15)],
], tenso=1)

b("flut", "Tag 372: Das Wasser", [
 ["Tag dreihundertzweiundsiebzig. In den Tunneln steht es knöchelhoch. Die Wände glänzen. Aus den runden Decken fallen Brocken.", {"c": "duo", "amb": "tunnel:nass", "mk": 1, "wer": [["frau", 1180, "m"]], "h": "m", "d": 372, "sfx": [[3126, 0, -14, 7], [3179, 0.6, -8]]}],
 ["Ein Jahr lang war der Schnee unser Haus. In einer Woche wird er zur Lawine, zum See und zum Fluss. Alles gleichzeitig.", S(12.5, tunnel=1, sonne=1, wasser=0.35)],
 ["Wir nehmen nur mit, was in vier Rucksäcke passt. Sprossen. Wasser. Seil. Das Schneebuch.", {"c": "lista", "tt": "VIER RUCKSÄCKE", "it": ["+Sprossen, Brot", "+Wasser", "+Seil", "+Das Schneebuch"], "q": [0.3, 0.5, 0.65, 0.8], "h": "p"}],
 ["Und wir gehen nachts. Nachts friert die Oberfläche und trägt. Am Tag wird sie weich, und alles rutscht. Bergsteiger machen das genauso.", {"c": "duo", "amb": "strasse:weitnacht", "kalt": 1, "mk": 1, "lauf2": 1, "wer": [["frau", 900, "p"], ["junge", 1150, "p"], ["oma", 1400, "p"]], "x": 480, "h": "p", "sfx": [[539, 0.02, -12, 8]]}],
 ["Nicht ins Tal. Nach oben. Zum Hof von Jonas. Er liegt achtzig Meter höher. Vor einem Jahr war das der Hügel, über den sich jeder Fahrradfahrer geärgert hat.", {"c": "ben", "h": "p", "a": 0.9, "n": 1}],
 ["In der dritten Nacht hören wir es. Kein Knall. Ein tiefes Brummen. Unter uns, im Dunkeln, geht unser Haus weg.", {"c": "sky", "ceu": "nacht", "li": 0, "sn": 1, "rauch": 1, "rx": 300, "sfx": [[1278, 0.35, -5], [1686, 0.6, -7]]}],
], tenso=1)

b("ende", "Was bleibt", [
 ["Tag vierhundert. Auf Jonas' Wiese schaut ein Streifen Gras heraus. Vierzig Kühe stehen davor und wissen nicht, was das ist.", {"c": "duo", "amb": "strasse:tag", "kalt": 0, "wer": [["arbeiter", 1060, "s"], ["junge", 1320, "s", 0.9], ["frau", 1560, "s"]], "x": 480, "h": "s", "d": 400}],
 ["Drei Dinge haben uns durch dieses Jahr gebracht. Luft, die wir nicht vergessen haben. Grünes Essen, als wir dachten, satt sein reicht. Und vier Menschen, von denen jeder etwas anderes konnte.", {"c": "lista", "tt": "EIN JAHR SCHNEE", "it": ["+Frische Luft", "+Grünes Essen", "+Vier Menschen"], "q": [0.25, 0.45, 0.75], "h": "s"}],
 ["Im Schneebuch steht auf der letzten Seite keine Zahl mehr. Nur die Sonne. Tom hat sie diesmal nicht nur so gemalt.", {"c": "obj", "o": "diario", "h": "s"}],
 ["Ein ganzes Jahr ist viel. Wenn du wissen willst, was schon achtundvierzig Stunden im eingeschneiten Auto mit dir machen: Das Video ist hier. Abonnier den Kanal, dann überstehen wir den nächsten Winter zusammen.", {"c": "fim", "tt": "16 METER SCHNEE", "sem": 1, "amb": "strasse:weit"}],
])

for x in e.B:
    for f in x["falas"]:
        f[1].pop("dorf", None)
e.fim(titulo="Was, wenn es 1 Jahr lang nicht aufhört zu schneien?", dorf=1, mus_calma=[139, 184, 588], mus_tensa=[612, 565])
