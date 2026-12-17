# Ben überlebt · ep11 "Atombombe trifft Berlin: Ich bin 12 km entfernt" (18/12/2026)
# Espinha: contagem de 35 s -> minuto a minuto -> hora 24. Gancho pago no minuto 9 (carro) e no fim (mensagem da irmã).
# Números do exemplo: ~100 kt; 1 kt = 7 kPa a 2,1 km (SSK 2024) x 100^(1/3) = 9,7 km; a 12 km ≈ 5 kPa = 500 kg/m².
# Som 340 m/s -> 12 km ≈ 35 s. Fallout 40 km/h (mediana SSK) -> 12 km = 18 min. Dose lá fora 1.000 mSv/h na hora 1, lei t^-1,2.
# 0,5 h a 24 h ao ar livre ≈ 3.100 mSv; metrô com fator 100 ≈ 30 mSv.
from base import Ep
e = Ep(11, "v11", placa="SEKUNDE"); b = e.bloco

b("gancho", "Der Blitz", [
 ["Eine Atombombe trifft Berlin. Und ich stehe zwölf Kilometer entfernt in meiner Küche.", {"c": "sky", "ceu": "tag", "blitz": 1, "pilz": 0, "d": 0, "amb": "wohn:tag"}],
 ["Alles ist weiß. Die Wand, der Tisch, meine Hände. Und es ist völlig still.", {"c": "ben", "h": "m", "m": 1, "w": 1}],
 ["Diese Stille ist das Gefährlichste an der ganzen Sache. Denn die Druckwelle ist schon unterwegs. Ich höre sie nur noch nicht.", {"c": "karte", "s0": 2, "s1": 9, "d": 5}],
 ["Ich habe ungefähr fünfunddreißig Sekunden. Und mein ganzer Körper will genau das Falsche tun.", {"c": "ben", "h": "m", "g": 0.7, "d": 9}],
 ["Er will ans Fenster.", {"c": "sky", "ceu": "abend", "pilz": 90, "b": 1, "h": "m", "d": 11}],
 ["Ich nehme dich mit durch die ersten vierundzwanzig Stunden. Mit echten Zahlen. Und mit einem Fehler in Minute neun, der mich umgebracht hätte.", {"c": "sky", "ceu": "rot", "pilz": 260, "feuer": 1, "d": 13}],
], tenso=1)

b("fenster", "Sekunde 14: Weg vom Fenster", [
 ["Sekunde vierzehn. Draußen rennen Leute auf die Balkone. Sie halten ihre Handys hoch.", {"c": "sky", "ceu": "abend", "pilz": 200, "b": 1, "h": "p", "d": 14}],
 ["Zweitausenddreizehn ist über der russischen Stadt Tscheljabinsk ein Meteor explodiert. Auch da kam zuerst das Licht, und lange danach der Druck.", {"c": "sky", "ceu": "schnee", "meteor": 1, "t": "2013", "tc": "y", "sfx": [[1168, 0.05, -8], [1278, 0.75, -8]]}],
 ["Rund tausendfünfhundert Menschen wurden verletzt. Die meisten durch Glas. Sie standen am Fenster und wollten sehen, was so hell war.", {"c": "bruch", "q": 0.45, "est": "tag", "h": "m"}],
 ["Licht braucht für zwölf Kilometer praktisch keine Zeit. Der Schall schafft ungefähr einen Kilometer in drei Sekunden.", {"c": "karte", "s0": 14, "s1": 20, "d": 19}],
 ["Zwölf mal drei. Das ist meine ganze Rechnung. Und das ist alles, was ich habe.", {"c": "lousa", "it": ["1 km = 3 Sekunden", "12 km × 3", "≈ 35 Sekunden"], "q": [0.02, 0.2, 0.4], "mex": 1, "h": "m", "d": 22}],
 ["Merk dir das für jeden Blitz, den du nicht erklären kannst: erst weg vom Glas. Dann staunen.", {"c": "ben", "h": "m", "a": 0.9, "d": 25}],
])

b("welle", "Sekunde 26: Zwei Wände", [
 ["Sekunde sechsundzwanzig. Ich renne in den Flur. Kein Fenster, und zwei Wände zwischen mir und draußen.", {"c": "ben", "h": "m", "amb": "flur", "g": 0.8, "d": 26}],
 ["Zwei Wände, das ist die Faustregel vom Bundesamt für Bevölkerungsschutz. Die erste fängt den Druck. Die zweite fängt die Splitter.", {"c": "lista", "tt": "2 WÄNDE", "it": ["1. Wand|Druck", "2. Wand|Splitter"], "q": [0.45, 0.72], "h": "p", "d": 29}],
 ["Ich lege mich flach auf den Boden. Gesicht nach unten. Hände über den Nacken. Mund leicht auf.", {"c": "bruch", "flur": 1, "lieg": 1, "q": 1.4, "d": 32}],
 ["Dreiunddreißig. Vierunddreißig.", {"c": "karte", "s0": 33, "s1": 35, "d": 34}],
 ["Dann kommt sie.", {"c": "bruch", "lieg": 1, "flur": 1, "q": 0.5, "x": 1150, "d": 35}],
 ["Es ist kein Knall wie im Film. Es ist ein Schlag. Das ganze Haus springt. Und alle Fenster kommen gleichzeitig herein.", {"c": "bruch", "q": 0.3, "est": "abend", "x": 1500, "h": "m", "d": 36}],
 ["Danach: Autoalarme. Hunde. Und das Geräusch von Glas, das immer noch fällt.", {"c": "ben", "h": "m", "amb": "flur:staub", "n": 1, "m": 1, "d": 45}],
], tenso=1)

b("druck", "Minute 1: Was gerade passiert ist", [
 ["Minute eins. Ich lebe. Und jetzt verstehe ich erst, was dieser Schlag war.", {"c": "ben", "h": "p", "amb": "flur:staub", "rot": "MINUTE", "d": 1}],
 ["Für mein Beispiel rechne ich mit einer Bombe von etwa hundert Kilotonnen. In zwölf Kilometern bleibt davon ein Druck von ungefähr fünf Kilopascal.", {"c": "obj", "o": "zahl", "val": "5 kPa", "sub": "IN 12 KM", "h": "p"}],
 ["Klingt nach nichts. Dein Autoreifen hat das Fünfzigfache.", {"c": "ben", "h": "c"}],
 ["Aber fünf Kilopascal sind fünfhundert Kilogramm. Auf jeden einzelnen Quadratmeter. Auf einen Schlag.", {"c": "lousa", "it": ["5 kPa", "= 500 kg", "pro Quadratmeter"], "q": [0.02, 0.25, 0.5], "mex": 1, "h": "m"}],
 ["Eine Hauswand hält das aus. Ein Mensch auch. Eine normale Fensterscheibe nicht.", {"c": "lista", "tt": "5 KILOPASCAL", "it": ["+Hauswand", "+Mensch", "-Fensterscheibe"], "q": [0.05, 0.4, 0.65], "h": "p"}],
 ["Deshalb sterben in dieser Entfernung die wenigsten durch die Bombe selbst. Sie werden durch ihr eigenes Wohnzimmer verletzt.", {"c": "bruch", "q": 0.0, "est": "bruch", "h": "m", "x": 1300}],
 ["In meiner Küche steckt eine Scherbe in der Schranktür. Auf Kopfhöhe. Genau da, wo ich vor einer Minute stand.", {"c": "ben", "h": "m", "amb": "wohn:bruch", "a": 0.9}],
])

b("hitze", "Minute 2: Bin ich verbrannt?", [
 ["Minute zwei. Meine Augen flimmern noch. In der Mitte von allem, was ich ansehe, schwimmt ein dunkler Fleck.", {"c": "ben", "h": "p", "d": 2, "ol": 0.5}],
 ["Das ist Blendung. Am Tag geht sie meistens nach Sekunden bis Minuten weg. Nachts dauert sie länger, weil die Pupillen weit offen sind.", {"c": "lista", "tt": "GEBLENDET", "it": ["Am Tag|kurz", "In der Nacht|länger"], "q": [0.2, 0.55], "h": "n"}],
 ["Ich taste mein Gesicht ab. Die linke Seite ist warm, wie nach einem Tag am See. Mehr nicht.", {"c": "ben", "h": "p", "m": 1}],
 ["Der Hitzeblitz wird mit der Entfernung schnell schwächer. In zwölf Kilometern, hinter einer Scheibe, ist er für mich nur noch ein Schreck.", {"c": "karte", "s0": 35, "s1": 35, "semr": 1, "t": "HITZE: HIER NUR NOCH SCHWACH"}],
 ["Weiter drinnen in der Stadt ist das anders. Da brennt es gerade an hundert Stellen gleichzeitig.", {"c": "sky", "ceu": "rot", "pilz": 500, "feuer": 1, "rauch": 1}],
 ["Und irgendwo dort, vier Kilometer vom Zentrum, arbeitet meine Schwester Lena.", {"c": "ben", "h": "m", "n": 1}],
])

b("nachbarin", "Minute 3: Frau Lindner", [
 ["Minute drei. Jemand ruft im Treppenhaus. Es ist Frau Lindner von gegenüber. Vierundsiebzig, Klavierlehrerin.", {"c": "duo", "wer": [["oma", 1240, "m"]], "h": "p", "amb": "flur:staub", "d": 3, "g": 0.4}],
 ["Sie stand am Fenster. Natürlich stand sie am Fenster. Wer macht das nicht.", {"c": "duo", "wer": [["oma", 1240, "p"]], "h": "p"}],
 ["In ihrem Unterarm steckt ein Stück Glas, so lang wie mein Daumen. Es blutet. Und sie greift schon danach, um es herauszuziehen.", {"c": "duo", "wer": [["oma", 1180, "m", 0.35]], "h": "m", "t": "GLAS", "tc": "r"}],
 ["Halt. Nicht ziehen.", {"c": "duo", "wer": [["oma", 1180, "m", 0.35]], "h": "m", "a": 1, "g": 0.8}],
 ["Was in der Wunde steckt, bleibt drin. Das Glas hält die Blutung gerade selbst zu. Wer zieht, macht den Korken aus der Flasche.", {"c": "lista", "tt": "GLAS IN DER WUNDE", "it": ["-Herausziehen", "+Rundherum polstern", "+Fest verbinden"], "q": [0.05, 0.4, 0.65], "h": "p"}],
 ["Ich rolle zwei Geschirrtücher zusammen, lege eins links und eins rechts neben die Scherbe, und wickle ein drittes fest darum.", {"c": "obj", "o": "saco", "st": "TÜCHER", "h": "n"}],
 ["Es hört auf zu tropfen. Sie sieht mich an und sagt: Ich habe nur kurz gucken wollen.", {"c": "duo", "wer": [["omav", 1180, "p", 0.2]], "h": "p", "g": 0.3}],
])

b("haus", "Minute 6: Das Haus kann noch töten", [
 ["Minute sechs. Das Schlimmste ist vorbei, denkt man jetzt. Aber das Haus, in dem wir stehen, ist gerade geschüttelt worden wie eine Schneekugel.", {"c": "ben", "h": "c", "d": 6}],
 ["Drei Dinge prüfe ich in dieser Reihenfolge. Gas. Strom. Feuer.", {"c": "lista", "tt": "SOFORT PRÜFEN", "it": ["1. Gas", "2. Strom", "3. Feuer"], "q": [0.45, 0.65, 0.85], "h": "p"}],
 ["In meiner Wohnung riecht es nach Staub, nicht nach Gas. Ich drehe den Hahn am Herd trotzdem zu.", {"c": "ben", "h": "p", "amb": "wohn:bruch", "a": 0.6}],
 ["Das Licht ist schon aus. Ich lege trotzdem die Sicherungen um. Wenn der Strom plötzlich zurückkommt und irgendwo ein Kabel hängt, brennt es.", {"c": "escuro", "k": 1, "h": "p"}],
 ["Kein Feuer im Treppenhaus. Noch nicht.", {"c": "ben", "h": "p", "amb": "flur:staub", "ol": -0.6}],
 ["Dann schaue ich aufs Handy. Es geht noch. Aber oben steht: kein Netz.", {"c": "obj", "o": "handy", "val": "64 %", "sem": 1, "h": "m"}],
 ["Das liegt nicht unbedingt am Blitz. Millionen Menschen rufen gerade gleichzeitig an. Das hält kein Netz aus.", {"c": "ben", "h": "c"}],
 ["Ich tippe eine kurze Nachricht an Lena. Wo bist du? Ich drücke auf Senden. Sie hängt.", {"c": "obj", "o": "handy", "val": "LENA?", "sem": 1, "h": "p"}],
])

b("auto", "Minute 9: Der Fehler", [
 ["Minute neun. Und jetzt kommt er. Der Fehler.", {"c": "ben", "h": "m", "n": 1, "d": 9}],
 ["Mein Autoschlüssel liegt auf der Kommode. Lena ist acht Kilometer weit weg. Normalerweise sind das zwanzig Minuten.", {"c": "ben", "h": "p", "a": 0.8, "amb": "flur"}],
 ["Ich habe den Schlüssel schon in der Hand. Ich bin schon auf der Treppe.", {"c": "escuro", "k": 1, "h": "m"}],
 ["Frau Lindner sagt nur einen Satz. Und der rettet mir das Leben: Junge, und wenn der Staub kommt, sitzt du im Stau.", {"c": "duo", "wer": [["omav", 1200, "c", 0.7, 1]], "h": "p"}],
 ["Der Staub. Den hatte ich vergessen.", {"c": "ben", "h": "m"}],
 ["Wenn so eine Bombe nahe am Boden explodiert, reißt sie Tausende Tonnen Erde mit hoch. Die kommt wieder herunter. Als Sand, der strahlt.", {"c": "sky", "ceu": "asche", "pilz": 700, "rauch": 1}],
 ["Dieser Sand reist mit dem Wind. Die Strahlenschutzkommission rechnet im Mittel mit etwa vierzig Kilometern pro Stunde.", {"c": "obj", "o": "zahl", "val": "40 km/h", "sub": "SO SCHNELL KOMMT DER STAUB", "h": "p"}],
 ["Zwölf Kilometer, geteilt durch vierzig. Das sind achtzehn Minuten. Und neun davon sind schon weg.", {"c": "lousa", "it": ["12 km : 40 km/h", "= 18 Minuten", "Noch 9!"], "q": [0.02, 0.4, 0.75], "mex": 1, "h": "m"}],
 ["Im Auto hätte ich Blech um mich herum. Blech hält von dieser Strahlung fast nichts ab. Ich hätte Lena nicht gefunden. Und mich hätte auch keiner gefunden.", {"c": "auto", "h": "m", "sn": 0, "li": 0.8}],
 ["Ich lege den Schlüssel zurück. Das ist das Schwerste, was ich an diesem Tag tue.", {"c": "ben", "h": "p", "amb": "flur", "n": 1}],
], tenso=1)

b("boden", "Luft oder Boden?", [
 ["Eine Sache muss ich hier ehrlich sagen. Ob überhaupt so viel Staub kommt, weiß in diesem Moment niemand.", {"c": "ben", "h": "c", "amb": "flur"}],
 ["Explodiert die Bombe hoch in der Luft, berührt der Feuerball den Boden nicht. Dann gibt es viel Druck, aber in der Nähe nur wenig Staub.", {"c": "sky", "ceu": "abend", "pilz": 120, "t": "IN DER LUFT", "tc": "b"}],
 ["Explodiert sie am Boden, ist es umgekehrt. Weniger Druck in der Ferne, aber tonnenweise strahlender Sand.", {"c": "sky", "ceu": "asche", "pilz": 800, "rauch": 1, "t": "AM BODEN", "tc": "r"}],
 ["Von meinem Flur aus kann ich das nicht unterscheiden. Und genau deshalb tue ich so, als käme der Staub.", {"c": "ben", "h": "p"}],
 ["Wenn ich mich irre, habe ich einen Tag im Keller gesessen. Wenn ich mich andersherum irre, habe ich gar keine Tage mehr.", {"c": "lista", "tt": "WENN ICH MICH IRRE", "it": ["Drinnen|1 Tag weg", "Draußen|Leben weg"], "q": [0.2, 0.65], "h": "p"}],
])

b("keller", "Minute 10: Der Keller", [
 ["Minute zehn. Wir müssen nach unten. Ich nehme mit, was in zwei Minuten in einen Rucksack passt.", {"c": "ben", "h": "p", "d": 10, "amb": "wohn:bruch"}],
 ["Wasser. Das Kurbelradio. Medikamente. Eine Taschenlampe. Warme Sachen. Und die Tabletten von Frau Lindner, gegen den Blutdruck.", {"c": "lista", "tt": "2 MINUTEN", "it": ["+Wasser", "+Radio, Lampe", "+Medikamente", "+Warme Sachen"], "q": [0.02, 0.15, 0.35, 0.65], "h": "n"}],
 ["Minute zwölf. Wir sind an der Kellertür. Ich mache sie auf. Und ich rieche es sofort.", {"c": "escuro", "k": 1, "h": "m", "d": 12, "amb": ""}],
 ["Faule Eier. Gas.", {"c": "ben", "h": "m", "n": 2, "amb": ""}],
 ["Der Stoß hat unten eine Leitung abgerissen. Ein Funke, und das Haus ist weg. Ich fasse keinen Lichtschalter an. Ich mache die Tür wieder zu.", {"c": "lista", "tt": "GASGERUCH", "it": ["-Licht anmachen", "-Klingeln", "+Raus aus dem Haus"], "q": [0.35, 0.55, 0.8], "h": "m"}],
 ["Minute dreizehn. Wir klopfen an jede Tür. Klopfen, nicht klingeln. Auch eine Klingel macht Funken.", {"c": "duo", "wer": [["mann", 1180, "m"], ["frau", 1480, "m"]], "h": "m", "amb": "flur:staub", "a": 0.9, "d": 13}],
 ["Aus dem zweiten Stock kommen noch vier Leute. Jetzt sind wir zu sechst. Und wir haben keinen Keller mehr.", {"c": "duo", "wer": [["omav", 900, "p"], ["mann", 1170, "p"], ["frau", 1420, "m"], ["kind", 1650, "m"]], "x": 420, "h": "p", "g": 0.5}],
], tenso=1)

b("rennen", "Minute 14: Vierhundert Meter", [
 ["Minute vierzehn. Vierhundert Meter weiter ist ein U-Bahnhof. Tief unter der Straße, mit einer dicken Decke aus Beton und Erde.", {"c": "ben", "h": "p", "amb": "strasse:rot", "d": 14}],
 ["Vierhundert Meter. Allein schaffe ich das in vier Minuten. Mit Frau Lindner brauche ich vielleicht sechs.", {"c": "lousa", "it": ["Minute 14", "+ 6 Minuten", "= Minute 20"], "q": [0.1, 0.5, 0.75], "mex": 1, "h": "m"}],
 ["Der Staub kommt ungefähr in Minute achtzehn. Das geht nicht auf.", {"c": "ben", "h": "m"}],
 ["Aber hierbleiben geht auch nicht. Oben sind die Fenster offen, unten ist das Gas.", {"c": "sky", "ceu": "asche", "pilz": 800, "rauch": 1, "rx": 200}],
 ["Im Hof steht der Einkaufswagen, über den sich seit Monaten alle beschweren. Frau Lindner sitzt schon drin, bevor ich den Satz zu Ende gesagt habe.", {"c": "duo", "lauf": 1, "x": 560, "h": "s", "amb": "strasse:rot"}],
 ["Wir rennen. Auf der Straße knirscht das Glas. Ich halte allen ein feuchtes Tuch hin. Nase und Mund zu.", {"c": "duo", "lauf": 1, "x": 760, "wer": [["mann", 420, "m", 0.3], ["frau", 1620, "m"]], "h": "m", "sfx": [[535, 0.02, -14, 6]]}],
 ["Minute siebzehn. Der Himmel hinter uns ist braun. Nicht wie Rauch. Wie ein Vorhang.", {"c": "sky", "ceu": "asche", "pilz": 900, "wolke": 0, "rauch": 1, "d": 17}],
 ["Minute achtzehn. Das erste Korn fällt mir auf den Ärmel. Es sieht aus wie Salz.", {"c": "ben", "h": "m", "amb": "strasse:asche", "d": 18, "ol": 0.8}],
 ["Noch achtzig Meter.", {"c": "duo", "lauf": 1, "x": 960, "h": "m", "wer": [["kind", 520, "m"]], "sfx": [[535, 0, -13, 3]]}],
 ["Minute neunzehn. Die Treppe. Vier Hände am Wagen. Und dann sind wir unten.", {"c": "duo", "lauf": 1, "x": 700, "menge": 9, "h": "p", "amb": "ubahn", "d": 19}],
], tenso=1)

b("staub", "Minute 20: Den Staub loswerden", [
 ["Minute zwanzig. Auf dem Bahnsteig sitzen schon vielleicht hundertfünfzig Leute. Und wir bringen gerade den Staub herein.", {"c": "duo", "menge": 10, "wer": [["omav", 1180, "p"]], "h": "p", "d": 20}],
 ["Deshalb bleiben wir am Eingang stehen. Jacken aus. Schuhe aus. Alles in Müllsäcke, zugebunden, oben an die Treppe.", {"c": "obj", "o": "saco", "st": "JACKEN", "h": "n"}],
 ["Allein die äußere Kleidung auszuziehen, entfernt laut der amerikanischen Gesundheitsbehörde bis zu neunzig Prozent des Staubs.", {"c": "obj", "o": "zahl", "val": "90 %", "sub": "NUR DURCH AUSZIEHEN", "h": "s"}],
 ["Dann Hände, Gesicht und Haare abwischen. Feucht, nicht reiben. Und nicht die Augen.", {"c": "lista", "tt": "STAUB RUNTER", "it": ["+Feucht abwischen", "-Kräftig reiben", "-Ausschütteln"], "q": [0.05, 0.45, 0.75], "h": "n"}],
 ["Ein Mann will seine Jacke nicht hergeben. Sein Handy ist drin, seine Fotos. Ich sage ihm: Nimm das Handy, wisch es ab. Die Jacke bleibt oben.", {"c": "duo", "wer": [["mann", 1220, "c", 0.2]], "menge": 8, "h": "c", "g": 0.6, "a": 0.6}],
 ["Er sieht auf die Treppe. Da oben wird es gerade dunkel. Um Viertel nach zwei am Nachmittag. Dann zieht er sie aus.", {"c": "sky", "ceu": "asche", "li": 0}],
])

b("ort", "Stunde 1: Der richtige Platz", [
 ["Stunde eins. Wo man hier unten sitzt, ist nicht egal.", {"c": "ben", "h": "p", "amb": "ubahn", "rot": "STUNDE", "d": 1, "dose": "1.000 mSv/h"}],
 ["In meinem Beispiel liegt die Strahlung draußen jetzt bei tausend Millisievert pro Stunde. Wer da oben eine Stunde steht, wird krank.", {"c": "obj", "o": "zahl", "val": "1.000", "sub": "mSv PRO STUNDE, DRAUSSEN", "h": "m"}],
 ["Gebäude schwächen das ab. Je nach Bauweise auf ein Drittel, oder auf ein Hundertstel. Beton und Erde sind das Beste, was man haben kann.", {"c": "lista", "tt": "WIE VIEL KOMMT DURCH?", "it": ["Leichtes Haus|1/3", "Dicker Keller|1/40", "Tief unten|1/100"], "q": [0.25, 0.45, 0.65], "h": "p"}],
 ["Aber die Treppe ist ein Loch in diesem Schutz. Da oben liegt der Staub und strahlt direkt herunter.", {"c": "ben", "h": "m", "a": 0.9}],
 ["Also rutschen alle. Weg von der Treppe, in die Mitte vom Bahnsteig. Auch wenn es dort enger ist.", {"c": "duo", "menge": 11, "wer": [["omav", 1200, "n"]], "h": "n", "g": 0.8, "a": 0.6}],
 ["Doppelter Abstand zur Treppe heißt ungefähr ein Viertel der Strahlung von dort.", {"c": "lousa", "it": ["Abstand × 2", "= Strahlung : 4", "Abstand × 3: geteilt durch 9"], "q": [0.02, 0.45, 0.75], "mex": 1, "h": "s"}],
 ["Eine junge Frau schreibt die Regel mit Lippenstift an die Fliesen. Mitte ist gut. Treppe ist schlecht. Das versteht jeder.", {"c": "duo", "wer": [["frau", 1180, "s", 1]], "menge": 8, "h": "s", "t": "MITTE GUT", "tc": "r", "tx": 1480, "ty": 330}],
])

b("jod", "Stunde 2: Die Frage nach dem Jod", [
 ["Stunde zwei. Jemand geht durch die Reihen und verkauft Jodtabletten. Zwanzig Euro das Stück.", {"c": "obj", "o": "jod", "h": "c", "d": 2, "dose": "440 mSv/h"}],
 ["Die Leute kaufen. Ich verstehe das. Man will irgendetwas tun.", {"c": "ben", "h": "p"}],
 ["Aber die deutsche Strahlenschutzkommission sagt für genau diesen Fall: keine Jodblockade. Das Jod ist hier nicht das Hauptproblem.", {"c": "obj", "o": "jod", "h": "n", "t": "HILFT HIER NICHT", "tc": "r"}],
 ["Das Problem ist der Staub da oben. Dagegen gibt es keine Tablette. Nur Beton, Abstand und Zeit.", {"c": "lista", "tt": "WAS WIRKLICH HILFT", "it": ["+Beton", "+Abstand", "+Zeit"], "q": [0.55, 0.7, 0.85], "h": "s"}],
 ["Frau Lindner kauft keine. Sie sagt: Junger Mann, für zwanzig Euro habe ich früher eine Stunde Klavier gegeben.", {"c": "duo", "wer": [["omav", 1180, "c", 0.5, 1]], "menge": 8, "h": "s"}],
 ["Zum ersten Mal an diesem Tag lacht jemand.", {"c": "duo", "wer": [["omav", 1180, "s"], ["mann", 1480, "s"]], "menge": 9, "mh": "s", "h": "s"}],
])

b("gitter", "Stunde 4: Am Gitter", [
 ["Stunde vier. Jemand rüttelt oben am Gitter. Ein Mann und ein Junge, vielleicht acht Jahre alt.", {"c": "escuro", "k": 1, "h": "m", "d": 4, "dose": "190 mSv/h"}],
 ["Unten wird es laut. Lasst sie nicht rein, ruft einer. Die strahlen doch. Die bringen uns alle um.", {"c": "duo", "wer": [["nachbar", 1200, "m", 0.9, 1], ["frau", 1480, "m"]], "menge": 9, "h": "m", "g": 0.5}],
 ["Das ist der Moment, in dem Wissen über Leben entscheidet. Denn der Mann irrt sich.", {"c": "ben", "h": "c", "a": 0.8}],
 ["Ein Mensch, der Strahlung abbekommen hat, strahlt selbst nicht. So wie du nach dem Röntgen nicht leuchtest.", {"c": "lista", "tt": "STRAHLT ER SELBST?", "it": ["-Der Mensch", "+Der Staub auf ihm"], "q": [0.35, 0.8], "h": "n"}],
 ["Was strahlt, ist nur der Staub auf seiner Jacke. Und den wird man los. Wir haben das heute schon vierzigmal gemacht.", {"c": "obj", "o": "saco", "st": "JACKEN", "h": "s"}],
 ["Ich gehe die Treppe hoch. Schnell. In meinem Beispiel sind es da oben noch hundertneunzig Millisievert pro Stunde. Eine Minute kostet mich also ungefähr drei.", {"c": "lousa", "it": ["190 mSv pro Stunde", ": 60 Minuten", "≈ 3 mSv"], "q": [0.35, 0.65, 0.85], "mex": 1, "h": "m"}],
 ["Drei Millisievert. Das ist ungefähr so viel, wie man in Deutschland in anderthalb Jahren ganz normal abbekommt. Für zwei Menschenleben ist das ein guter Preis.", {"c": "ben", "h": "p", "n": 1}],
 ["Schloss auf. Jacken weg. Schuhe weg. Der Junge heißt Emil. Er hat seine Schultasche die ganze Zeit nicht losgelassen.", {"c": "duo", "wer": [["mann", 1160, "p"], ["junge", 1460, "p"]], "menge": 8, "h": "s", "g": 0.7}],
], tenso=1)

b("netz", "Stunde 5: Warum nichts mehr geht", [
 ["Stunde fünf. Alle halten ihre Handys in die Luft, als würde das Netz weiter oben hängen.", {"c": "obj", "o": "handy", "val": "48 %", "sem": 1, "h": "c", "d": 5, "dose": "145 mSv/h"}],
 ["So eine Explosion schickt auch einen elektrischen Schlag durch Leitungen. Am Boden reicht der aber nur ein paar Kilometer weit.", {"c": "karte", "s0": 8, "s1": 14, "semr": 1, "t": "NUR WENIGE KM"}],
 ["Was uns hier trifft, ist etwas anderes: Umspannwerke sind ausgefallen, und die Masten laufen nur noch auf Batterie. Nach ein paar Stunden ist Schluss.", {"c": "obj", "o": "bateria", "nv": 0.2, "h": "p"}],
 ["Deshalb: Handy aus. Einmal pro Stunde an, für eine Minute. Und nur Textnachrichten. Die brauchen so wenig Netz, dass sie durch Lücken passen, durch die kein Anruf passt.", {"c": "lista", "tt": "HANDY SPAREN", "it": ["+Ausschalten", "+1 Minute pro Stunde", "+Nur Text"], "q": [0.05, 0.2, 0.45], "h": "n"}],
 ["Meine Nachricht an Lena hängt immer noch. Ich schalte aus. Es fühlt sich an, als würde ich auflegen.", {"c": "ben", "h": "p", "n": 1}],
])

b("regel", "Stunde 7: Die Zahl, die fällt", [
 ["Stunde sieben. Das Kurbelradio rauscht. Dann eine ruhige Stimme: Bleiben Sie, wo Sie sind.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "p", "d": 7, "dose": "100 mSv/h"}],
 ["Keine Minute später stehen die Ersten auf. Sieben Stunden, das reicht doch. Sie haben Kinder zu Hause, einen Hund, eine offene Wohnung.", {"c": "duo", "wer": [["mann", 1120, "p"], ["frau", 1370, "p"], ["nachbar", 1620, "c"]], "menge": 8, "h": "m"}],
 ["Ich erkläre ihnen die einzige Regel, die heute wirklich zählt.", {"c": "ben", "h": "p", "a": 0.7}],
 ["Nach einer Stunde hundert Prozent. Nach sieben Stunden noch etwa zehn. Nach zwei Tagen noch etwa eins.", {"c": "obj", "o": "kurve", "nn": 3, "h": "s"}],
 ["Die Strahlung fällt also von allein. Ganz ohne uns. Das Einzige, was sie dafür braucht, ist Zeit.", {"c": "obj", "o": "relogio", "vel": 6, "h": "s"}],
 ["Aber zehn Prozent von tausend sind immer noch hundert. Wer jetzt zwei Stunden nach Hause läuft, nimmt rund hundertsiebzig Millisievert mit.", {"c": "lousa", "it": ["10 % von 1.000", "= 100 mSv/h", "2 Stunden: ≈ 170"], "q": [0.05, 0.3, 0.7], "mex": 1, "h": "p"}],
 ["Morgen um diese Zeit sind es für denselben Weg ungefähr dreißig. Gleicher Weg. Gleiche Schuhe. Ein Fünftel der Dosis.", {"c": "lista", "tt": "2 STUNDEN NACH HAUSE", "it": ["Jetzt|≈ 170 mSv", "Morgen|≈ 30 mSv"], "q": [0.1, 0.35], "h": "s"}],
 ["Zwei gehen trotzdem. Die anderen setzen sich wieder hin.", {"c": "duo", "menge": 10, "mh": "p", "wer": [["omav", 1200, "p"]], "h": "p", "n": 1}],
])

b("wasser", "Stunde 10: Durst", [
 ["Stunde zehn. Hundertfünfzig Menschen, und die meisten haben nichts dabei. Ich zähle, was da ist.", {"c": "agua", "h": "p", "d": 10}],
 ["Zusammen kommen wir auf etwa sechzig Liter. Das sind keine fünfhundert Milliliter für jeden.", {"c": "lousa", "it": ["60 L : 150", "= 0,4 L pro Person"], "q": [0.1, 0.55], "mex": 1, "h": "m"}],
 ["Für einen Tag ohne Anstrengung kann ein gesunder Erwachsener das aushalten. Angenehm ist es nicht. Kinder, Alte und Kranke trinken zuerst.", {"c": "lista", "tt": "WER TRINKT ZUERST?", "it": ["+Kinder", "+Alte, Kranke", "Danach: alle"], "q": [0.65, 0.75, 0.9], "h": "p"}],
 ["Dann fällt einem Mann im blauen Overall etwas ein. Er putzt hier seit elf Jahren. Hinter der grauen Tür ist ein Wasserhahn.", {"c": "duo", "wer": [["arbeiter", 1200, "s", 0.9]], "menge": 8, "h": "s"}],
 ["Was in den Rohren steht, war schon vor dem Blitz da. Es ist geschützt, unter der Erde, hinter Metall.", {"c": "obj", "o": "gota", "h": "s"}],
 ["Wir füllen Flaschen, bis der Hahn nur noch hustet. Dreiundachtzig Liter. Der wichtigste Mann im ganzen Bahnhof war die ganze Zeit der, den keiner gegrüßt hat.", {"c": "duo", "wer": [["arbeiter", 1200, "s"]], "menge": 10, "mh": "s", "h": "s", "g": 0.6}],
])

b("klo", "Stunde 12: Worüber keiner redet", [
 ["Stunde zwölf. Und jetzt ein Thema, das in keinem Film vorkommt. Hundertfünfzig Menschen müssen auf die Toilette.", {"c": "ben", "h": "c", "d": 12, "dose": "51 mSv/h"}],
 ["Es gibt zwei. Und das Spülwasser ist alle. Nach drei Stunden wäre das hier der gefährlichste Raum im ganzen Bahnhof.", {"c": "obj", "o": "balde", "st": "WC", "h": "p"}],
 ["Durchfall im Schutzraum ist kein peinliches Problem. Wer krank wird, verliert Wasser. Und Wasser ist genau das, was wir nicht haben.", {"c": "lista", "tt": "DIE KETTE", "it": ["Schmutzige Hände", "Durchfall", "-Wasser weg"], "q": [0.1, 0.4, 0.7], "h": "m"}],
 ["Also: Müllbeutel in die Schüssel. Zubinden. Neuer Beutel. Und eine Flasche Wasser nur für die Hände.", {"c": "obj", "o": "saco", "st": "ZUBINDEN", "h": "n"}],
 ["Frau Lindner übernimmt die Aufsicht. Mit verbundenem Arm, vom Einkaufswagen aus. Wer sich nicht die Hände wäscht, darf noch einmal zurück.", {"c": "duo", "wer": [["omav", 1180, "c", 0.9], ["mann", 1500, "p"]], "menge": 8, "h": "s", "g": 0.6}],
])

b("nacht", "Stunde 14: Die Nacht", [
 ["Stunde vierzehn. Die Notbeleuchtung geht aus. Eine nach der anderen.", {"c": "escuro", "k": 1, "h": "m", "d": 14, "dose": "42 mSv/h"}],
 ["Ein Kind fragt laut, was alle denken: Ist mir schlecht, weil ich Angst habe, oder weil ich strahle?", {"c": "duo", "wer": [["kind", 1200, "m", 0, 1]], "menge": 8, "h": "p", "n": 1}],
 ["Die ehrliche Antwort: Wer in den ersten Stunden eine hohe Dosis bekommt, muss sich meistens übergeben. Immer wieder. Nicht nur ein flaues Gefühl.", {"c": "ben", "h": "p", "n": 1}],
 ["Das Mädchen hat seit heute Morgen nichts gegessen. Ich gebe ihr meinen Müsliriegel. Nach zehn Minuten ist ihr nicht mehr schlecht.", {"c": "duo", "wer": [["kind", 1180, "s", 0.3]], "menge": 8, "h": "s", "a": 0.5, "n": 1}],
 ["Dann fängt Frau Lindner an zu summen. Leise. Irgendetwas von Schubert. Ihre gesunde Hand spielt dazu auf dem Einkaufswagen.", {"c": "duo", "wer": [["omav", 1180, "s", 0.4]], "menge": 10, "mh": "s", "h": "s", "n": 1}],
 ["Es wird still. Hundertfünfzig Fremde liegen im Dunkeln und hören einem Klavier zu, das es nicht gibt.", {"c": "cama", "n": 2, "de": 1, "h": "s"}],
])

b("frage", "Stunde 18: Was hättest du getan?", [
 ["Stunde achtzehn. Ich denke an den Autoschlüssel auf der Kommode. Und ich will etwas von dir wissen.", {"c": "ben", "h": "p", "d": 18, "n": 1, "dose": "31 mSv/h"}],
 ["Deine Schwester ist acht Kilometer weit weg. Du hast neun Minuten. Fährst du los, ja oder nein?", {"c": "pergunta", "h": "p"}],
 ["Schreib es mir ehrlich unten hin. Ich glaube, die meisten von uns wären gefahren.", {"c": "pergunta", "h": "p"}],
])

b("geruecht", "Stunde 20: Das Gerücht", [
 ["Stunde zwanzig. Ein Satz geht durch den Bahnhof, von Decke zu Decke. Um sechs kommt die zweite Bombe.", {"c": "escuro", "h": "m", "d": 20, "dose": "27 mSv/h"}],
 ["Keiner weiß, wer damit angefangen hat. Aber plötzlich packen dreißig Leute ihre Sachen. Sie wollen raus aus der Stadt.", {"c": "duo", "wer": [["mann", 1120, "m"], ["frau", 1370, "m"], ["nachbar", 1620, "m"]], "menge": 9, "mh": "m", "h": "m", "n": 1}],
 ["Ich habe auch Angst. Und ich weiß nicht, ob der Satz stimmt. Aber ich kann eine Frage stellen: Was wäre, wenn er stimmt?", {"c": "ben", "h": "p", "a": 0.7}],
 ["Dann will ich unter Beton sein. Tief unten. Also genau hier.", {"c": "obj", "o": "schicht", "nn": 4, "mat": "BETON", "h": "p"}],
 ["Und wenn er nicht stimmt? Dann will ich auch hier sein. Wegen des Staubs.", {"c": "lista", "tt": "ZWEITE BOMBE?", "it": ["Stimmt|+ hierbleiben", "Stimmt nicht|+ hierbleiben"], "q": [0.1, 0.4], "h": "s"}],
 ["Egal welche Antwort: Das Ergebnis ist dasselbe. So prüfe ich seitdem jedes Gerücht. Nicht, ob es wahr ist. Sondern ob es etwas ändert.", {"c": "ben", "h": "s", "g": 0.7}],
 ["Um sechs passiert nichts. Um sieben auch nicht.", {"c": "obj", "o": "relogio", "vel": 4, "h": "n"}],
])

b("rechnung", "Stunde 22: Die Rechnung", [
 ["Stunde zweiundzwanzig. Ich kann nicht schlafen, also rechne ich.", {"c": "ben", "h": "n", "d": 22, "dose": "25 mSv/h"}],
 ["Wer vom ersten Staub an die ganze Zeit draußen gewesen wäre, hätte bis jetzt etwa drei Sievert abbekommen. Ohne Behandlung kann das tödlich sein.", {"c": "obj", "o": "zahl", "val": "3 Sv", "sub": "OBEN, AUF DER STRASSE", "h": "m"}],
 ["Hier unten rechne ich mit einem Hundertstel. Dreißig Millisievert. Davon wird niemand krank.", {"c": "obj", "o": "zahl", "val": "30 mSv", "sub": "HIER UNTEN", "h": "s"}],
 ["Dazwischen liegen nur vierhundert Meter. Und sechs Minuten, in denen wir nicht diskutiert haben.", {"c": "lista", "tt": "DER UNTERSCHIED", "it": ["400 Meter", "6 Minuten", "Faktor|100"], "q": [0.25, 0.5, 0.75], "h": "s"}],
 ["Und hätte ich am Anfang am Fenster gestanden, dann gäbe es diese Rechnung gar nicht.", {"c": "bruch", "q": 0.4, "est": "abend", "h": "m"}],
])

b("ende", "Stunde 24: Die Nachricht", [
 ["Stunde vierundzwanzig. Das Radio sagt: Bleiben Sie bitte noch einen weiteren Tag in geschlossenen Räumen.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "p", "d": 24, "dose": "22 mSv/h"}],
 ["Das passt zu dem, was die Strahlenschutzkommission empfiehlt. Ungefähr achtundvierzig Stunden. Diesmal steht keiner auf.", {"c": "obj", "o": "zahl", "val": "48 h", "sub": "DRINNEN BLEIBEN", "h": "n"}],
 ["Ich schalte mein Handy ein, um auf die Uhr zu sehen. Elf Prozent. Und dann vibriert es.", {"c": "obj", "o": "handy", "val": "11 %", "h": "m"}],
 ["Eine Nachricht. Neunzehn Stunden alt. Kurznachrichten kommen manchmal noch durch, wenn kein Anruf mehr geht. Sie warten einfach in der Schlange.", {"c": "obj", "o": "handy", "val": "1 NEU", "h": "p"}],
 ["Bin im Keller vom Büro. Arm kaputt, sonst okay. Fahr bloß nicht los. Lena.", {"c": "duo", "ohne": 1, "wer": [["lenav", 960, "s", 0, 1]], "amb": "", "n": 1}],
 ["Fahr bloß nicht los.", {"c": "ben", "h": "s", "amb": "ubahn"}],
 ["Ich wäre ihr entgegengefahren, mitten in den Staub. Und sie hätte einen Bruder weniger gehabt.", {"c": "sky", "ceu": "asche", "pilz": 900}],
 ["Drei Dinge bleiben. Beim Blitz weg vom Glas. Vor dem Staub unter Beton. Und dann: warten.", {"c": "lista", "tt": "DREI DINGE", "it": ["+Weg vom Glas", "+Unter Beton", "+Warten"], "q": [0.15, 0.45, 0.75], "h": "s"}],
 ["Wenn du wissen willst, wie es nach zwei Wochen unter der Erde aussieht: Das Video mit dem Atomkeller wartet hier auf dich. Abonnier den Kanal, dann überleben wir die nächste Krise zusammen.", {"c": "fim", "tt": "48 STUNDEN BLEIBEN", "sem": 1}],
])

e.fim(titulo="Atombombe trifft Berlin: Ich bin 12 km entfernt")
