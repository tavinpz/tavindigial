# Ben überlebt · ep12 "Blackout an Heiligabend: 5 Tage ohne Strom" (19/12/2026)
# Espinha: um relógio de vida (oxigênio do Opa) dentro do apagão; virada no carro elétrico do vizinho (hora 22); CO na 2ª noite; luz no dia 5.
# Contas: aparelho de oxigênio ~350 W, bateria 4 h; cilindro 10 L x 200 bar = 2.000 L, a 2 L/min = 1.000 min ≈ 16,5 h;
# carro 60 kWh, usa 40 kWh: 40.000 Wh / 350 W ≈ 114 h ≈ 4,7 dias. Freezer cheio até ~50 h (EnBW). BBK: 2 L/pessoa/dia, 10 dias.
# Berlim 03/01/2026: ~45.000 casas, vários dias (pardok S19-24757). CO: 397 mortes em 2021 (BfR).
from base import Ep
e = Ep(12, "v12", placa="STUNDE"); b = e.bloco

b("gancho", "Heiligabend, 18:42 Uhr", [
 ["Blackout an Heiligabend. Um achtzehn Uhr zweiundvierzig geht im ganzen Ort das Licht aus. Und hinter mir fängt ein Gerät an zu piepen.", {"c": "sky", "ceu": "nacht", "aus": 4.4, "sn": 1, "neve": 1, "d": 0, "amb": "wohn:xdunkel", "sfx": [[2600, 0.44, -6], [995, 0.75, -15, 4]]}],
 ["Es ist das Sauerstoffgerät von meinem Opa. Ohne Strom hat es noch Akku für vier Stunden.", {"c": "duo", "wer": [["opa", 1200, "m"]], "h": "m", "n": 1, "t": "4 STUNDEN", "tc": "r"}],
 ["Draußen sind es minus zwölf Grad. Die Straße ist zugeschneit. Und ich weiß noch nicht, dass es fünf Tage dauern wird.", {"c": "duo", "amb": "strasse:schnee", "h": "p", "n": 1, "mk": 1, "kalt": 1, "tmp": "DRAUSSEN −12 °C"}],
 ["Ich zeige dir Stunde für Stunde, was in so einem Haus ausfällt. Was man dagegen tun kann. Und was in der zweiten Nacht fast meine ganze Familie umgebracht hätte.", {"c": "ben", "h": "m", "n": 1, "amb": "wohn:xdunkel", "kalt": 0, "tmp": "DRINNEN 21 °C"}],
 ["Es war nicht die Kälte.", {"c": "escuro", "h": "m", "k": 1}],
], tenso=1)

b("dunkel", "Minute 5: Ist es nur bei uns?", [
 ["Meine Schwester Lena holt Kerzen. Meine Nichte Mia findet das alles großartig. Sie ist sieben.", {"c": "duo", "wer": [["lena", 1120, "p"], ["kind", 1420, "s"]], "h": "p", "n": 1}],
 ["Ich mache zuerst etwas ganz Langweiliges. Ich schaue in den Sicherungskasten. Alles in Ordnung. Es liegt nicht an uns.", {"c": "ben", "h": "c", "n": 1, "a": 0.7}],
 ["Dann schaue ich aus dem Fenster. Keine Laterne. Keine Lichterkette. Nicht einmal das rote Licht oben am Funkmast.", {"c": "sky", "ceu": "dunkel", "sn": 1, "neve": 1}],
 ["Das ist der Moment, in dem man es ernst nehmen muss. Fällt nur ein Haus aus, ist es eine Sicherung. Fällt der Funkmast aus, ist es groß.", {"c": "lista", "tt": "WIE GROSS IST ES?", "it": ["Nur wir|Sicherung", "Die Straße|Kabel", "-Der ganze Ort"], "q": [0.35, 0.5, 0.75], "h": "p"}],
 ["Und so etwas passiert wirklich. Im Januar zweitausendsechsundzwanzig waren im Südwesten von Berlin rund fünfundvierzigtausend Haushalte ohne Strom. Mitten im Winter. Mehrere Tage lang.", {"c": "obj", "o": "zahl", "val": "45.000", "sub": "HAUSHALTE, BERLIN 2026", "h": "p"}],
 ["Keine Geschichte. Eine verbrannte Kabelbrücke.", {"c": "ben", "h": "p"}],
])

b("alles", "Minute 12: Was alles daran hängt", [
 ["Lena will kurz zur Tankstelle, Eis und Batterien holen. Ich sage ihr, dass das nichts wird.", {"c": "duo", "wer": [["lena", 1200, "n", 0.5, 1]], "h": "c", "n": 1}],
 ["Die Zapfsäule pumpt mit Strom. Die Kasse läuft mit Strom. Die Schiebetür geht mit Strom auf. Da steht dann jemand hinter Glas und zuckt mit den Schultern.", {"c": "lista", "tt": "GEHT NICHT MEHR", "it": ["-Zapfsäule", "-Kasse, Karte", "-Geldautomat", "-Ampel"], "q": [0.05, 0.25, 0.5, 0.8], "h": "p"}],
 ["Im Tank sind noch acht Liter. Im Portemonnaie sind fünfunddreißig Euro. Das ist ab jetzt alles, was wir haben.", {"c": "lousa", "it": ["Tank: 8 Liter", "Bargeld: 35 €"], "q": [0.05, 0.35], "mex": 1, "h": "p"}],
 ["Das Garagentor ist übrigens auch elektrisch. Innen hängt eine rote Schnur. Einmal ziehen, dann geht es von Hand. Schau heute mal nach, ob du sie findest.", {"c": "ben", "h": "s", "n": 1, "a": 0.9}],
])

b("opa", "Minute 20: Opas Luft", [
 ["Minute zwanzig. Das Piepen macht alle verrückt. Opa am wenigsten. Er sagt: Solange es piept, lebt es.", {"c": "duo", "wer": [["opa", 1200, "s", 0.3, 1]], "h": "p", "n": 1}],
 ["Seine Lunge ist kaputt. Das Gerät zieht Sauerstoff aus der Zimmerluft und drückt ihn durch einen dünnen Schlauch in seine Nase.", {"c": "obj", "o": "o2", "h": "n"}],
 ["Ohne dieses Gerät wird ihm nicht sofort etwas passieren. Aber er würde müde. Dann verwirrt. Und irgendwann nicht mehr wach.", {"c": "ben", "h": "m", "n": 1}],
 ["Es braucht ungefähr dreihundertfünfzig Watt. So viel wie ein kleiner Staubsauger auf halber Kraft. Der Akku schafft das vier Stunden.", {"c": "lousa", "it": ["Gerät: 350 Watt", "Akku: 4 Stunden", "= bis 22:40 Uhr"], "q": [0.05, 0.6, 0.85], "mex": 1, "h": "p"}],
 ["Aber Opa war fünfunddreißig Jahre lang Klempner. Er hat für alles einen zweiten Weg. Im Schrank steht eine Sauerstoffflasche.", {"c": "duo", "wer": [["opa", 1200, "s", 0.8, 1]], "h": "s", "n": 1}],
 ["Zehn Liter groß, gefüllt mit zweihundert Bar. Das heißt, da sind zweitausend Liter Sauerstoff hineingepresst.", {"c": "obj", "o": "flasche2", "h": "n", "t": "2.000 LITER", "tc": "b"}],
 ["Er braucht zwei Liter pro Minute. Zweitausend durch zwei sind tausend Minuten. Ungefähr sechzehneinhalb Stunden.", {"c": "lousa", "it": ["2.000 L : 2 L/min", "= 1.000 Minuten", "≈ 16,5 Stunden"], "q": [0.05, 0.45, 0.75], "mex": 1, "h": "s"}],
 ["Vier Stunden Akku plus sechzehn Stunden Flasche. Das sind zwanzig. Bis morgen Nachmittag muss der Strom wieder da sein.", {"c": "obj", "o": "relogio", "vel": 10, "h": "p", "t": "20 STUNDEN", "tc": "y"}],
 ["Er ist es nicht.", {"c": "escuro", "h": "m"}],
], tenso=1)

b("heizung", "Stunde 2: Die Heizung, die keine ist", [
 ["Stunde zwei. Lena legt die Hand auf die Heizung. Lauwarm.", {"c": "duo", "wer": [["lena", 420, "p", 0.2]], "x": 1200, "ol": -0.8, "h": "p", "n": 1, "d": 2, "tmp": "DRINNEN 20 °C"}],
 ["Aber wir heizen doch mit Gas, sagt sie. Das denken fast alle.", {"c": "duo", "wer": [["lena", 1200, "c", 0.4, 1]], "h": "c", "n": 1}],
 ["Das Gas kommt sogar noch an. Aber die Therme braucht Strom zum Zünden, zum Pumpen und zum Denken. Ohne Strom ist sie ein Kasten an der Wand.", {"c": "lista", "tt": "GASHEIZUNG", "it": ["+Gas ist da", "-Zündung", "-Pumpe", "-Steuerung"], "q": [0.05, 0.35, 0.45, 0.55], "h": "n"}],
 ["Bei der Wärmepumpe ist es dasselbe. Bei Öl, bei Pellets und bei Fernwärme meistens auch.", {"c": "ben", "h": "p", "n": 1}],
 ["Also behandeln wir die Wärme im Haus ab jetzt wie Geld auf einem Konto. Es kommt nichts mehr dazu. Wir können nur langsamer ausgeben.", {"c": "obj", "o": "thermo", "val": "20 °C", "pct": 0.62, "h": "p"}],
 ["Alle in einen Raum. Das Wohnzimmer. Türen zu. Decke vor den Türspalt. Rollläden runter, denn Fenster verlieren am meisten.", {"c": "lista", "tt": "WÄRME SPAREN", "it": ["+Ein Raum", "+Spalten zu", "+Rollläden runter"], "q": [0.02, 0.4, 0.65], "h": "n"}],
 ["Vier Menschen sind übrigens auch eine Heizung. Jeder von uns gibt ungefähr so viel Wärme ab wie eine alte Glühbirne mit hundert Watt.", {"c": "duo", "wer": [["opa", 900, "s"], ["lena", 1180, "s"], ["kind", 1440, "s"]], "x": 500, "h": "s", "n": 1, "t": "4 × 100 WATT", "tc": "y"}],
])

b("baum", "Stunde 3: Die Kerzen am Baum", [
 ["Stunde drei. Mia fragt, ob Weihnachten jetzt ausfällt. Und Lena hat eine Idee, die schön klingt. Echte Kerzen am Baum.", {"c": "duo", "wer": [["kind", 1120, "p", 0, 1], ["lena", 1400, "s", 0.8]], "h": "n", "n": 1, "d": 3}],
 ["Ich habe als Kind einmal gesehen, wie ein trockener Weihnachtsbaum brennt. Es dauert keine Minute, dann brennt das Zimmer.", {"c": "obj", "o": "baumfeuer", "h": "m", "n": 1, "claro": 1}],
 ["Und jetzt denk einen Schritt weiter. Kein Netz für den Notruf. Glatteis auf der Straße. Und neben dem Baum steht eine Flasche mit zweitausend Litern Sauerstoff.", {"c": "obj", "o": "flasche2", "h": "m", "t": "FEUER + O₂", "tc": "r"}],
 ["Sauerstoff brennt nicht selbst. Aber er macht aus einer kleinen Flamme eine große. Deshalb: keine offene Flamme in seiner Nähe. Keine einzige.", {"c": "lista", "tt": "NEBEN SAUERSTOFF", "it": ["-Kerzen", "-Zigaretten", "+Taschenlampe"], "q": [0.45, 0.6, 0.8], "h": "p"}],
 ["Wir stellen eine Taschenlampe unter eine volle Wasserflasche. Das Licht verteilt sich im Wasser, und plötzlich leuchtet das halbe Zimmer.", {"c": "obj", "o": "garrafa", "h": "s", "t": "LAMPE DARUNTER", "tc": "y"}],
 ["Opa liest die Weihnachtsgeschichte vor. Alle zwei Sätze holt er Luft. Es ist das leiseste Weihnachten, das ich je erlebt habe.", {"c": "duo", "wer": [["opa", 1180, "s", 0.3, 1], ["kind", 1440, "s"]], "h": "s", "n": 1}],
])

b("nacht1", "Stunde 8: Die erste Nacht", [
 ["Stunde acht. Das Gerät piept zum letzten Mal. Dann ist der Akku leer.", {"c": "escuro", "h": "m", "d": 8, "tmp": "DRINNEN 18 °C"}],
 ["Er hat doppelt so lange gehalten, wie draufsteht, weil Opa es zwischendurch heimlich ausgeschaltet hat. Als ich das merke, werde ich richtig laut.", {"c": "duo", "wer": [["opa", 1200, "c"]], "h": "m", "g": 0.7, "n": 1}],
 ["Er sagt nur: Ich wollte, dass es für die Kleine noch Licht gibt.", {"c": "duo", "wer": [["opa", 1200, "p", 0.2, 1]], "h": "p", "n": 1}],
 ["Ich schließe die Flasche an. Ab jetzt läuft die Uhr wirklich. Sechzehneinhalb Stunden.", {"c": "obj", "o": "flasche2", "h": "p", "t": "AB JETZT", "tc": "r"}],
 ["Der Notruf geht nicht durch. Viele Funkmasten haben nur für ein paar Stunden Batterie. Danach schweigt das Netz.", {"c": "obj", "o": "handy", "val": "112", "sem": 1, "h": "m"}],
 ["Aber Feuerwehrhäuser werden bei einem großen Ausfall oft zur Anlaufstelle. Dort sitzt jemand mit einem Funkgerät. Das merke ich mir für morgen früh.", {"c": "ben", "h": "p", "n": 1, "a": 0.6}],
])

b("feuerwehr", "Stunde 14: Zwei Kilometer", [
 ["Stunde vierzehn. Erster Weihnachtstag. Es ist hell, und das Haus hat noch sechzehn Grad.", {"c": "ben", "h": "p", "amb": "wohn:schnee", "d": 14, "tmp": "DRINNEN 16 °C"}],
 ["Ich gehe zu Fuß zur Feuerwehr. Zwei Kilometer. Der Schnee geht mir bis zum Knie. Für den Hinweg brauche ich fünfzig Minuten.", {"c": "duo", "lauf2": 1, "amb": "strasse:schnee", "kalt": 1, "h": "p", "tmp": "DRAUSSEN −12 °C", "sfx": [[539, 0.02, -12, 8]]}],
 ["Vor dem Gerätehaus stehen vierzig Leute. Drinnen läuft ein Aggregat. An einer Tafel steht, wer was braucht. Insulin. Babynahrung. Dialyse.", {"c": "duo", "menge": 10, "mk": 1, "wer": [["helfer", 1200, "n", 0.8]], "h": "p"}],
 ["Opas Name kommt auf die Liste. Auf Platz elf. Eine neue Flasche, sagt der Mann, vielleicht heute Abend. Vielleicht morgen.", {"c": "duo", "mk": 1, "wer": [["helfer", 1200, "p", 0.3, 1]], "h": "m", "t": "PLATZ 11", "tc": "r"}],
 ["Heute Abend reicht. Morgen nicht.", {"c": "ben", "h": "m"}],
 ["Und dann sagt er noch etwas, das ich erst auf dem Rückweg verstehe: Fragt eure Nachbarn. Die haben mehr, als ihr denkt.", {"c": "duo", "mk": 1, "wer": [["helfer", 1200, "c", 0.6, 1]], "h": "c"}],
], tenso=1)

b("wind", "Stunde 16: Der Rückweg", [
 ["Stunde sechzehn. Auf dem Rückweg kommt Wind dazu. Und Wind ist bei Kälte eine eigene Waffe.", {"c": "weiss", "h": "m", "t": "WIND 30 KM/H", "tc": "b", "d": 16}],
 ["Mein Körper wärmt die Luft direkt an der Haut. Wie eine dünne Decke. Der Wind zieht mir diese Decke jede Sekunde wieder weg.", {"c": "duo", "lauf2": 1, "amb": "strasse:schnee", "h": "p", "sfx": [[539, 0.02, -12, 7]]}],
 ["Minus zwölf Grad mit dreißig Kilometern pro Stunde Wind fühlen sich auf der Haut an wie minus zweiundzwanzig.", {"c": "obj", "o": "thermo", "val": "−22 °C", "pct": 0.08, "h": "m", "t": "GEFÜHLT", "tc": "b"}],
 ["Meine Nase wird erst rot, dann weiß, dann spüre ich sie nicht mehr. Weiß und taub ist das Warnzeichen. Nicht reiben. Warme Hand darauf, und raus aus dem Wind.", {"c": "lista", "tt": "ERFRIERUNG", "it": ["Rot|noch gut", "-Weiß und taub", "+Warme Hand", "-Reiben"], "q": [0.08, 0.3, 0.75, 0.6], "h": "p"}],
 ["Ich gehe hinter der Hecke weiter. Fünf Minuten länger. Aber ohne Wind.", {"c": "duo", "lauf2": 1, "h": "c", "sfx": [[539, 0.02, -13, 4]]}],
])

b("essen", "Stunde 18: Der Kühlschrank", [
 ["Stunde achtzehn. Im Kühlschrank liegt die Weihnachtsgans. Roh. Vier Kilo.", {"c": "obj", "o": "truhe", "h": "p", "amb": "wohn:schnee", "kalt": 0, "d": 18, "tmp": "DRINNEN 15 °C"}],
 ["Ein Kühlschrank bleibt ohne Strom nur ungefähr fünf Stunden kalt. Eine volle Tiefkühltruhe schafft bis zu fünfzig. Wenn man sie zulässt.", {"c": "lista", "tt": "BLEIBT KALT", "it": ["Kühlschrank|5 h", "Tiefkühltruhe|bis 50 h"], "q": [0.1, 0.5], "h": "n"}],
 ["Aber wir haben minus zwölf Grad vor der Tür. Das ist die beste Tiefkühltruhe der Welt.", {"c": "ben", "h": "s", "a": 0.8}],
 ["Also alles in Kisten, Deckel drauf, ein Stein darauf gegen den Fuchs, und raus auf die Terrasse. Nicht in die Sonne.", {"c": "obj", "o": "kiste", "amb": "strasse:schnee", "kalt": 1, "h": "n"}],
 ["Gegessen wird in dieser Reihenfolge. Erst, was schnell verdirbt. Dann das Gefrorene. Ganz zum Schluss die Dosen.", {"c": "lista", "tt": "ERST DAS FRISCHE", "it": ["1. Kühlschrank", "2. Gefrorenes", "3. Dosen"], "q": [0.25, 0.55, 0.75], "h": "n"}],
 ["Heute gibt es kalte Kartoffeln mit Quark. Mia sagt, das ist besser als Gans. Niemand widerspricht.", {"c": "duo", "amb": "wohn:schnee", "kalt": 0, "wer": [["kind", 1150, "s", 0.3, 1], ["lena", 1420, "s"]], "h": "s"}],
])

b("auto", "Stunde 23: Die Batterie auf vier Rädern", [
 ["Stunde dreiundzwanzig. Die Flasche steht auf zwanzig Bar. Noch ein Zehntel. Noch ungefähr hundert Minuten.", {"c": "obj", "o": "tank", "pct": 0.1, "val": "20 BAR", "h": "m", "d": 23, "amb": "wohn:xdunkel", "tmp": "DRINNEN 14 °C"}],
 ["Keine Feuerwehr. Kein Licht auf der Straße. Opa sagt, es geht ihm gut. Er sagt es zum dritten Mal in zehn Minuten.", {"c": "duo", "wer": [["opa", 1200, "p", 0, 1]], "h": "m", "n": 1}],
 ["Fragt eure Nachbarn.", {"c": "ben", "h": "c", "n": 1}],
 ["Gegenüber wohnt Herr Yildiz. Wir grüßen uns seit vier Jahren. Mehr nicht. Und unter seinem Carport steht, halb eingeschneit, ein Elektroauto.", {"c": "obj", "o": "eauto", "amb": "strasse:schnee", "kalt": 1, "h": "p"}],
 ["Ich habe dieses Auto hundertmal gesehen. Und hundertmal nicht verstanden, was da steht. Das ist kein Auto. Das ist eine Batterie mit Rädern.", {"c": "ben", "h": "m", "a": 0.9}],
 ["In so einem Wagen stecken ungefähr sechzig Kilowattstunden. Manche Modelle haben eine Steckdose für draußen. Seins hat eine.", {"c": "obj", "o": "eauto", "kabel": 1, "h": "s", "t": "60 kWh", "tc": "g"}],
 ["Opas Gerät braucht dreihundertfünfzig Watt. Wenn wir nur vierzig der sechzig Kilowattstunden nehmen, läuft es hundertvierzehn Stunden. Fast fünf Tage.", {"c": "lousa", "it": ["40.000 Wh : 350 W", "= 114 Stunden", "≈ 4,7 Tage"], "q": [0.35, 0.65, 0.85], "mex": 1, "h": "s"}],
 ["Kurz nach neunzehn Uhr liegt ein orangefarbenes Kabel quer über die verschneite Straße. Das Gerät brummt. Und Herr Yildiz sitzt mit einer Tüte Baklava an unserem Tisch.", {"c": "duo", "amb": "wohn:xdunkel", "kalt": 0, "wer": [["mann", 1050, "s", 0.3], ["opa", 1320, "s"], ["kind", 1580, "s"]], "x": 480, "h": "s", "n": 1}],
 ["Vier Jahre Hallo und Tschüss. Es hat einen Blackout gebraucht, damit ich weiß, dass er Mehmet heißt.", {"c": "duo", "wer": [["mann", 1180, "s", 0.4]], "h": "s", "n": 1}],
], tenso=1)

b("preis", "Stunde 25: Was Mehmet dafür gibt", [
 ["Stunde fünfundzwanzig. Erst jetzt frage ich Mehmet, was er eigentlich gerade verschenkt.", {"c": "duo", "wer": [["mann", 1180, "n", 0.3]], "h": "p", "n": 1, "d": 25, "tmp": "DRINNEN 13 °C"}],
 ["Seine Eltern wohnen hundertvierzig Kilometer entfernt. Er wollte morgen früh zu ihnen fahren. Mit vollem Akku hätte er das geschafft.", {"c": "duo", "wer": [["mann", 1180, "p", 0.5, 1]], "h": "p", "n": 1}],
 ["Im Winter braucht so ein Auto deutlich mehr. Mit dem, was nach Opa übrig bleibt, kommt er nicht mehr hin. Und laden kann er nirgends.", {"c": "obj", "o": "eauto", "amb": "strasse:schnee", "kalt": 1, "h": "p", "t": "REICHT NICHT MEHR", "tc": "r"}],
 ["Ich sage ihm, er kann das Kabel jederzeit ziehen. Er schaut zu Opa, der gerade Baklava in seinen Tee tunkt.", {"c": "duo", "amb": "wohn:xdunkel", "kalt": 0, "wer": [["mann", 1040, "n"], ["opa", 1340, "s"]], "x": 500, "h": "p", "n": 1}],
 ["Dann sagt er: Meine Mutter würde mich umbringen, wenn ich es ziehe.", {"c": "duo", "wer": [["mann", 1040, "s", 0.4, 1], ["opa", 1340, "s"]], "x": 500, "h": "s", "n": 1}],
])

b("radio", "Stunde 27: Die Stimme im Auto", [
 ["Stunde siebenundzwanzig. Wir wissen immer noch nicht, was passiert ist. Das Fernsehen ist tot, das Internet auch. Aber in meinem alten Auto gibt es ein Radio.", {"c": "auto", "h": "c", "sn": 0.8, "li": 0.4, "kalt": 1, "d": 27, "tmp": "IM AUTO −8 °C"}],
 ["Eine ruhige Frauenstimme. Eisregen hat Dutzende Strommasten umgeknickt. Zwei Landkreise sind dunkel. Die Reparatur dauert noch Tage.", {"c": "bahn", "lz": 0, "t": "NOCH TAGE", "tc": "r", "sfx": [[1446, 0, -20, 3]]}],
 ["Noch Tage. Komisch, aber danach geht es mir besser. Eine schlechte Nachricht ist leichter zu tragen als gar keine. Jetzt können wir planen.", {"c": "auto", "h": "p", "sn": 0.8, "li": 0.4}],
 ["Ein Autoradio braucht kaum Batterie. Und das Handy lädt nebenbei am Zigarettenanzünder. Zehn Minuten am Tag reichen für beides.", {"c": "obj", "o": "handy", "val": "31 %", "amb": "strasse:schnee", "h": "s"}],
 ["Aber nur draußen. Läuft der Motor in der Garage, füllt sich der Raum in wenigen Minuten mit Abgas. Auch wenn das Tor offen steht.", {"c": "heck", "zu": 0.3, "h": "m", "t": "NUR DRAUSSEN", "tc": "r"}],
 ["Merk dir diesen Satz. Vier Stunden später hätte ich ihn selbst gebraucht.", {"c": "ben", "h": "m", "amb": "wohn:xdunkel", "n": 1}],
])

b("co", "Stunde 31: Die zweite Nacht", [
 ["Stunde einunddreißig. Die zweite Nacht. Elf Grad im Wohnzimmer. Und jetzt kommt das, wovon ich am Anfang gesprochen habe.", {"c": "escuro", "h": "m", "d": 31, "kalt": 2, "tmp": "DRINNEN 11 °C"}],
 ["Ich wache auf, weil mein Kopf drückt. Es riecht ganz leicht nach Grillabend. Und es ist warm. Viel zu warm.", {"c": "ben", "h": "p", "n": 2, "m": 1}],
 ["Mitten im Zimmer steht ein kleiner Holzkohlegrill. Glühend. Lena wollte uns etwas Gutes tun. Sie schläft daneben.", {"c": "obj", "o": "grill", "glut": 1, "n": 2, "claro": 1, "h": "m", "tmp": "DRINNEN 17 °C"}],
 ["Glühende Kohle macht Kohlenmonoxid. Man sieht es nicht. Man riecht es nicht. Man schläft einfach tiefer ein.", {"c": "obj", "o": "blut", "h": "m", "n": 1, "claro": 1}],
 ["Im Blut klammert es sich an genau die Stelle, an der sonst der Sauerstoff sitzt. Und zwar über zweihundertmal fester.", {"c": "obj", "o": "blut", "h": "m", "n": 1, "claro": 1, "t": "200 × FESTER", "tc": "r"}],
 ["Kopfschmerzen, Schwindel, Übelkeit. Und dann kommt man nicht mehr hoch. Ich komme gerade noch hoch.", {"c": "ben", "h": "m", "n": 2, "inc": 8}],
 ["Fenster auf. Alle. Dann die Tür. Dann ziehe ich Mia an der Decke in den Flur. Dann Lena. Dann Opa.", {"c": "duo", "wer": [["kind", 1080, "p"], ["lena", 1340, "p"], ["opa", 1600, "p"]], "x": 520, "amb": "flur", "h": "m", "g": 0.9, "n": 1, "tmp": "DRINNEN 9 °C"}],
 ["Den Grill trage ich als Letztes raus, mit angehaltenem Atem. Auch aschegraue Kohle macht noch stundenlang weiter.", {"c": "obj", "o": "grill", "glut": 0.4, "amb": "strasse:schnee", "kalt": 1, "h": "m"}],
 ["In Deutschland sind im Jahr zweitausendeinundzwanzig fast vierhundert Menschen an Kohlenmonoxid gestorben. Viele davon beim Versuch, es warm zu haben.", {"c": "obj", "o": "zahl", "val": "397", "sub": "TOTE IN EINEM JAHR", "h": "p", "amb": "flur", "kalt": 0}],
 ["Kälte gibt dir Stunden. Kohlenmonoxid gibt dir Minuten. Nie ein Grill im Haus. Nie ein Aggregat. Auch nicht bei offenem Fenster.", {"c": "lista", "tt": "NIE IM HAUS", "it": ["-Holzkohlegrill", "-Gasstrahler", "-Stromaggregat"], "q": [0.4, 0.55, 0.7], "h": "m"}],
], tenso=1)

b("zelt", "Tag 3: Die Höhle", [
 ["Tag drei. Alle haben noch Kopfschmerzen. Aber alle sind wach. Im Haus sind es jetzt neun Grad.", {"c": "ben", "h": "p", "rot": "TAG", "d": 3, "amb": "wohn:schnee", "kalt": 1, "tmp": "DRINNEN 9 °C"}],
 ["Wir brauchen Wärme ohne Feuer. Und die Antwort hat Mia. Sie hat unter dem Esstisch eine Höhle gebaut.", {"c": "duo", "mk": 1, "wer": [["kind", 1150, "s", 0.9, 1]], "h": "s"}],
 ["Das ist kein Spiel. Das ist Physik. Ein Wohnzimmer hat ungefähr sechzig Kubikmeter Luft. Unter dem Tisch sind es zwei.", {"c": "lousa", "it": ["Zimmer: 60 m³", "Höhle: 2 m³", "= 30 × weniger"], "q": [0.45, 0.7, 0.9], "mex": 1, "h": "s"}],
 ["Matratzen unten, denn der Boden zieht am meisten Wärme. Decken oben und an den Seiten. Ein Spalt bleibt offen für frische Luft.", {"c": "lista", "tt": "DIE HÖHLE", "it": ["+Matratze unten", "+Decken rundherum", "+Spalt für Luft"], "q": [0.02, 0.45, 0.75], "h": "n"}],
 ["Drinnen sind es nach einer Stunde achtzehn Grad. Geheizt nur mit Opa, Mia und einer Wärmflasche.", {"c": "obj", "o": "thermo", "val": "18 °C", "pct": 0.58, "sobe": 1, "h": "s", "t": "IN DER HÖHLE", "tc": "g"}],
 ["Das Wasser für die Wärmflasche kocht Mehmet. Mit einem Campingkocher. Draußen, vor der Haustür.", {"c": "duo", "amb": "strasse:schnee", "mk": 1, "wer": [["mann", 1180, "s", 0.5]], "h": "s"}],
])

b("laden", "Tag 3: Dreißig Euro", [
 ["Am Nachmittag macht der kleine Supermarkt im Ort für zwei Stunden auf. Mit Taschenlampen. Nur Bargeld. Nur fünf Teile pro Person.", {"c": "duo", "amb": "strasse:schnee", "mk": 1, "menge": 8, "wer": [["nachbar", 1200, "p"]], "h": "p"}],
 ["Vor mir zahlt ein Mann hundert Euro für eine Packung Kerzen, weil keiner wechseln kann. Ich habe Glück. Ich habe Fünfer.", {"c": "duo", "mk": 1, "wer": [["nachbar", 1200, "m", 0.7]], "h": "c", "t": "KEIN WECHSELGELD", "tc": "r"}],
 ["Fünf Teile. Was nimmst du mit, für fünf Leute, ohne Herd? Ich nehme Brot, Erdnussbutter, Dosenbohnen, Babyfeuchttücher und Batterien.", {"c": "lista", "tt": "5 TEILE", "it": ["+Brot", "+Erdnussbutter", "+Bohnen, Feuchttücher", "+Batterien"], "q": [0.35, 0.5, 0.65, 0.9], "h": "n"}],
 ["Erdnussbutter hat in einem Glas ungefähr zweitausend Kilokalorien. Das ist fast ein ganzer Tag für einen Erwachsenen. Und wer friert, verbrennt mehr.", {"c": "obj", "o": "zahl", "val": "2.000", "sub": "KILOKALORIEN IM GLAS", "h": "s"}],
 ["Die Feuchttücher sind übrigens das Beste an dem ganzen Einkauf. Warum, das merken wir am selben Abend.", {"c": "ben", "h": "c"}],
])

b("wasser", "Tag 3: Der Hahn hustet", [
 ["Am Abend von Tag drei hustet der Wasserhahn. Dann kommt nichts mehr.", {"c": "obj", "o": "gota", "h": "m", "amb": "wohn:xdunkel"}],
 ["Wasser kommt nicht von allein. Pumpen drücken es in die Häuser. Und auch die brauchen Strom oder Diesel. Irgendwann ist der Diesel leer.", {"c": "ben", "h": "p", "n": 1}],
 ["Das Bundesamt empfiehlt zwei Liter pro Mensch und Tag. Am besten für zehn Tage. Für uns vier wären das achtzig Liter.", {"c": "lousa", "it": ["2 L × 4 Personen", "× 10 Tage", "= 80 Liter"], "q": [0.05, 0.45, 0.8], "mex": 1, "h": "p"}],
 ["Wir haben zwölf. Waschen geht ab jetzt nur noch mit den Feuchttüchern. Und draußen liegt ein halber Meter Schnee.", {"c": "agua", "h": "c"}],
 ["Schnee schmelzen klingt leicht. Aber aus zehn Litern lockerem Schnee wird nur ungefähr ein Liter Wasser. Und das muss abgekocht werden.", {"c": "obj", "o": "eimer", "amb": "strasse:schnee", "kalt": 1, "h": "p", "t": "10 : 1", "tc": "b"}],
 ["Und niemals Schnee essen, um den Durst zu löschen. Der Körper muss ihn erst schmelzen. Das kostet genau die Wärme, die uns fehlt.", {"c": "lista", "tt": "SCHNEE", "it": ["+Schmelzen, abkochen", "+Für die Toilette", "-Direkt essen"], "q": [0.02, 0.3, 0.55], "h": "n"}],
 ["Für die Toilette reicht er roh. Ein Eimer Schnee, abends ins warme Zimmer gestellt, und morgens funktioniert die Spülung.", {"c": "obj", "o": "balde", "st": "WC", "amb": "wohn:schnee", "kalt": 1, "h": "s"}],
])

b("rohr", "Tag 4: Opas Stunde", [
 ["Tag vier, sechs Uhr früh. Opa sitzt senkrecht auf der Matratze. Hört ihr das? Ich höre nichts. Genau, sagt er. Im Bad knackt es.", {"c": "duo", "amb": "wohn:xdunkel", "mk": 1, "kalt": 1, "wer": [["opa", 1200, "p", 0.6, 1]], "h": "p", "n": 1, "d": 4, "tmp": "IM BAD 1 °C"}],
 ["Im Bad zur Nordseite sind es noch ein Grad. Und wenn Wasser gefriert, braucht es ungefähr neun Prozent mehr Platz. Den gibt es in einem Rohr nicht.", {"c": "obj", "o": "zahl", "val": "+9 %", "sub": "EIS BRAUCHT MEHR PLATZ", "h": "m"}],
 ["Dann platzt es. Man merkt es nicht sofort. Man merkt es, wenn es taut und das Wasser aus der Wand kommt.", {"c": "obj", "o": "gota", "h": "m", "n": 1, "claro": 1}],
 ["Fünfunddreißig Jahre Klempner. Opa sitzt im Sessel, mit Schlauch in der Nase, und dirigiert. Haupthahn zu. Oben alle Hähne auf. Unten im Keller den Ablass öffnen.", {"c": "duo", "wer": [["opa", 1200, "s", 1, 1]], "h": "n", "a": 0.5, "n": 1}],
 ["Ein leeres Rohr kann nicht platzen. Elf Liter kommen noch heraus. Die trinken wir.", {"c": "lista", "tt": "ROHRE RETTEN", "it": ["1. Haupthahn zu", "2. Hähne oben auf", "3. Unten ablassen"], "q": [-1, -1, -1], "h": "s"}],
 ["Er hat in diesem Jahr kaum noch etwas tun dürfen. Alle haben immer nur gefragt, wie es ihm geht. Heute fragt ihn jemand, wie es geht.", {"c": "duo", "wer": [["opa", 1200, "s", 0.3]], "h": "s", "n": 1}],
])

b("tuer", "Tag 4: Die offene Tür", [
 ["Eine Stunde später klopft es. Draußen steht Frau Behrens von Nummer neun. Einundachtzig, allein. Seit drei Tagen hat niemand nach ihr gesehen. Auch ich nicht.", {"c": "duo", "amb": "flur", "mk": 1, "wer": [["oma", 1200, "p"]], "h": "p", "tmp": "DRINNEN 8 °C"}],
 ["Ihre Hände sind blau. Sie redet langsam. Und sie zittert nicht mehr.", {"c": "duo", "mk": 1, "wer": [["oma", 1200, "m", 0.2]], "h": "m"}],
 ["Das klingt gut, ist aber schlecht. Wer stark friert, zittert. Wenn das Zittern aufhört und es wird nicht wärmer, hat der Körper aufgegeben zu heizen.", {"c": "lista", "tt": "UNTERKÜHLUNG", "it": ["Zittern|Körper heizt", "-Kein Zittern mehr", "-Verwirrt, müde"], "q": [0.2, 0.5, 0.8], "h": "m"}],
 ["Wir reiben sie nicht ab. Wir geben keinen Schnaps. Wir packen sie in die Höhle, zwischen Opa und Mia, mit warmem Tee in kleinen Schlucken. Aber nur, solange sie klar antwortet und sicher schluckt.", {"c": "duo", "amb": "wohn:schnee", "mk": 1, "wer": [["oma", 1120, "p"], ["opa", 1380, "s"], ["kind", 1620, "s"]], "x": 520, "h": "p"}],
 ["Mehmet läuft zur Feuerwehr. Sie schicken noch in derselben Stunde einen Wagen. Wer so ausgekühlt ist, gehört in ein Krankenhaus, nicht in unser Wohnzimmer.", {"c": "duo", "lauf2": 1, "ohne": 1, "wer": [["mann", 800, "p", 0.4], ["helfer", 1250, "p", 0.4]], "amb": "strasse:schnee", "sfx": [[539, 0.02, -14, 5]]}],
 ["Danach klopfen wir an jede Tür in der Straße. Einundzwanzig Häuser. Am Abend sitzen elf Menschen in unserem Wohnzimmer.", {"c": "duo", "amb": "wohn:xdunkel", "kalt": 0, "menge": 9, "mh": "s", "h": "s", "n": 1, "tmp": "DRINNEN 13 °C"}],
 ["Elf Menschen, jeder mit hundert Watt. Es wird dreizehn Grad warm. Ganz ohne Feuer.", {"c": "obj", "o": "thermo", "val": "13 °C", "pct": 0.46, "sobe": 1, "h": "s"}],
], tenso=1)

b("frage", "Tag 5: Eine Frage an dich", [
 ["Tag fünf. Bevor ich dir erzähle, wie es ausgeht, will ich etwas wissen. Kennst du den Vornamen von deinem Nachbarn? Ja oder nein?", {"c": "pergunta", "h": "n", "d": 5}],
 ["Schreib es unten hin. Und wenn die Antwort nein ist, dann weißt du, was du vor Heiligabend noch machen kannst.", {"c": "pergunta", "h": "s"}],
])

b("licht", "Tag 5: Licht", [
 ["Es ist zehn Uhr siebzehn. Mia schläft. Opa schnarcht. Und plötzlich leuchtet der Weihnachtsbaum.", {"c": "duo", "amb": "wohn:xmas", "wer": [["opa", 1050, "s"], ["kind", 1320, "s"]], "h": "m", "tmp": "DRINNEN 12 °C", "sfx": [[2602, 0.75, -9], [939, 0.8, -15, 5]]}],
 ["Keiner jubelt. Alle schauen nur auf die Lichter. Frau Behrens ist seit gestern im Krankenhaus. Es geht ihr gut.", {"c": "duo", "menge": 9, "mh": "s", "h": "s", "wer": [["lena", 1180, "s"]]}],
 ["Jetzt kommt der letzte Fehler, den viele machen. Alle schalten gleichzeitig alles ein. Und das Netz bricht noch einmal zusammen.", {"c": "ben", "h": "c", "a": 0.7}],
 ["Deshalb: Herd und große Geräte aus. Eine Lampe an, damit man sieht, ob der Strom bleibt. Dann alles nacheinander.", {"c": "lista", "tt": "STROM IST WIEDER DA", "it": ["+Herd prüfen", "+Eine Lampe an", "+Rest nacheinander"], "q": [0.1, 0.35, 0.75], "h": "n"}],
 ["Ich rechne noch einmal nach. Das Gerät lief mehr als dreieinhalb Tage an Mehmets Auto. Im Akku waren noch achtunddreißig Prozent.", {"c": "obj", "o": "eauto", "kabel": 1, "amb": "strasse:schnee", "h": "s", "t": "NOCH 38 %", "tc": "g"}],
])

b("ende", "Was ich seitdem im Haus habe", [
 ["Vier Dinge habe ich seitdem. Wasser für zehn Tage. Einen Melder für Kohlenmonoxid, der zwanzig Euro kostet. Ein Kurbelradio. Und die Nummer von Nummer neun.", {"c": "lista", "tt": "SEIT DIESEM JAHR", "it": ["+Wasser, 10 Tage", "+CO-Melder", "+Kurbelradio", "+Die Nachbarn"], "q": [0.2, 0.35, 0.65, 0.8], "h": "s", "amb": "wohn:xmas", "tmp": ""}],
 ["Und wenn jemand bei dir zu Hause ein Gerät braucht, das nicht ausgehen darf: Sprich heute mit dem Hersteller oder der Krankenkasse über einen Ersatzakku. Nicht erst, wenn es piept.", {"c": "ben", "h": "p"}],
 ["Opa hat das Gerät am Ende selbst wieder in die Steckdose gesteckt. Es hat einmal gepiept. Er hat gesagt: Siehst du. Lebt noch.", {"c": "duo", "wer": [["opa", 1200, "s", 0.5, 1]], "h": "s"}],
 ["Wenn dich interessiert, was achtundvierzig Stunden im eingeschneiten Auto mit dir machen: Das Video ist hier. Abonnier den Kanal, und frohe Weihnachten.", {"c": "fim", "tt": "FROHE WEIHNACHTEN", "sem": 1}],
])

e.fim(titulo="Blackout an Heiligabend: 5 Tage ohne Strom", dorf=1, mus_calma=[188, 588, 607], mus_tensa=[565, 612])
