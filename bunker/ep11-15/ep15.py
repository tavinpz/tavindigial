# Ben überlebt · ep15 "Hochwasser: 7 Minuten bis das Wasser im Haus ist" (22/12/2026)
# Espinha: a vizinha Frau Köhler desce ao porão atrás do álbum de fotos (porta não abre mais com 1 m de água fora)
# Virada: hora 9, o tanque de óleo flutua e o óleo estraga a casa inteira. Fatos checados:
# BBK/LfU/ZDF: nunca entrar em porão alagado, porta não abre pela pressão; desligar a luz ANTES; 30 cm de água levanta o carro;
# BBK: prender o tanque de óleo contra o empuxo; nunca andar com Wathose; água de enchente leva esgoto; R+V: óleo + estuque = reforma total.
from base import Ep
e = Ep(15, "v15", placa="STUNDE"); b = e.bloco

b("gancho", "23:51 Uhr", [
 ["Es regnet seit zwei Tagen. Und um dreiundzwanzig Uhr einundfünfzig steht das Wasser vor meiner Haustür.", {"c": "sky", "ceu": "dunkel", "regen": 1, "d": 0, "amb": "wohn:nacht", "sfx": [[2719, 0.3, -14, 6]]}],
 ["Der Bach hinter dem Garten ist sonst zwei Schritte breit. Jetzt ist er die Straße.", {"c": "obj", "o": "flut", "h": "m", "stand": 0.25}],
 ["Von jetzt an habe ich ungefähr sieben Minuten, bis es durch die Kellerfenster kommt.", {"c": "ben", "h": "m", "n": 1, "a": 0.7}],
 ["Ich zeige dir die vierundzwanzig Stunden danach. Was man in den ersten Minuten macht. Was man auf keinen Fall macht. Und warum die Feuerwehr in Stunde zwei nicht kommt.", {"c": "ben", "h": "m", "n": 1}],
 ["Das Gefährlichste an dieser Nacht ist keine Welle. Es ist eine Kellertür.", {"c": "escuro", "h": "m", "k": 1}],
], tenso=1)

b("minute", "Minute 1: Die Reihenfolge", [
 ["Minute eins. Fast alle machen jetzt dasselbe. Sie laufen in den Keller und tragen Kisten hoch.", {"c": "ben", "h": "p", "amb": "flur", "rot": "MINUTE", "d": 1}],
 ["Ich mache zuerst etwas anderes. Ich gehe an den Sicherungskasten und schalte den Strom für Keller und Erdgeschoss ab.", {"c": "obj", "o": "sicherung", "h": "p"}],
 ["Denn Wasser und Strom zusammen heißen: Der Keller ist tabu. Auch mit Gummistiefeln. Auch für zehn Sekunden.", {"c": "lista", "tt": "ZUERST", "it": ["1. Strom aus", "2. Papiere hoch", "-Kisten retten"], "q": [0.3, 0.55, 0.8], "h": "m"}],
 ["Danach die Papiere, das Notgepäck und das Handy mit Ladekabel. Alles nach oben. Ich habe vier Minuten gebraucht.", {"c": "obj", "o": "mappe", "h": "p"}],
 ["Was im Keller steht, ist schon verloren. Wer das zehn Minuten früher akzeptiert, hat zehn Minuten mehr für sich selbst.", {"c": "ben", "h": "n", "a": 0.6}],
])

b("warnung", "Minute 5: Die Warnung, die zu spät kommt", [
 ["Minute fünf. Auf meinem Handy liegt seit halb zehn eine Warnung. Ich habe sie weggewischt, weil ich dachte: Es regnet halt.", {"c": "obj", "o": "warn", "w1": "UNWETTERWARNUNG", "w2": "Starkregen, Stufe 3", "h": "p"}],
 ["Bei einem großen Fluss hat man oft Stunden. Der steigt langsam und wird gemessen. Bei einem kleinen Bach nach Starkregen hat man Minuten.", {"c": "lista", "tt": "WIE VIEL ZEIT?", "it": ["Großer Fluss|Stunden", "-Bach, Starkregen|Minuten"], "q": [0.25, 0.6], "h": "p"}],
 ["Für die kleinen Bäche gibt es keinen Pegel vor der Haustür. Da zählt nur, wie viel Regen oben im Hügelland runterkommt. Und das sieht man nicht aus dem Fenster.", {"c": "ben", "h": "p"}],
 ["Zweitausendeinundzwanzig im Ahrtal kam das Wasser nachts. Viele haben die Warnung gesehen und nicht geglaubt, dass es sie selbst trifft. Das ist kein Vorwurf. Das ist Gewohnheit.", {"c": "sky", "ceu": "dunkel", "regen": 1, "t": "2021", "tc": "y"}],
 ["Seitdem habe ich in der Warn-App nicht nur meine Stadt, sondern auch den Landkreis flussaufwärts an. Das ist eine Minute Arbeit, einmal im Leben.", {"c": "obj", "o": "handy", "val": "2 ORTE", "h": "n"}],
])

b("tuer", "Minute 9: Frau Köhler", [
 ["Minute neun. Das Wasser steht in der Straße kniehoch, und bei uns im Haus höre ich eine Tür.", {"c": "obj", "o": "flut", "stand": 0.45, "h": "m", "d": 9}],
 ["Frau Köhler aus dem Erdgeschoss ist im Keller. Unten liegen die Fotoalben von ihrem Mann.", {"c": "duo", "amb": "flur", "wer": [["oma", 1200, "m", 0.4]], "h": "m", "lauf": 1}],
 ["Ich kriege gerade noch ihren Ärmel zu fassen. Sie ist richtig wütend auf mich. Und dann erkläre ich ihr, warum.", {"c": "duo", "amb": "flur", "wer": [["oma", 1180, "p", 0.9]], "h": "m", "g": 0.9}],
 ["Wenn draußen das Wasser einen Meter hoch steht, drückt es gegen die Kellertür mit mehreren hundert Kilogramm. Die Tür geht nach innen auf.", {"c": "lousa", "it": ["1 m Wasser", "auf 1 Tür", "= mehrere 100 kg"], "q": [0.1, 0.35, 0.6], "mex": 1, "h": "m"}],
 ["Gegen so einen Druck kommt kein Mensch an. Man steht in einem Raum, der voll läuft, und die Tür bleibt zu.", {"c": "lista", "tt": "DER KELLER", "it": ["-Tür geht nicht auf", "-Strom im Wasser", "-Keine Luft mehr"], "q": [0.1, 0.45, 0.7], "h": "m"}],
 ["Bei Hochwasser gilt genau das Gegenteil von allem, was ich dir bei Explosionen erzählt habe. Nicht nach unten. Nach oben.", {"c": "ben", "h": "m", "a": 0.9, "t": "NACH OBEN", "tc": "y"}],
 ["Die Alben holen wir später. Sie waren oben im Regal. Sie sind trocken geblieben.", {"c": "duo", "amb": "flur", "wer": [["oma", 1180, "n", 0.3]], "h": "n"}],
], tenso=1)

b("auto", "Minute 20: Das Auto", [
 ["Minute zwanzig. Vor dem Haus will mein Nachbar sein Auto in Sicherheit bringen. Das Wasser geht ihm bis zur Wade.", {"c": "duo", "amb": "strasse:nacht", "wer": [["mann", 1180, "n", 0.6]], "h": "p", "d": 20}],
 ["Ein Auto schwimmt früher, als man denkt. Bei ungefähr dreißig Zentimetern wird es leicht, und die Strömung schiebt es weg.", {"c": "obj", "o": "zahl", "val": "30 cm", "sub": "UND DAS AUTO SCHWIMMT", "h": "m"}],
 ["Und bei Menschen reicht noch weniger. Fließendes Wasser bis zum Knie bringt einen erwachsenen Mann zu Fall. Man sieht nicht, wo der Gehweg aufhört und der Bach anfängt.", {"c": "ben", "h": "m", "amb": "strasse:nacht"}],
 ["Er kommt zurück, ohne Auto und mit einem nassen Schuh weniger. Das Auto steht zwei Tage später quer im Vorgarten von Nummer vierzehn.", {"c": "duo", "amb": "strasse:nacht", "wer": [["mann", 1180, "p", 0.2]], "h": "c"}],
 ["Und noch etwas, das man aus Filmen falsch lernt: niemals eine Wathose anziehen. Läuft sie voll, zieht sie dich nach unten wie ein Anker.", {"c": "lista", "tt": "DRAUSSEN IM WASSER", "it": ["-Nicht durchlaufen", "-Keine Wathose", "+Was treiben kann, hoch"], "q": [0.35, 0.6, 0.85], "h": "m"}],
])

b("dach", "Minute 35: Der Dachboden", [
 ["Minute fünfunddreißig. Wir tragen hoch, was wir tragen können. Und dabei macht Frau Köhler etwas, das viele machen: Sie will alles auf den Dachboden bringen.", {"c": "duo", "amb": "flur", "wer": [["oma", 1180, "n", 0.6]], "h": "p"}],
 ["Nach oben ist richtig. Aber auf einen Dachboden ohne Fenster gehört kein Mensch. Nur Sachen.", {"c": "lista", "tt": "NACH OBEN", "it": ["+Sachen: Dachboden", "-Menschen: nur mit Ausgang"], "q": [0.25, 0.6], "h": "m"}],
 ["Denn wenn das Wasser höher steigt als gedacht, sitzt man unter einem Dach ohne Tür. Rettungskräfte müssen dann das Dach aufmachen, um an die Leute zu kommen.", {"c": "ben", "h": "m"}],
 ["Wir bleiben im ersten Stock. Da gibt es Fenster zur Straße, ein Dachfenster als zweiten Weg, und man sieht uns von unten.", {"c": "ben", "h": "p", "a": 0.7, "amb": "wohn:nacht"}],
 ["Und ganz oben auf den Stapel kommt nicht der Fernseher. Es kommen die Papiere, die Medikamente und ein Satz trockene Kleidung pro Person.", {"c": "obj", "o": "mappe", "h": "p"}],
])

b("pegel", "Minute 50: Wie hoch kommt es?", [
 ["Minute fünfzig. Die Frage, die alle stellen: Kommt es bis zu mir? Und darauf gibt es eine erstaunlich gute Antwort, und zwar umsonst.", {"c": "ben", "h": "p", "a": 0.6}],
 ["Jedes Bundesland hat Hochwasserkarten im Internet. Da sieht man Straße für Straße, wie weit das Wasser bei einem großen Hochwasser steht.", {"c": "obj", "o": "navi", "h": "p"}],
 ["Mein Haus liegt am Rand davon. Nummer vierzehn, gegenüber, liegt achtzig Zentimeter tiefer und mittendrin.", {"c": "lousa", "it": ["Ich: Rand", "Nr. 14: −80 cm", "= eine Etage"], "q": [0.15, 0.4, 0.7], "mex": 1, "h": "p"}],
 ["Achtzig Zentimeter klingen nach nichts. In einer Nacht wie dieser sind achtzig Zentimeter der Unterschied zwischen nassem Keller und nassem Wohnzimmer.", {"c": "obj", "o": "flut", "stand": 0.55, "h": "m"}],
 ["Schau dir die Karte für deine Adresse an, wenn gerade nichts ist. Danach weißt du, ob du in so einer Nacht Sandsäcke brauchst oder einen Platz für die Nachbarn.", {"c": "ben", "h": "n", "a": 0.8}],
])

b("notruf", "Stunde 2: Warum keiner kommt", [
 ["Stunde zwei. Frau Köhler ruft die Hundertzwölf. Sie kommt durch. Und die Antwort ist trotzdem: Wir können gerade nicht.", {"c": "obj", "o": "handy", "val": "112", "h": "p", "rot": "STUNDE", "d": 2}],
 ["Im Ort sind in zwanzig Minuten über zweihundert Notrufe eingegangen. Die Feuerwehr hat vier Fahrzeuge.", {"c": "lousa", "it": ["200 Anrufe", "4 Fahrzeuge", "= 50 pro Wagen"], "q": [0.15, 0.4, 0.65], "mex": 1, "h": "p"}],
 ["Die fahren nicht zu dem, der zuerst angerufen hat. Die fahren zu dem, bei dem jemand ertrinken könnte. Ein vollgelaufener Keller steht ganz hinten.", {"c": "lista", "tt": "WER ZUERST?", "it": ["1. Menschen in Gefahr", "2. Menschen eingeschlossen", "3. Keller"], "q": [0.25, 0.5, 0.75], "h": "p"}],
 ["Das klingt hart, und es ist richtig so. Aber es heißt auch: In der ersten Nacht ist jeder sein eigener Katastrophenschutz.", {"c": "ben", "h": "m"}],
 ["Also schreiben wir an die Haustür mit Kreide, wer im Haus ist und in welchem Stock. Vier Namen. Zwei Stockwerke. Keiner im Keller.", {"c": "obj", "o": "zettel", "voll": 6, "h": "p", "amb": "flur"}],
])

b("kinder", "Stunde 2: Oben wird es laut", [
 ["Im zweiten Stock wohnt eine Familie mit zwei kleinen Kindern. Die sind jetzt wach und wollen am Fenster stehen und zuschauen.", {"c": "duo", "amb": "wohn:nacht", "wer": [["frau", 1120, "p"], ["kind", 1420, "p"]], "h": "p"}],
 ["Ich kenne das Gefühl. Zuschauen beruhigt. Nur ist da unten keine Show, sondern eine Strömung, die Autos mitnimmt.", {"c": "obj", "o": "flut", "stand": 0.5, "h": "p"}],
 ["Also bekommen die beiden eine Aufgabe. Sie schreiben mit Kreide an die Wand, wie hoch das Wasser alle dreißig Minuten steht. Mit Uhrzeit.", {"c": "lousa", "it": ["0:30 — Knie", "1:00 — Hüfte", "1:30 — Hüfte"], "q": [0.25, 0.5, 0.75], "mex": 1, "h": "p"}],
 ["Das ist kein Spiel, um sie zu beschäftigen. Nach drei Messungen weiß man, ob es noch steigt oder ob es schon steht. Und das entscheidet alles Weitere.", {"c": "ben", "h": "p", "a": 0.8}],
 ["Um ein Uhr dreißig ist der Strich zum ersten Mal gleich geblieben. Der Vater sagt kein Wort. Er legt nur kurz die Hand auf die Wand.", {"c": "duo", "amb": "wohn:nacht", "wer": [["mann", 1180, "p", 0.3]], "h": "n"}],
])

b("sand", "Stunde 3: Sandsäcke, richtig gelegt", [
 ["Stunde drei. Die Feuerwehr hat am Sportplatz Sandsäcke abgeladen. Jeder darf sich holen, was er tragen kann.", {"c": "duo", "amb": "strasse:nacht", "menge": 8, "mh": "n", "wer": [["arbeiter", 1180, "n", 0.5]], "h": "p", "d": 3}],
 ["Ein Sandsack ist nur halb voll. Sonst liegt er wie ein Brett, und zwischen den Säcken bleibt überall Luft.", {"c": "obj", "o": "saco", "st": "HALB", "h": "p"}],
 ["Gelegt wird quer zur Tür, versetzt wie Mauersteine, und die offene Seite immer nach innen gegen den nächsten Sack.", {"c": "lista", "tt": "SANDSÄCKE", "it": ["+Nur halb füllen", "+Versetzt stapeln", "+Offene Seite nach innen"], "q": [0.2, 0.45, 0.7], "h": "p"}],
 ["Darunter eine Plane, hochgezogen zur Wasserseite. Die Plane dichtet, die Säcke halten sie nur fest.", {"c": "obj", "o": "plane", "h": "p"}],
 ["Vier Säcke hoch sind genug. Höher drückt das Wasser dir die ganze Mauer um, und dann hast du zusätzlich Sand im Flur.", {"c": "ben", "h": "c", "amb": "strasse:nacht"}],
])

b("kalt", "Stunde 4: Nass ist kalt", [
 ["Stunde vier. Mein Nachbar hat zwei Stunden im Wasser gestanden und Sandsäcke geschleppt. Jetzt sitzt er auf der Treppe und zittert.", {"c": "duo", "amb": "flur", "wer": [["mann", 1180, "p", 0.3]], "h": "p", "d": 4}],
 ["Wasser zieht Wärme viel schneller aus dem Körper als Luft. Bei zehn Grad Wasser ist man nach einer Weile nicht mehr klar im Kopf. Und man merkt es selbst nicht.", {"c": "obj", "o": "thermo", "pct": 0.2, "val": "10 °C", "h": "m"}],
 ["Also raus aus den nassen Sachen, auch wenn er behauptet, es geht schon. Trockenes an, Decke drum, warmen Tee.", {"c": "lista", "tt": "NASS UND KALT", "it": ["+Nasses aus", "+Decke, warm trinken", "-Weiterarbeiten"], "q": [0.1, 0.4, 0.7], "h": "p"}],
 ["Ich war selbst fast genauso weit. Mir ist es erst aufgefallen, als ich die Tasse mit zwei Händen nehmen musste.", {"c": "ben", "h": "p", "m": 1}],
 ["Deshalb gilt in dieser Nacht eine Regel: Niemand geht allein ins Wasser, und keiner arbeitet länger als eine halbe Stunde am Stück.", {"c": "ben", "h": "n", "a": 0.7}],
])

b("wasser", "Stunde 5: Das Wasser ist kein Wasser", [
 ["Stunde fünf. Es wird hell. Im Hof steht eine braune Brühe, und darin schwimmen Dinge, die ich lieber nicht ansehe.", {"c": "obj", "o": "flut", "stand": 0.6, "dreck": 1, "h": "p", "d": 5}],
 ["Hochwasser ist nie nur Regenwasser. Die Kanalisation läuft über. Was da unten steht, ist auch Abwasser.", {"c": "lista", "tt": "IM WASSER", "it": ["-Abwasser", "-Heizöl", "-Scherben, Nägel"], "q": [0.25, 0.45, 0.7], "h": "m"}],
 ["Also: Handschuhe. Hohe Stiefel. Jede Schramme sofort waschen und abdecken. Und nichts essen, was damit in Berührung war.", {"c": "ben", "h": "p", "a": 0.7}],
 ["Frau Köhler fragt, ob das Leitungswasser noch gut ist. Gute Frage. Das sagt die Gemeinde durch. Bis dahin: abkochen.", {"c": "agua", "h": "p", "amb": "wohn:tag"}],
 ["Wir haben zwei volle Badewannen. Die haben wir angelassen, als noch Druck auf der Leitung war. Das war die beste Entscheidung der Nacht.", {"c": "obj", "o": "wanne", "h": "s"}],
])

b("boot", "Stunde 7: Das Boot", [
 ["Stunde sieben. Durch unsere Straße fährt ein Schlauchboot der Feuerwehr. Es hält bei jedem Haus und fragt dasselbe: Wollen Sie raus?", {"c": "duo", "amb": "strasse:nacht", "wer": [["helfer", 1180, "n", 0.6]], "h": "p", "d": 7}],
 ["Das ist keine leichte Frage. Wer bleibt, sitzt im Trockenen, aber vielleicht ohne Strom, ohne Wasser und ohne Heizung. Wer geht, kommt tagelang nicht zurück.", {"c": "lista", "tt": "BLEIBEN ODER RAUS?", "it": ["Oberes Stockwerk trocken", "Wasser und Essen für 3 Tage", "-Kranke, Kinder, Alte: raus"], "q": [0.25, 0.45, 0.75], "h": "p"}],
 ["Drei Dinge entscheiden. Habe ich einen trockenen Raum über dem Wasser? Habe ich Wasser und Essen für drei Tage? Und ist jemand dabei, der Medikamente braucht?", {"c": "ben", "h": "p", "a": 0.7}],
 ["Wir bleiben. Frau Köhler geht mit, weil ihre Tabletten für den Blutdruck noch bis morgen reichen. Sie nimmt die Fotoalben mit. Alle achtzehn.", {"c": "duo", "amb": "strasse:nacht", "wer": [["oma", 1180, "n", 0.4], ["helfer", 1420, "n"]], "h": "n"}],
 ["Und der Mann im Boot schreibt mit Kreide an unsere Hauswand, wie viele noch drin sind. Das macht er an jedem Haus. So weiß die nächste Schicht sofort Bescheid.", {"c": "obj", "o": "zettel", "voll": 6, "h": "p", "amb": "strasse:nacht"}],
])

b("oel", "Stunde 9: Der Tank", [
 ["Stunde neun. Und jetzt kommt das, was aus einem nassen Keller eine kaputte Existenz macht.", {"c": "ben", "h": "m", "n": 1, "d": 9}],
 ["Im Keller von Nummer vierzehn steht ein Heizöltank. Zweitausend Liter, zu einem Viertel voll. Ein Tank mit Öl ist leichter als Wasser.", {"c": "obj", "o": "tank", "pct": 0.25, "val": "2.000 L", "h": "m"}],
 ["Er schwimmt auf. Er dreht sich. Und dann reißen die Leitungen ab.", {"c": "obj", "o": "flut", "stand": 0.8, "dreck": 1, "h": "m", "t": "DER TANK SCHWIMMT", "tc": "r", "sfx": [[1278, 0.6, -8]]}],
 ["Danach riecht die ganze Straße. Öl zieht in den Putz, in den Estrich, in den Beton. Oft muss alles raus, bis auf die Mauern.", {"c": "obj", "o": "zahl", "val": "500 L", "sub": "ÖL REICHEN FÜR EIN HAUS", "h": "m"}],
 ["Dagegen hilft genau eine Sache, und zwar vorher. Den Tank am Boden verankern oder beschweren, damit er nicht aufschwimmen kann.", {"c": "lista", "tt": "VORHER", "it": ["+Tank verankern", "+Rückstauklappe prüfen", "+Nichts Wertvolles unten"], "q": [0.4, 0.6, 0.8], "h": "p"}],
 ["Wenn Öl austritt: sofort die Feuerwehr anrufen. Nicht abwarten, nicht selbst aufwischen. Das ist einer der wenigen Fälle, in denen sie trotzdem kommen.", {"c": "ben", "h": "m", "a": 0.8}],
], tenso=1)

b("strom", "Stunde 11: Das Licht geht an", [
 ["Stunde elf. Am Vormittag kommt der Strom im Ort zurück. Und im Haus gegenüber macht jemand sofort alles wieder an.", {"c": "duo", "amb": "strasse:tag", "wer": [["mann", 1180, "n", 0.6]], "h": "m", "d": 11}],
 ["Das darf man erst, wenn ein Elektriker draufgeschaut hat. Eine Steckdose, die unter Wasser stand, sieht trocken aus und ist es innen nicht.", {"c": "lista", "tt": "NACH DEM WASSER", "it": ["-Sofort einschalten", "+Erst Elektriker", "+Geräte trocknen lassen"], "q": [0.2, 0.5, 0.75], "h": "m"}],
 ["Die Heizung bleibt auch aus. Ein Brenner, der nass geworden ist, wird vom Fachmann freigegeben. Vorher nicht.", {"c": "ben", "h": "p"}],
 ["Bei uns bleibt die untere Etage stromlos. Oben läuft eine Lampe und der Kühlschrank. Das reicht.", {"c": "obj", "o": "sicherung", "h": "n"}],
 ["Es gibt an diesem Morgen einen Hausbrand im Nachbarort. Keine Flut. Strom auf nassen Leitungen.", {"c": "escuro", "h": "m", "n": 2}],
])

b("pumpe", "Stunde 14: Zu früh gepumpt", [
 ["Stunde vierzehn. Das Wasser auf der Straße geht zurück. Und in der ganzen Straße springen Pumpen an. Alle wollen ihren Keller leer haben. Sofort.", {"c": "duo", "amb": "strasse:tag", "menge": 7, "mh": "n", "wer": [["mann", 1180, "n", 0.5]], "h": "p", "d": 14}],
 ["Das ist der zweite große Fehler dieser Nacht. Draußen im Boden steht das Wasser noch hoch. Drinnen hält es die Wände von außen im Gleichgewicht.", {"c": "lista", "tt": "WARUM NICHT SOFORT?", "it": ["Draußen|hoch", "Drinnen|hoch", "+Zusammen: stabil"], "q": [0.3, 0.45, 0.8], "h": "p"}],
 ["Pumpt man den Keller zu schnell leer, drückt das Grundwasser von außen weiter. Dann kann der Boden hochkommen oder eine Wand reißen.", {"c": "ben", "h": "m"}],
 ["Also langsam. Erst messen, ob draußen das Wasser gefallen ist, und dann in Etappen abpumpen.", {"c": "lista", "tt": "ABPUMPEN", "it": ["+Erst draußen messen", "+In Etappen", "-Alles auf einmal"], "q": [0.2, 0.45, 0.7], "h": "p"}],
 ["Und das abgepumpte Wasser kommt auf das eigene Grundstück. Nicht in den Gully. Der Gully ist der Grund, warum es überhaupt im Keller steht.", {"c": "ben", "h": "c", "a": 0.6}],
])

b("tiefgarage", "Stunde 16: Die Tiefgarage", [
 ["Stunde sechzehn. Zwei Straßen weiter steht eine Tiefgarage unter Wasser. Vierzig Autos. Und am Gitter steht ein Mann und will noch runter, um seins zu holen.", {"c": "duo", "amb": "strasse:tag", "wer": [["mann", 1180, "m", 0.6]], "h": "m", "d": 16}],
 ["Eine Tiefgarage ist bei Hochwasser die gefährlichste Stelle im ganzen Viertel. Sie füllt sich von oben, und die Rampe wird zum Wasserfall.", {"c": "obj", "o": "flut", "stand": 0.75, "dreck": 1, "h": "m"}],
 ["Dazu kommt: Das Tor ist elektrisch, und der Strom ist weg. Wer unten ist, kommt nur noch die Treppe hoch, wenn er sie im Dunkeln findet.", {"c": "lista", "tt": "TIEFGARAGE", "it": ["-Füllt sich von oben", "-Tor ohne Strom", "-Auto ist Blech"], "q": [0.25, 0.5, 0.8], "h": "m"}],
 ["Die Feuerwehr lässt ihn nicht runter. Er schreit sie an. Eine Stunde später bedankt er sich bei ihnen.", {"c": "duo", "amb": "strasse:tag", "wer": [["mann", 1180, "p", 0.2]], "h": "p"}],
 ["Das Auto ist nach zwanzig Zentimetern Wasser im Innenraum sowieso ein Fall für die Versicherung. Kein Blech der Welt ist eine Treppe im Dunkeln wert.", {"c": "ben", "h": "n", "a": 0.7}],
], tenso=1)

b("frage", "Stunde 18: Eine Frage an dich", [
 ["Stunde achtzehn. Bevor ich dir erzähle, wie es ausgeht: Weißt du, wo bei dir der Hauptschalter für den Strom ist? Im Dunkeln, ohne nachzuschauen?", {"c": "pergunta", "h": "p", "d": 18}],
 ["Schreib ja oder nein in die Kommentare. Und wenn es nein ist, dann steh heute Abend einmal auf.", {"c": "pergunta", "h": "n"}],
])

b("essen", "Stunde 19: Zwei Töpfe", [
 ["Stunde neunzehn. Der erste Tag geht zu Ende, und keiner von uns hat seit dem Abend davor etwas Richtiges gegessen.", {"c": "duo", "amb": "wohn:tag", "wer": [["oma", 1180, "p"]], "h": "p", "d": 19}],
 ["Der Kühlschrank im Erdgeschoss ist aus. Alles, was darin stand und nass geworden ist, kommt weg. Auch Gläser mit Deckel, wenn der Rand unter Wasser war.", {"c": "lista", "tt": "ESSEN NACH DER FLUT", "it": ["-Alles Nasse", "-Angetaute Kühlware", "+Dosen, abgewaschen"], "q": [0.3, 0.5, 0.75], "h": "p"}],
 ["Dosen sind in Ordnung, wenn man sie mit sauberem Wasser abwäscht und abtrocknet, bevor man sie aufmacht.", {"c": "obj", "o": "lata", "h": "n"}],
 ["Gekocht wird auf dem Campingkocher, und zwar für alle zusammen. Zwei große Töpfe sind weniger Arbeit als sechs kleine.", {"c": "duo", "amb": "strasse:tag", "menge": 7, "mh": "s", "wer": [["arbeiter", 1180, "s", 0.4]], "h": "s"}],
 ["Und es hat noch einen zweiten Grund. Nach so einem Tag sitzt keiner gern allein in einer nassen Wohnung.", {"c": "ben", "h": "n"}],
])

b("schlamm", "Stunde 20: Der Schlamm", [
 ["Stunde zwanzig. Im Erdgeschoss von Frau Köhler steht kein Wasser mehr. Es steht Schlamm. Vier Zentimeter, überall, bis unter die Heizkörper.", {"c": "duo", "amb": "wohn:tag", "wer": [["oma", 1200, "p"]], "h": "p", "d": 20}],
 ["Schlamm muss raus, solange er nass ist. Getrocknet wird er hart wie Zement, und dann holt man ihn mit dem Spachtel.", {"c": "ben", "h": "p", "a": 0.7}],
 ["Vorher aber fotografieren. Jeder Raum, jede Wand, die Höhe vom Wasserrand. Das ist später der Unterschied zwischen einer Versicherung, die zahlt, und einem langen Brief.", {"c": "obj", "o": "handy", "val": "47 FOTOS", "h": "p"}],
 ["Dann rausschaufeln, mit klarem Wasser nachspülen, und alles aufmachen, was aufgeht. Türen, Fenster, Fußleisten ab.", {"c": "lista", "tt": "NACH DEM WASSER", "it": ["1. Fotos", "2. Schlamm raus", "3. Trocknen, lüften"], "q": [0.2, 0.45, 0.7], "h": "p"}],
 ["Was nass war und aus Pappe oder Dämmwolle ist, kommt raus. Es sieht nach drei Tagen trocken aus und schimmelt nach drei Wochen.", {"c": "obj", "o": "mofo", "h": "m"}],
])

b("versicherung", "Stunde 21: Das Wort, das fehlt", [
 ["Stunde einundzwanzig. Mein Nachbar telefoniert mit seiner Versicherung und wird immer leiser.", {"c": "duo", "amb": "strasse:tag", "wer": [["mann", 1180, "p", 0.3]], "h": "p", "d": 21}],
 ["Eine normale Wohngebäudeversicherung zahlt bei Feuer, Sturm und Leitungswasser. Für Hochwasser braucht man einen Zusatz. Der heißt Elementarschaden.", {"c": "lista", "tt": "WER ZAHLT?", "it": ["Feuer, Sturm|normal", "-Hochwasser|nur mit Zusatz"], "q": [0.3, 0.65], "h": "p"}],
 ["Ohne dieses Wort im Vertrag zahlt sie den Keller nicht, das Wohnzimmer nicht und die Heizung nicht.", {"c": "ben", "h": "m"}],
 ["Er hat es nie dazugebucht, weil hier seit vierzig Jahren nichts passiert ist. Das war auch wahr. Bis vorgestern.", {"c": "duo", "amb": "strasse:tag", "wer": [["mann", 1180, "m", 0.2]], "h": "p"}],
 ["Such den Vertrag heute heraus und schau nach, ob das Wort drinsteht. Das dauert fünf Minuten und ist das Billigste in diesem ganzen Video.", {"c": "obj", "o": "mappe", "h": "n", "a": 0.8}],
])

b("tiere", "Stunde 21: Die Katze und der Rest", [
 ["Im zweiten Stock sitzt seit gestern eine Katze auf dem Schrank und kommt nicht runter. Und unten im Hof schwimmt das Kaninchen von Elif in seinem Stall.", {"c": "duo", "amb": "wohn:tag", "wer": [["kind", 1180, "m", 0.6]], "h": "p"}],
 ["Tiere gehören beim Hochwasser mit in die oberen Räume, zusammen mit Futter und einer Transportbox. Der Stall im Garten ist genau die falsche Stelle.", {"c": "lista", "tt": "TIERE", "it": ["+Mit nach oben", "+Futter und Box", "-Stall im Garten"], "q": [0.3, 0.5, 0.75], "h": "p"}],
 ["Niemand springt dem Kaninchen hinterher. Das ist hart, und es ist trotzdem richtig. In fließendem Wasser stirbt man auch für ein Kaninchen.", {"c": "ben", "h": "m"}],
 ["Der Nachbar angelt den Stall am Ende mit einer Harke vom Fenster aus. Vom Trockenen. Das Kaninchen ist nass und sauer und lebt.", {"c": "duo", "amb": "wohn:tag", "wer": [["mann", 1180, "s", 0.7]], "h": "s"}],
 ["Und die Katze kommt in der Nacht von selbst runter, als es ruhig wird. Sie legt sich auf Frau Köhlers Fotoalben.", {"c": "duo", "amb": "wohn:nacht", "n": 1, "wer": [["oma", 1180, "s", 0.3]], "h": "s"}],
])

b("nachbarn", "Stunde 22: Die Kette", [
 ["Stunde zweiundzwanzig. Vor dem Haus steht eine Reihe von Leuten, die ich zum Teil noch nie gesehen habe. Sie reichen Eimer durch.", {"c": "duo", "amb": "strasse:tag", "menge": 11, "mh": "n", "wer": [["arbeiter", 1200, "n", 0.6]], "h": "s", "d": 22}],
 ["Einer von ihnen ist siebzehn und hat einen Trecker. Einer hat zwanzig Brote dabei. Eine Frau hat nichts dabei und schreibt auf, wer welches Werkzeug verliehen hat.", {"c": "duo", "amb": "strasse:tag", "menge": 9, "mh": "s", "wer": [["junge", 1180, "s", 0.5]], "h": "s"}],
 ["Das ist der Teil, über den in den Nachrichten am wenigsten gesprochen wird. In der ersten Nacht ist man allein. Ab dem ersten Morgen ist man es nicht mehr.", {"c": "ben", "h": "n", "amb": "strasse:tag"}],
 ["Frau Köhler kocht für alle Kaffee. Auf einem Campingkocher, draußen auf der Treppe, mit Wasser aus meiner Badewanne.", {"c": "duo", "amb": "strasse:tag", "wer": [["oma", 1180, "s", 0.4]], "h": "s"}],
])

b("kopf", "Stunde 23: Was danach kommt", [
 ["Stunde dreiundzwanzig. Es ist still, und mir fallen die Hände von selbst runter. Das ist der Moment, in dem es anfängt.", {"c": "ben", "h": "p", "n": 1, "d": 23}],
 ["Solange man schleppt, funktioniert man. Wenn das Schleppen aufhört, kommt der Kopf hinterher. Dann sitzt man vor einem Berg Schlamm und weiß nicht, wo man anfangen soll.", {"c": "ben", "h": "p", "n": 1, "m": 1}],
 ["Dagegen hilft keine Checkliste. Es hilft, einen einzigen Raum fertig zu machen. Einen. Und darin dann zu schlafen.", {"c": "lista", "tt": "ERSTE WOCHE", "it": ["+Ein Zimmer fertig", "+Feste Zeiten", "+Reden statt schweigen"], "q": [0.35, 0.55, 0.8], "h": "p"}],
 ["Nach großen Hochwassern kommen Monate später oft noch Schlafprobleme und Angst bei starkem Regen. Das ist normal, und dafür gibt es Hilfe, die nichts kostet.", {"c": "ben", "h": "p"}],
 ["Frau Köhler sagt an diesem Abend einen Satz, den ich nicht vergessen habe. Das Haus ist nass, nicht weg.", {"c": "duo", "amb": "wohn:tag", "wer": [["oma", 1180, "n", 0.3]], "h": "n"}],
])

b("ende", "Stunde 24: Was ich seitdem anders mache", [
 ["Stunde vierundzwanzig. Mein Keller ist leer, meine Waschmaschine ist Schrott, und im Treppenhaus steht eine Linie aus Schlamm, einen Meter zwanzig hoch.", {"c": "ben", "h": "n", "amb": "flur", "d": 24}],
 ["Vier Dinge mache ich seitdem anders. Nichts Wichtiges steht noch im Keller. Die Papiere liegen oben in einer Mappe.", {"c": "obj", "o": "mappe", "h": "n"}],
 ["Ich weiß, wo der Hauptschalter ist. Und ich habe in der Warn-App die Warnungen für meinen Bach angeschaltet. Das kostet nichts und dauert zwei Minuten.", {"c": "lista", "tt": "VIER DINGE", "it": ["+Keller leer", "+Papiere oben", "+Hauptschalter", "+Warn-App an"], "q": [0.1, 0.3, 0.5, 0.75], "h": "s"}],
 ["Frau Köhler hat die Fotoalben inzwischen in den ersten Stock getragen. Alle achtzehn.", {"c": "duo", "amb": "wohn:tag", "wer": [["oma", 1180, "s", 0.3]], "h": "s"}],
 ["Wenn du sehen willst, was fünf Tage ohne Strom mit einer Familie machen: Das Video ist hier. Abonnier den Kanal. Wir sehen uns morgen.", {"c": "fim", "sem": 1, "tt": "NIE IN DEN KELLER"}],
])

e.fim(titulo="Hochwasser: 7 Minuten bis das Wasser im Haus ist", mus_calma=[188, 588, 607], mus_tensa=[612, 565])
