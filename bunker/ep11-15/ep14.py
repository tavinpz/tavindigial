# Ben überlebt · ep14 "Krieg in Deutschland: Meine ersten 7 Tage" (21/12/2026)
# Ficção civil: nenhum país, partido ou político citado. Espinha: a promessa a Jonas (cuidar da Emmi, 6, e levá-la à avó) e se ele vai escrever.
# Virada: dia 5, o perigo não é o foguete, é a mensagem falsa. Fatos: 579 abrigos / 478 mil lugares (BImA/BBK), regra das 2 paredes e notgepäck (BBK),
# sirene 1 min oscilante = alerta, 1 min contínuo = fim (BBK), art. 115a GG (2/3), Arbeitssicherstellungsgesetz, cápsula SOS para criança (BBK).
from base import Ep
e = Ep(14, "v14", placa="TAG"); b = e.bloco

b("gancho", "Montag, 4:52 Uhr", [
 ["Montag, vier Uhr zweiundfünfzig. In Deutschland ist Krieg. Und ich erfahre es von meinem Handy, weil alle Handys im Haus gleichzeitig schreien.", {"c": "obj", "o": "warn", "n": 1, "h": "m", "amb": "wohn:nacht", "w1": "AMTLICHE WARNUNG", "w2": "Schutz suchen. Radio hören.", "d": 1}],
 ["Draußen heulen Sirenen. Auf und ab, auf und ab, eine ganze Minute lang.", {"c": "sky", "ceu": "nacht", "sirene": 1}],
 ["Zwei Stunden später klingelt mein bester Freund Jonas. Neben ihm steht seine Tochter Emmi. Sechs Jahre alt, rosa Rucksack.", {"c": "duo", "amb": "flur", "wer": [["mann", 1120, "p"], ["kind", 1400, "p"]], "h": "p"}],
 ["Er sagt: Zwei Tage, Ben. Dann hole ich sie wieder ab.", {"c": "duo", "amb": "flur", "wer": [["mann", 1120, "n", 0.6, 1], ["kind", 1400, "s"]], "h": "m"}],
 ["Es werden keine zwei Tage. Das hier sind meine ersten sieben. Und das Gefährlichste in dieser Woche ist keine Rakete. Es ist eine Nachricht.", {"c": "ben", "h": "m", "a": 0.8}],
], tenso=1)

b("sirene", "Tag 1: Was der Ton bedeutet", [
 ["Tag eins. Die meisten Leute auf unserer Straße machen nach der Sirene dasselbe. Sie gehen vor die Tür und schauen in den Himmel.", {"c": "sky", "ceu": "abend", "b": 1, "h": "p"}],
 ["Das ist genau falsch herum. Eine Minute auf und ab heißt: Gefahr, rein, Radio an. Eine Minute gleicher Ton heißt: vorbei.", {"c": "lista", "tt": "SIRENE, 1 MINUTE", "it": ["-Auf und ab|Gefahr", "Ein langer Ton|vorbei"], "q": [0.35, 0.75], "h": "m"}],
 ["Ich habe das nicht gewusst. Emmi schon. Aus der Schule, vom Warntag.", {"c": "duo", "amb": "wohn:tag", "wer": [["kind", 1200, "s", 0.8, 1]], "h": "c"}],
 ["Im Radio spricht eine Frau ganz langsam. Der Bundestag tritt zusammen. Zwei Drittel müssen zustimmen, dann gilt offiziell der Verteidigungsfall.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "p"}],
 ["Was das für mich heißt, sagt sie nicht. Sie sagt nur: Bleiben Sie zu Hause. Füllen Sie Wasser ab. Halten Sie die Straßen frei.", {"c": "lista", "tt": "DAS RADIO SAGT", "it": ["+Zu Hause bleiben", "+Wasser abfüllen", "+Straßen frei halten"], "q": [0.45, 0.62, 0.8], "h": "p"}],
])

b("wanne", "Tag 1: Die ersten zwei Stunden", [
 ["Also Wasser. Solange der Hahn noch läuft, ist es umsonst. Badewanne voll, Töpfe voll, jede Flasche voll.", {"c": "obj", "o": "wanne", "h": "c", "t": "150 LITER", "tc": "b"}],
 ["Trinken würde ich aus der Wanne nur abgekocht. Aber für Toilette und Waschen reicht sie eine Woche.", {"c": "ben", "h": "c"}],
 ["Dann laden. Handy, Powerbank, Taschenlampe. Alles, was einen Akku hat, hängt jetzt an der Steckdose.", {"c": "obj", "o": "bateria", "nv": 0.3, "h": "p"}],
 ["Und dann mache ich den ersten Fehler. Ich fahre einkaufen. Wie alle anderen auch.", {"c": "ben", "h": "m", "a": 0.6}],
])

b("markt", "Tag 1: Das Regal", [
 ["Um neun Uhr stehen vor dem Supermarkt zweihundert Menschen. Um zehn Uhr ist das Nudelregal leer. Um elf ist alles leer, was man nicht kühlen muss.", {"c": "obj", "o": "regal", "h": "m", "voll": 0.1}],
 ["Nicht, weil es kein Essen mehr gibt. Sondern weil ein Supermarkt kein Lager hat. Er lebt davon, dass jede Nacht ein Lastwagen kommt.", {"c": "ben", "h": "p", "a": 0.6, "amb": "strasse:tag"}],
 ["Deutschland macht seine Teller normalerweise jeden Tag neu voll. Wenn alle am selben Tag für zehn Tage kaufen, reicht es für keinen.", {"c": "lousa", "it": ["1 Tag × 1", "oder", "10 Tage × 1 Tag"], "q": [0.1, 0.5, 0.65], "mex": 1, "h": "p"}],
 ["Die Karte geht nicht mehr. Das System ist überlastet, sagt die Kassiererin. Sie weint dabei ein bisschen, und sie scannt trotzdem weiter.", {"c": "duo", "amb": "strasse:tag", "wer": [["frau", 1180, "m", 0.5]], "menge": 8, "mh": "m", "h": "m", "t": "NUR BARGELD", "tc": "r"}],
 ["Ich habe vierzig Euro. Emmi sucht aus: Haferflocken, Erdnussmus, Äpfel, Kekse. Ehrlich gesagt hätte ich es nicht besser gemacht.", {"c": "duo", "amb": "strasse:tag", "wer": [["kind", 1200, "s", 0.7, 1]], "h": "s"}],
 ["Zu Hause zähle ich. Mit dem, was schon im Schrank war, sind das neun Tage für uns zwei. Nur, weil ich im Herbst zwei Regale voll gemacht habe. Ganz in Ruhe.", {"c": "estoque", "vazias": [3, 7, 11, 16, 20], "amb": "", "h": "c"}],
])

b("nacht1", "Tag 1: Zwei Wände", [
 ["Kurz vor Mitternacht geht die Sirene wieder. Emmi steht schon an der Tür. Mit Rucksack.", {"c": "duo", "amb": "wohn:nacht", "n": 1, "wer": [["kind", 1200, "m", 0.2, 1]], "h": "m", "sirene": 1}],
 ["Wohin? Einen Bunker suchen? Ich kann es abkürzen. In ganz Deutschland gibt es noch fünfhundertneunundsiebzig öffentliche Schutzräume.", {"c": "obj", "o": "zahl", "val": "579", "sub": "SCHUTZRÄUME IN DEUTSCHLAND", "h": "p"}],
 ["Platz für ungefähr vierhundertachtundsiebzigtausend Menschen. Bei vierundachtzig Millionen. Und einsatzbereit ist laut Regierung kein einziger.", {"c": "lousa", "it": ["84 Millionen", ": 478.000", "= 1 von 175"], "q": [0.35, 0.05, 0.6], "mex": 1, "h": "m"}],
 ["Zwischen Alarm und Einschlag bleiben oft nur Minuten. Der beste Schutz ist deshalb nicht der stärkste. Es ist der, den du in zwei Minuten erreichst.", {"c": "ben", "h": "m", "a": 0.9}],
 ["Unser Keller ist dreiundvierzig Stufen entfernt. Emmi hat sie gezählt. Keine Fenster, zwei Wände bis nach draußen. Und ein zweiter Ausgang, falls die Treppe zu ist.", {"c": "lista", "tt": "GUTER KELLER", "it": ["+Keine Fenster", "+2 Wände bis draußen", "+Zweiter Ausgang"], "q": [0.35, 0.5, 0.75], "h": "p"}],
 ["Unten sitzen schon elf Nachbarn auf Getränkekisten. Keiner redet. Dann fragt Emmi laut, ob jemand Uno dabei hat.", {"c": "duo", "amb": "keller", "menge": 9, "mh": "p", "wer": [["kind", 1160, "s", 0.8, 1]], "h": "p"}],
 ["Herr Brandt aus dem Erdgeschoss hat Uno dabei.", {"c": "duo", "amb": "keller", "wer": [["opa", 1200, "s", 0.5]], "h": "s"}],
], tenso=1)

b("knall", "Tag 2: Der erste Einschlag", [
 ["Tag zwei, drei Uhr zehn. Man hört es nicht kommen. Das Licht geht aus, der Boden hebt sich, und aus der Decke rieselt Putz.", {"c": "bruch", "flur": 1, "lieg": 1, "q": 0.45, "d": 2, "n": 1}],
 ["Es war nicht unser Haus. Es war das Umspannwerk, zwei Kilometer weiter.", {"c": "sky", "ceu": "rot", "feuer": 1, "rauch": 1, "sfx": [[1686, 0.1, -10]]}],
 ["Mein erster Gedanke ist: hochgehen und nachsehen. Herr Brandt hält mich am Ärmel fest.", {"c": "duo", "amb": "keller:dunkel", "n": 1, "wer": [["opa", 1150, "m", 0.9, 1]], "h": "m"}],
 ["Erst warten, sagt er. Oft kommt ein zweiter. Und der trifft die, die nach dem ersten schauen gehen.", {"c": "duo", "amb": "keller:dunkel", "n": 1, "wer": [["opa", 1150, "n", 0.5, 1]], "h": "m", "t": "NICHT HINLAUFEN", "tc": "r"}],
 ["Elf Minuten später kommt der zweite.", {"c": "escuro", "h": "m", "n": 2, "sfx": [[1686, 0.55, -2], [1278, 0.62, -7]]}],
 ["Am Morgen liegt im Hof etwas Metallisches, so lang wie mein Arm. Wir gehen nicht hin. Wir fotografieren es nicht. Abstand, Tür zu, eins eins null.", {"c": "lista", "tt": "UNBEKANNTES TEIL", "it": ["+Abstand halten", "+110 anrufen", "-Anfassen"], "q": [0.45, 0.8, 0.6], "h": "m", "amb": "strasse:asche"}],
], tenso=1)

b("glas", "Tag 2: Das Kreuz aus Klebeband", [
 ["Im Haus sind sechs Scheiben kaputt. Der Student aus dem zweiten Stock klebt jetzt auf alle anderen ein großes Kreuz aus Klebeband.", {"c": "duo", "amb": "wohn:bruch", "wer": [["junge", 1200, "n", 0.9, 1]], "h": "p"}],
 ["Das sieht man in jedem Kriegsfilm. Es hilft nur leider fast nichts. Die Scheibe bricht trotzdem. Es klebt höchstens ein paar Splitter zusammen.", {"c": "bruch", "q": 0.5, "est": "tag", "x": 1400, "h": "p"}],
 ["Was wirklich hilft, kostet kein Geld. Nicht neben dem Fenster schlafen. Wir ziehen die Matratzen in den Flur.", {"c": "duo", "amb": "flur", "wer": [["kind", 1180, "s", 0.9]], "h": "s"}],
 ["Und neben jede Matratze stellen wir Schuhe. Feste Schuhe. Wer nachts barfuß über Glas läuft, läuft am nächsten Tag gar nicht mehr.", {"c": "ben", "h": "m", "amb": "flur", "a": 0.7}],
 ["Emmi stellt ihre Gummistiefel mit den Fröschen ganz ordentlich hin. Dann fragt sie, ob Papa auch Schuhe neben dem Bett hat.", {"c": "duo", "amb": "flur", "n": 1, "wer": [["kind", 1180, "p", 0, 1]], "h": "p"}],
])

b("drohne", "Tag 2: Das Geräusch", [
 ["In der zweiten Nacht lerne ich ein neues Geräusch. Es klingt wie ein altes Moped, das sehr weit oben fährt. Und nicht näher kommt. Und nicht wegfährt.", {"c": "sky", "ceu": "dunkel", "drohne": 1, "li": 0}],
 ["Eine Drohne. Alle Leute im Haus machen dasselbe. Sie gehen ans Fenster und suchen sie am Himmel.", {"c": "duo", "amb": "wohn:nacht", "n": 1, "wer": [["junge", 1180, "p", 0.8, 1]], "h": "p"}],
 ["Ich mache das Gegenteil. Licht aus, weg vom Fenster, in den Flur. Ein helles Fenster in einer dunklen Stadt sieht man kilometerweit.", {"c": "ben", "h": "m", "n": 1, "a": 0.7, "amb": "flur"}],
 ["Solange du das Moped hörst, fliegt es. Gefährlich wird es, wenn der Motor plötzlich aufheult. Oder wenn er aufhört.", {"c": "lista", "tt": "DAS GERÄUSCH", "it": ["Gleichmäßig|fliegt", "-Heult auf|Boden!", "-Stille|Boden!"], "q": [0.05, 0.55, 0.85], "h": "m"}],
 ["Emmi hat eine eigene Regel. Wenn das Moped kommt, hält sie ihrem Stofftier die Ohren zu. Nicht sich selbst. Dem Hasen.", {"c": "duo", "amb": "flur", "n": 1, "wer": [["kind", 1160, "p", 0.2, 1]], "h": "s"}],
 ["Nach zwanzig Minuten wird es leiser. Keiner im Flur atmet laut aus. Wir haben alle Angst, dass es uns hört.", {"c": "escuro", "h": "m", "n": 2}],
], tenso=1)

b("kaffee", "Tag 3: Die Kaffeemaschine", [
 ["Am Morgen von Tag drei passiert etwas Albernes. Herr Brandt stellt seine Kaffeemaschine in den Hof und sagt, er gibt einen aus.", {"c": "duo", "amb": "strasse:tag", "wer": [["opa", 1180, "s", 0.7]], "h": "c"}],
 ["Es gibt seit zwei Tagen keinen Strom. Er weiß das. Er stellt sie trotzdem hin, mit Untertassen daneben.", {"c": "ben", "h": "c", "amb": "strasse:tag"}],
 ["Dann kocht der Student Wasser auf dem Campingkocher, und wir machen Kaffee mit einem Sieb und einer alten Socke. Er schmeckt furchtbar.", {"c": "duo", "amb": "strasse:tag", "menge": 7, "mh": "s", "wer": [["junge", 1160, "s", 0.6]], "h": "s"}],
 ["Elf Leute stehen im Hof und trinken furchtbaren Kaffee. Niemand redet über Raketen.", {"c": "duo", "amb": "strasse:tag", "menge": 9, "mh": "s", "wer": [["kind", 1160, "s", 0.8, 1]], "h": "s"}],
 ["Mir ist das vorher nie aufgefallen. Angst wird kleiner, wenn man etwas Normales tut. Und zwar zusammen.", {"c": "ben", "h": "n", "amb": "strasse:tag"}],
])

b("rucksack", "Tag 3: Was in den Rucksack kommt", [
 ["Tag drei. Kein Strom, aber noch Wasser. Und ich packe. Nicht weil wir gehen. Sondern weil man in einer Minute nicht denken kann.", {"c": "obj", "o": "rucksack", "h": "p", "d": 3}],
 ["Ganz nach oben kommt, was man nicht nachkaufen kann. Ausweise, Geburtsurkunden, Versicherung. Einmal auf Papier, einmal als Foto auf dem Handy.", {"c": "obj", "o": "mappe", "h": "p"}],
 ["Dann Medikamente. Bargeld in kleinen Scheinen. Wasser für zwei Tage. Warme Sachen. Ladekabel. Und ein Stofftier, das keinen Platz hat und trotzdem mitkommt.", {"c": "lista", "tt": "IN EINER MINUTE WEG", "it": ["+Medikamente", "+Kleine Scheine", "+Wasser, 2 Tage", "+Ein Stofftier"], "q": [0.05, 0.2, 0.4, 0.75], "h": "s"}],
 ["Für Kinder empfiehlt das Bundesamt noch etwas, das ich fast vergessen hätte. Eine kleine Kapsel zum Umhängen. Darin ein Zettel mit Name, Geburtstag und Adresse.", {"c": "obj", "o": "zettel", "h": "p", "t": "FÜR KINDER", "tc": "y"}],
 ["Ich schreibe: Emmi Lorenz. Und darunter die Nummer ihrer Oma. Dreihundert Kilometer weiter westlich.", {"c": "obj", "o": "zettel", "voll": 1, "h": "p", "a": 0.8}],
 ["Meine Hand zittert dabei. Ich schreibe den Zettel für den Fall, dass ich nicht mehr neben ihr stehe.", {"c": "ben", "h": "p", "n": 1}],
])

b("brunnen", "Tag 3: Der Brunnen, den keiner kennt", [
 ["Am Nachmittag wird der Wasserhahn dünn. Dann tropft er. Dann nichts. Ohne Strom keine Pumpen, ohne Pumpen kein Druck.", {"c": "agua", "h": "p", "amb": "wohn:tag"}],
 ["Und Herr Brandt sagt etwas Erstaunliches. Er sagt: Dann nehmen wir eben den Brunnen. Hinter dem Spielplatz.", {"c": "duo", "amb": "flur", "wer": [["opa", 1160, "n", 0.7]], "h": "c"}],
 ["Ich wohne seit sechs Jahren hier. Ich bin tausendmal daran vorbeigelaufen. Ich dachte, das ist Kunst.", {"c": "obj", "o": "pumpe", "h": "c", "amb": "strasse:tag"}],
 ["Es ist ein Notbrunnen. Davon gibt es in Deutschland ungefähr fünftausend. Gebohrt für genau so einen Tag. Sie laufen ohne das normale Netz.", {"c": "obj", "o": "zahl", "val": "5.000", "sub": "NOTBRUNNEN IN DEUTSCHLAND", "h": "p"}],
 ["Für jeden sind fünfzehn Liter am Tag geplant. Zum Trinken kommt eine Chlortablette hinein. Eine auf zehn Liter, dann eine halbe Stunde warten. Emmi pumpt. Sie hängt sich mit beiden Füßen an den Hebel.", {"c": "duo", "amb": "strasse:tag", "wer": [["kind", 1160, "s", 1, 1]], "menge": 6, "mh": "n", "h": "s", "t": "15 LITER AM TAG", "tc": "b"}],
 ["Such heute mal auf der Karte deiner Stadt nach dem Wort Notbrunnen. Es dauert eine Minute. Und danach läufst du anders durch deine Straße.", {"c": "ben", "h": "n", "a": 0.9}],
])

b("medizin", "Tag 3: Der Zettel an der Tür", [
 ["Am selben Abend klebe ich ein leeres Blatt unten an die Haustür. Überschrift: Wer kann was? Und: Wer braucht was?", {"c": "lousa", "it": ["Wer kann was?", "Wer braucht was?"], "q": [0.5, 0.8], "mex": 1, "h": "p"}],
 ["Eine Stunde später steht da mehr, als ich in sechs Jahren über dieses Haus gelernt habe.", {"c": "ben", "h": "c", "a": 0.5}],
 ["Dritter Stock: Krankenschwester in Rente. Zweiter Stock: kann Funkgerät. Erdgeschoss: hat Werkzeug. Und ganz unten, klein, mit Bleistift: Insulin, reicht noch neun Tage.", {"c": "lista", "tt": "UNSER HAUS", "it": ["+Krankenschwester", "+Funkgerät", "+Werkzeug", "-Insulin: 9 Tage"], "q": [0.05, 0.28, 0.45, 0.8], "h": "p"}],
 ["Das hat Herr Brandt geschrieben. Er hätte es nie laut gesagt.", {"c": "duo", "amb": "flur", "wer": [["opa", 1160, "p"]], "h": "p"}],
 ["Insulin hält im Kühlschrank am längsten. Aber es darf niemals einfrieren. Ohne Strom heißt das: ein nasses Tuch darum, und ab in die kühlste Ecke vom Keller.", {"c": "duo", "amb": "keller", "wer": [["opa", 1160, "n", 0.4]], "h": "p", "t": "KÜHL, NICHT GEFROREN", "tc": "b"}],
 ["Am nächsten Morgen geht die Krankenschwester mit seinem Rezept zur Apotheke. Und zwar sofort, nicht erst am achten Tag.", {"c": "ben", "h": "n"}],
])

b("jonas", "Tag 3: Warum Jonas gehen musste", [
 ["Jonas ist Reservist. Und Krankenpfleger. Er wird also gleich von zwei Seiten gebraucht.", {"c": "duo", "amb": "strasse:abend", "wer": [["mann", 1200, "n"]], "h": "p"}],
 ["Im Verteidigungsfall gilt die Wehrpflicht wieder. Und dann gibt es noch ein Gesetz, von dem ich noch nie gehört hatte. Es heißt Arbeitssicherstellungsgesetz.", {"c": "lista", "tt": "IM VERTEIDIGUNGSFALL", "it": ["Wehrpflicht", "Arbeit, die bleiben muss", "Sprit zuerst für Helfer"], "q": [0.1, 0.7, 0.9], "h": "p"}],
 ["Wer im Krankenhaus, im Wasserwerk oder bei der Bahn arbeitet, kann dann nicht einfach kündigen. Man kann sogar dorthin verpflichtet werden.", {"c": "ben", "h": "p"}],
 ["Auf der Hauptstraße fahren seit heute Morgen Kolonnen nach Osten. Vier Stunden lang. Alle anderen müssen warten.", {"c": "kolonne", "h": "p"}],
 ["Emmi winkt jedem einzelnen Lastwagen. Es könnte ja Papa drin sitzen.", {"c": "kolonne", "wer": 1, "h": "p"}],
])

b("handy", "Tag 4: Das Foto", [
 ["Tag vier. Für eine Stunde gibt es wieder Netz. Und der Student zeigt mir stolz sein Video. Die Kolonne, unsere Straße, sogar das Ortsschild.", {"c": "duo", "amb": "flur", "wer": [["junge", 1180, "s", 0.9, 1]], "h": "p", "d": 4}],
 ["Neuntausend Aufrufe. Ich bitte ihn, es sofort zu löschen.", {"c": "duo", "amb": "flur", "wer": [["junge", 1180, "m"]], "h": "m", "a": 0.8}],
 ["Denn wer so ein Video hat, kennt den Ort, die Uhrzeit und die Richtung. In Ländern im Krieg ist das Posten von Truppen und Einschlägen deshalb verboten.", {"c": "lista", "tt": "DEIN VIDEO VERRÄT", "it": ["-Den Ort", "-Die Uhrzeit", "-Die Richtung"], "q": [0.25, 0.33, 0.42], "h": "m"}],
 ["Er wird ganz blass. Er wollte nur zeigen, was hier los ist.", {"c": "duo", "amb": "flur", "wer": [["junge", 1180, "p", 0, 1]], "h": "p"}],
 ["Auch das Navi spinnt. Es sagt, unser Haus steht mitten in der Ostsee. Das Satellitensignal wird gestört. Ich suche im Keller den alten Autoatlas.", {"c": "obj", "o": "navi", "h": "p"}],
 ["Und eine Nachricht kommt durch. Von Jonas. Genau vier Wörter. Mir geht es gut.", {"c": "obj", "o": "handy", "val": "Mir geht es gut.", "h": "s"}],
 ["Ich lese sie Emmi siebenmal vor.", {"c": "duo", "amb": "flur", "n": 1, "wer": [["kind", 1180, "s", 0.6]], "h": "s"}],
])

b("arm", "Tag 4: Vier Minuten", [
 ["Am Nachmittag fällt wieder etwas, näher diesmal. Ohne Sirene. Auf der Treppe liegt Frau Kaya aus dem dritten Stock. Ihr Arm blutet. Nicht ein bisschen.", {"c": "duo", "amb": "flur:staub", "wer": [["frau", 1180, "m", 0.4]], "h": "m", "sfx": [[1686, 0.1, -5], [2945, 0.35, -14]]}],
 ["Es ist hellrot und es kommt in Stößen. Dann hat man keine Viertelstunde. Man hat ein paar Minuten.", {"c": "ben", "h": "m", "m": 1, "amb": "flur:staub"}],
 ["Drücken. Mit allem, was da ist. Ein sauberes Geschirrtuch direkt auf die Wunde und mein ganzes Gewicht darauf.", {"c": "duo", "amb": "flur:staub", "wer": [["frau", 1080, "m", 0.4]], "x": 760, "h": "m", "g": 0.9, "t": "DRÜCKEN", "tc": "r"}],
 ["Es reicht nicht. Also ein Gürtel um den Oberarm. Oberhalb der Wunde, so fest, bis es aufhört. Und dann nicht mehr lockern.", {"c": "lista", "tt": "STARKE BLUTUNG", "it": ["1. Fest drücken", "2. Arm abbinden", "3. Uhrzeit notieren"], "q": [0.05, 0.3, 0.85], "h": "m"}],
 ["Emmi steht hinter mir. Ich sage ihr, sie soll auf die Uhr schauen und mir die Zeit sagen. Sechzehn Uhr zwölf. Ich schreibe es auf Frau Kayas Stirn.", {"c": "duo", "amb": "flur:staub", "wer": [["kind", 1240, "m", 0.8, 1]], "h": "m", "t": "16:12", "tc": "y"}],
 ["Der Rettungswagen braucht vierzig Minuten. Der Sanitäter sieht die Uhrzeit und nickt. Das hat ihr wahrscheinlich das Leben gerettet. Vielleicht sogar den Arm.", {"c": "duo", "amb": "strasse:asche", "wer": [["helfer", 1200, "n", 0.6]], "h": "s"}],
 ["Emmi sagt: Ich habe die Uhr gemacht. Ja. Hast du.", {"c": "duo", "amb": "flur", "wer": [["kind", 1160, "s", 0.3, 1]], "h": "s"}],
], tenso=1)

b("kochen", "Tag 5: Suppe für vierzehn", [
 ["Tag fünf. In jeder Wohnung liegt etwas, das bald schlecht wird. Und in keiner Wohnung funktioniert der Herd.", {"c": "obj", "o": "truhe", "h": "p", "d": 5}],
 ["Also stellen wir im Hof zwei Campingkocher auf. Draußen, nie im Keller. Offene Flamme im Keller heißt: kein Sauerstoff und ein Gas, das man nicht riecht.", {"c": "obj", "o": "grill", "glut": 1, "h": "m", "amb": "strasse:tag", "t": "NUR DRAUSSEN", "tc": "r"}],
 ["Jeder bringt, was er hat. Frau Kayas Tochter bringt Linsen. Der Student bringt sechs Dosen Mais und sonst gar nichts. Herr Brandt bringt einen Braten, den er für seinen Geburtstag eingefroren hatte.", {"c": "duo", "amb": "strasse:tag", "menge": 9, "mh": "s", "wer": [["opa", 1160, "s", 0.6]], "h": "s"}],
 ["Er wird heute neunundsiebzig. Das erfahren wir erst, als der Braten schon im Topf ist.", {"c": "duo", "amb": "strasse:tag", "wer": [["opa", 1160, "s"]], "h": "p"}],
 ["Vierzehn Leute singen. Ganz leise, weil keiner weiß, ob man das gerade darf.", {"c": "duo", "amb": "strasse:abend", "menge": 10, "mh": "s", "wer": [["kind", 1160, "s", 1, 1]], "h": "s"}],
 ["Ich glaube, ich habe an diesem Nachmittag verstanden, warum manche Häuser so etwas überstehen. Es sind nicht die mit den dicksten Wänden. Es sind die, in denen man sich kennt.", {"c": "ben", "h": "n", "amb": "strasse:abend"}],
])

b("luege", "Tag 5: Die Nachricht", [
 ["Am selben Abend, zwanzig Uhr. Und jetzt kommt das, wovor ich am Anfang gewarnt habe.", {"c": "ben", "h": "m", "n": 1}],
 ["In der Hausgruppe erscheint eine Nachricht. Mit Adler, mit Aktenzeichen. Evakuierung. Alle Bewohner bis zweiundzwanzig Uhr zum Güterbahnhof. Letzter Zug nach Westen.", {"c": "obj", "o": "warn", "n": 1, "h": "m", "w1": "EVAKUIERUNG", "w2": "Güterbahnhof, 22 Uhr"}],
 ["Nach Westen. Da wohnt Emmis Oma. Ich habe den Rucksack schon auf dem Rücken. Im Treppenhaus rennen sie. Koffer, Katzen, Kinderwagen.", {"c": "duo", "amb": "flur", "menge": 8, "mh": "m", "lauf": 1, "wer": [["kind", 1160, "m", 0, 1]], "h": "m"}],
 ["Und dann sagt Emmi etwas. Sie sagt: Aber das Radio hat gar nichts gesagt.", {"c": "duo", "amb": "flur", "wer": [["kind", 1160, "p", 0.5, 1]], "h": "p"}],
 ["Ich bleibe auf der Treppe stehen.", {"c": "ben", "h": "p", "amb": "flur", "ol": 0.8}],
 ["Drei Fragen. Wer schreibt das? Steht es auch woanders? Und will es, dass ich mich beeile, statt nachzudenken?", {"c": "lista", "tt": "ECHT ODER FALSCH?", "it": ["Wer schreibt das?", "Steht es woanders?", "Macht es nur Druck?"], "q": [0.12, 0.3, 0.55], "h": "p"}],
 ["Absender: eine unbekannte Nummer. In der Warn-App: nichts. Im Radio: nichts. Nur in unserer Hausgruppe. Und in hundert anderen.", {"c": "lista", "tt": "GEPRÜFT", "it": ["-Nummer unbekannt", "-Warn-App: nichts", "-Radio: nichts"], "q": [0.05, 0.35, 0.55], "h": "m"}],
 ["Ich rufe ins Treppenhaus, so laut ich kann: Das ist falsch! Runter in den Keller! Die Hälfte hört auf mich. Die andere Hälfte sitzt schon im Auto.", {"c": "duo", "amb": "flur", "menge": 6, "mh": "m", "h": "m", "g": 1, "lauf": 0}],
 ["Um zweiundzwanzig Uhr sieben hören wir den Einschlag. Aus der Richtung vom Güterbahnhof.", {"c": "sky", "ceu": "rot", "feuer": 1, "rauch": 1, "rx": 1200, "sfx": [[1686, 0.45, -2], [1278, 0.5, -6]]}],
 ["Keiner im Keller sagt etwas. Herr Brandt legt die Uno-Karten weg.", {"c": "duo", "amb": "keller:dunkel", "n": 1, "menge": 5, "mh": "p", "wer": [["opa", 1180, "p"]], "h": "p"}],
], tenso=1)

b("morgen", "Tag 6: Wer zurückkommt", [
 ["Tag sechs. Um fünf Uhr früh klopft es. Es ist der Student. Er ist zu Fuß, er ist grau vor Staub, und er trägt das Kind einer fremden Frau auf dem Arm.", {"c": "duo", "amb": "flur:staub", "wer": [["junge", 1140, "p", 0.3, 1], ["kind", 1420, "p"]], "h": "m", "d": 6}],
 ["Die Straße zum Bahnhof war so voll, dass sie gar nicht bis dorthin gekommen sind. Der Stau hat ihnen das Leben gerettet.", {"c": "bahn", "trocken": 1, "t": "STAU", "tc": "y"}],
 ["Nicht alle hatten so viel Glück. Mehr möchte ich dazu nicht erzählen.", {"c": "escuro", "h": "p", "n": 2}],
 ["An diesem Tag hängen wir im Hausflur eine Tafel auf. Nur drei Spalten. Was wissen wir? Woher? Wann gehört?", {"c": "lousa", "it": ["Was?", "Woher?", "Wann?"], "q": [0.55, 0.75, 0.88], "mex": 1, "h": "p"}],
 ["Wer etwas gehört hat, schreibt es hin. Wer keine Quelle hat, schreibt: keine Quelle. Seitdem rennt bei uns keiner mehr los.", {"c": "duo", "amb": "flur", "wer": [["opa", 1140, "n", 0.8, 1], ["junge", 1420, "n"]], "h": "p"}],
])

b("kind", "Tag 6: Das fremde Kind", [
 ["Der Junge auf dem Arm ist ungefähr drei. Er sagt kein Wort. In dem Gedränge hat er die Hand von seiner Mutter verloren.", {"c": "duo", "amb": "flur", "wer": [["kind", 1120, "p"], ["junge", 1420, "p"]], "h": "p"}],
 ["Er hat keinen Zettel. Keine Kapsel. Keinen Namen. Und wir haben kein Netz.", {"c": "obj", "o": "handy", "sem": 1, "val": "Kein Netz", "h": "m"}],
 ["Emmi setzt sich neben ihn und zeigt ihm ihre Kapsel. Dann gibt sie ihm den Hasen. Den Hasen hat bisher nicht einmal ich halten dürfen.", {"c": "duo", "amb": "flur", "wer": [["kind", 1160, "s", 0.7]], "h": "s"}],
 ["Herr Brandt geht zur Feuerwehr und meldet ihn dort. Feuerwehr, Rotes Kreuz, Rathaus. An solchen Stellen laufen die Listen zusammen. Wir hängen auch ein Schild an unsere Haustür.", {"c": "lista", "tt": "KIND GEFUNDEN?", "it": ["+Feuerwehr", "+Rotes Kreuz", "+Schild an die Tür"], "q": [0.1, 0.4, 0.8], "h": "p"}],
 ["Um siebzehn Uhr steht eine Frau vor dem Schild. Sie liest es zweimal. Dann schreit sie einen Namen. Er heißt Milo.", {"c": "duo", "amb": "strasse:tag", "wer": [["frau", 1180, "m", 0.9]], "h": "s"}],
 ["Am Abend schreibe ich noch dreizehn Zettel. Für jeden im Haus einen. Auch für Herrn Brandt. Auch für mich.", {"c": "obj", "o": "zettel", "voll": 1, "h": "p", "a": 0.8}],
])

b("schlaf", "Tag 6: Der leise Gegner", [
 ["Ich habe in sechs Nächten vielleicht zwanzig Stunden geschlafen. Und ich merke, wie ich dümmer werde. Heute habe ich Salz in den Tee getan.", {"c": "ben", "h": "p", "n": 1, "m": 1}],
 ["Wer zu wenig schläft, macht Fehler. Und hier kosten Fehler mehr als sonst. Also teilen wir Wachen ein. Einer hört Radio, die anderen schlafen. Immer zwei Stunden.", {"c": "lista", "tt": "NACHTWACHE", "it": ["22–0 Uhr|Brandt", "0–2 Uhr|Ben", "2–4 Uhr|Student"], "q": [0.5, 0.65, 0.8], "h": "p"}],
 ["Auch Nachrichten gibt es nur noch zweimal am Tag. Morgens und abends, zehn Minuten. Mehr hilft keinem, es macht nur Angst. Vor allem einem Kind.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "p"}],
 ["Emmi fragt beim Einschlafen, ob wir sterben. Ich sage nicht: Nein, natürlich nicht. Sie würde es merken.", {"c": "duo", "amb": "flur", "n": 1, "wer": [["kind", 1160, "p", 0, 1]], "h": "p"}],
 ["Ich sage: Ich weiß nicht, was morgen ist. Aber ich weiß, was wir machen, wenn es laut wird. Und du weißt es auch.", {"c": "duo", "amb": "flur", "n": 1, "wer": [["kind", 1160, "s", 0.2]], "h": "s"}],
 ["Dreiundvierzig Stufen, sagt sie. Und dann schläft sie.", {"c": "duo", "amb": "flur", "n": 1, "wer": [["kind", 1160, "s"]], "h": "s"}],
])

b("frage", "Tag 7: Eine Frage an dich", [
 ["Tag sieben. Um sechs Uhr früh sagt das Radio: Ab heute fahren Züge nach Westen. Für Kinder mit einer Begleitperson. Diesmal sagt es auch die Warn-App. Und die Gemeinde.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "p", "d": 7}],
 ["Aber von Jonas habe ich seit drei Tagen nichts gehört. Er denkt, seine Tochter ist hier. Was machst du? Fahren oder bleiben? Schreib es unten hin.", {"c": "pergunta", "h": "p"}],
], tenso=1)

b("zug", "Tag 7: Der Zug", [
 ["Ich habe ihm versprochen, auf sie aufzupassen. Nicht auf die Wohnung. Also fahren wir.", {"c": "duo", "amb": "strasse:tag", "wer": [["kind", 1140, "n", 0, 1]], "lauf": 1, "h": "n"}],
 ["An die Wohnungstür klebe ich einen Zettel. Emmi und Ben. Bei Oma. Abgefahren Sonntag, neun Uhr. Herr Brandt weiß Bescheid.", {"c": "obj", "o": "zettel", "voll": 2, "h": "p", "amb": "flur"}],
 ["Der Zug hat zehn Stunden Verspätung und keine Heizung. Es ist der schönste Zug, den ich je gesehen habe.", {"c": "duo", "amb": "ubahn", "menge": 9, "mh": "p", "wer": [["kind", 1160, "s", 0.8, 1]], "h": "s"}],
 ["Kurz nach Mitternacht steht eine kleine Frau mit runder Brille auf einem kleinen Bahnsteig. Emmi rennt los, bevor der Zug richtig steht.", {"c": "duo", "amb": "ubahn", "wer": [["oma", 1300, "s", 0.9], ["kind", 1080, "s", 1, 1]], "h": "s"}],
 ["Und in ihrer Küche liegt neben dem Telefon ein Zettel. Jonas hat angerufen. Dreimal. Er liegt im Lazarett. Sein Bein ist gebrochen. Er lebt.", {"c": "obj", "o": "zettel", "voll": 3, "h": "s", "amb": "wohn:nacht"}],
 ["Er hat nur eine Frage gestellt, sagt die Oma. Hat sie ihre Gummistiefel dabei?", {"c": "duo", "amb": "wohn:nacht", "wer": [["oma", 1120, "s", 0.3], ["kind", 1400, "s"]], "h": "s"}],
])

b("ende", "Was ich daraus mitnehme", [
 ["Diese Geschichte ist erfunden. Und ich hoffe, sie bleibt es. Aber vier Dinge daraus helfen auch bei Stromausfall, Hochwasser oder Feuer.", {"c": "ben", "h": "n", "amb": "wohn:tag"}],
 ["Ein Vorrat, den man in Ruhe gekauft hat. Eine Mappe mit Papieren. Ein Radio ohne Steckdose. Und die Regel: erst prüfen, dann rennen.", {"c": "lista", "tt": "VIER DINGE", "it": ["+Vorrat in Ruhe", "+Mappe mit Papieren", "+Radio ohne Strom", "+Erst prüfen"], "q": [0.05, 0.3, 0.5, 0.75], "h": "s"}],
 ["Und wenn du wissen willst, was in den ersten vierundzwanzig Stunden nach einer Atombombe passiert: Das Video ist hier. Abonnier den Kanal. Und zähl heute mal die Stufen bis in deinen Keller.", {"c": "fim", "sem": 1, "tt": "43 STUFEN"}],
])

e.fim(titulo="Krieg in Deutschland: Meine ersten 7 Tage", mus_calma=[588, 188, 607], mus_tensa=[612, 565])
