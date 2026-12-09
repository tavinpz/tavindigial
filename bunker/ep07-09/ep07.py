# Ben überlebt · ep07 "Atomalarm: 14 Tage im Keller" (roteiro DE + diretivas). Gera ep07.json.
# Espinha (diferente do Blackout): linha reta no tempo, guiada pela regra 7-10 (Stunde 1 → 7 → 49 → Tag 14).
# 1º bloco = E (entrega algo que já resolve parte da dúvida: "nach unten, nicht nach oben").
# Números do exemplo: dose lá fora 1.000 mSv/h na hora 1 → 100 (h7) → 10 (h49) → 1 (dia 14). Porão com fator de proteção ~40.
import json

B = []
def bloco(id, cap, falas, tenso=0): B.append({"id": id, "cap": cap, "tenso": tenso, "falas": falas})

bloco("gancho", "Atomalarm", tenso=1, falas=[
 ["Atomalarm. Die Sirene heult, und auf meinem Handy steht: Extreme Gefahr.", {"c": "obj", "o": "warn", "h": "m", "d": 0, "rot": "MINUTE", "w1": "EXTREME GEFAHR", "w2": "Radioaktive Gefahr"}],
 ["Vor vier Minuten gab es achtzig Kilometer westlich von hier einen hellen Blitz.", {"c": "escuro", "h": "m", "t": "80 KM", "tc": "r"}],
 ["Und ich habe jetzt vielleicht dreißig Minuten, um meinen Keller für vierzehn Tage bereit zu machen.", {"c": "obj", "o": "relogio", "vel": 18, "h": "p", "t": "30 MIN", "tc": "y"}],
 ["Denn was gleich vom Himmel kommt, sieht aus wie grauer Sand. Und es strahlt.", {"c": "obj", "o": "haus", "staub": 1, "h": "m"}],
 ["In diesem Video rechne ich dir Stunde für Stunde vor, was diese Strahlung mit mir macht. Mit echten Zahlen.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "? ? ?", "cor": "y", "h": "p"}],
 ["Und ich zeige dir den Moment am sechsten Tag, an dem ich fast alles falsch gemacht hätte.", {"c": "ben", "h": "m", "n": 1}],
])

bloco("runter", "Minute 4: Nach unten, nicht nach oben", falas=[
 ["Die erste Entscheidung fällt in den ersten Sekunden. Und die meisten treffen sie falsch.", {"c": "ben", "h": "c", "d": 4}],
 ["Viele wollen weg. Ins Auto, raus aus der Stadt. Genau dann stehen sie im Stau, unter freiem Himmel, wenn der Staub kommt.", {"c": "obj", "o": "zahl", "val": "STAU", "sub": "UNTER FREIEM HIMMEL", "h": "p"}],
 ["Die Behörden sagen etwas anderes: Geh ins nächste feste Gebäude. Und dort so tief und so weit in die Mitte wie möglich.", {"c": "lista", "tt": "BEI ALARM", "it": ["+Ins Gebäude", "+Nach unten", "+In die Mitte"], "q": [0.1, 0.45, 0.75], "h": "n"}],
 ["Also nicht in meine Wohnung im dritten Stock. Sondern in den Keller.", {"c": "obj", "o": "haus", "staub": 0, "h": "s", "t": "KELLER", "tc": "g"}],
 ["Warum das so viel ausmacht, rechne ich dir gleich vor. Erst muss ich packen. Die Uhr läuft.", {"c": "obj", "o": "relogio", "vel": 18, "h": "p", "t": "26 MIN", "tc": "y"}],
])

bloco("packen", "Minute 6: Dreißig Minuten zum Packen", falas=[
 ["Was nehme ich mit? Ich habe genau einen Versuch. Wer einmal unten ist, sollte nicht mehr hoch.", {"c": "ben", "h": "p", "g": 0.6, "d": 6}],
 ["Das Wichtigste ist nicht das Essen. Es ist das Wasser.", {"c": "obj", "o": "garrafa", "h": "p"}],
 ["Ein Mensch braucht rund zwei Liter am Tag. Zum Trinken und für ein bisschen Kochen.", {"c": "lousa", "it": ["2 L pro Tag", "× 14 Tage", "= 28 Liter"], "q": [0.05, 0.6, 2], "mex": 1, "h": "n"}],
 ["Vierzehn Tage. Das sind achtundzwanzig Liter. Ich schleppe alles, was ich habe, die Treppe runter.", {"c": "lousa", "it": ["2 L pro Tag", "× 14 Tage", "= 28 Liter"], "q": [-1, -1, 0.15], "mex": 1, "h": "p"}],
 ["Dann: ein Kurbelradio. Ohne Strom und ohne Netz ist das Radio meine einzige Verbindung nach draußen.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "n"}],
 ["Dosen, Haferflocken, Knäckebrot. Alles, was man ohne Kochen essen kann.", {"c": "estoque", "h": "n"}],
 ["Ein Eimer mit Deckel und Müllbeutel. Denn eine Toilette gibt es da unten nicht.", {"c": "obj", "o": "balde", "st": "WC", "h": "c"}],
 ["Taschenlampe, Schlafsack, Medikamente. Und mein Messgerät für Strahlung, das ich vor Jahren aus Neugier gekauft habe.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "0,0001", "cor": "g", "h": "s"}],
 ["Letzter Gang durch die Wohnung: Fenster zu. Lüftung aus. Die Tür zum Keller zu.", {"c": "lista", "tt": "VOR DEM KELLER", "it": ["+Fenster zu", "+Lüftung aus", "+Türen zu"], "q": [0.15, 0.45, 0.75], "h": "p"}],
 ["Minute einunddreißig. Ich schließe die Kellertür hinter mir.", {"c": "escuro", "k": 1, "h": "p", "d": 31}],
])

bloco("warum", "Warum der Keller schützt", falas=[
 ["Jetzt die Rechnung, die mir das Leben rettet.", {"c": "ben", "h": "s", "n": 1, "rot": "STUNDE", "d": 1}],
 ["Der Staub, der gleich fällt, legt sich auf das Dach, auf die Straße, auf die Wiese. Und von dort strahlt er in alle Richtungen.", {"c": "obj", "o": "haus", "staub": 1, "h": "p"}],
 ["Gegen diese Strahlung hilft nur eins: Masse. Möglichst viel Material zwischen mir und dem Staub.", {"c": "ben", "h": "n", "g": 0.7}],
 ["Und hier wird es spannend. Etwa sechs Zentimeter Beton halbieren die Strahlung.", {"c": "obj", "o": "schicht", "nn": 1, "mat": "6 cm BETON", "h": "n"}],
 ["Zwölf Zentimeter: ein Viertel. Achtzehn: ein Achtel. Jede Schicht halbiert das, was noch durchkommt.", {"c": "obj", "o": "schicht", "nn": 4, "mat": "6 cm BETON", "h": "s"}],
 ["Bei gestampfter Erde sind es rund neun Zentimeter pro Halbierung.", {"c": "obj", "o": "schicht", "nn": 4, "mat": "9 cm ERDE", "h": "n"}],
 ["Über meinem Keller liegen drei Stockwerke mit Betondecken. Um mich herum ist Erde. Und dazu kommt der Abstand zum Dach.", {"c": "obj", "o": "haus", "staub": 0.6, "h": "s"}],
 ["Für mein Beispiel rechne ich vorsichtig: Hier unten kommt etwa ein Vierzigstel von dem an, was draußen ankommt.", {"c": "lousa", "it": ["Draußen: 100 %", "Keller: ≈ 1/40", "= 2,5 %"], "q": [0.05, 0.45, 0.8], "mex": 1, "h": "s"}],
 ["Ein Vierzigstel. Merk dir diese Zahl. Wir brauchen sie gleich.", {"c": "ben", "h": "s", "a": 0.8}],
])

bloco("sand", "Fallout ist kein Gas", falas=[
 ["Eine Sache verstehen viele falsch, und das macht ihnen unnötig Angst.", {"c": "ben", "h": "c", "n": 1}],
 ["Fallout ist kein Gas, das durch jede Ritze kriecht. Es sind Körner. Ungefähr so groß wie grober Sand.", {"c": "obj", "o": "haus", "staub": 1, "h": "n", "t": "WIE SAND", "tc": "y"}],
 ["Diese Körner fallen herunter und bleiben liegen. Auf dem Dach, auf der Straße, im Hof.", {"c": "obj", "o": "haus", "staub": 1.2, "h": "n"}],
 ["Gefährlich ist nicht die Luft, die durch einen Spalt unter der Tür kommt. Gefährlich ist der Staub, der da draußen liegt und durch die Wände strahlt.", {"c": "obj", "o": "schicht", "nn": 2, "mat": "WAND", "h": "p"}],
 ["Trotzdem lege ich ein feuchtes Handtuch vor den Türspalt. Damit kein Korn hereinweht.", {"c": "obj", "o": "saco", "st": "HANDTUCH", "h": "n"}],
 ["Und noch etwas muss ich ehrlich sagen: Ein Keller schützt vor dem Fallout. Nicht vor der Explosion selbst.", {"c": "ben", "h": "p", "n": 1}],
 ["Wer nahe an der Explosion ist, hat ganz andere Probleme. Ich bin achtzig Kilometer weit weg. Bei mir kommt nur der Staub an.", {"c": "obj", "o": "zahl", "val": "80 KM", "sub": "NUR DER STAUB", "h": "p"}],
 ["Und wie viel Staub, das hängt vom Wind ab. Heute weht er genau in meine Richtung.", {"c": "ben", "h": "m", "n": 1}],
])

bloco("stunde1", "Stunde 1: Der Staub kommt", tenso=1, falas=[
 ["Stunde eins. Durch den Lichtschacht sehe ich es. Grauer Staub, der wie Schnee auf das Gitter rieselt.", {"c": "obj", "o": "haus", "staub": 1.2, "h": "m", "d": 1, "dose": "1.000 mSv/h"}],
 ["Mein Messgerät halte ich kurz an die Tür. Dann gehe ich in die Mitte des Kellers zurück.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "25", "cor": "r", "h": "m"}],
 ["Draußen, in meinem Beispiel: tausend Millisievert pro Stunde. Hier unten: fünfundzwanzig.", {"c": "lousa", "it": ["Draußen: 1.000 mSv/h", "÷ 40", "Keller: 25 mSv/h"], "q": [0.05, 0.45, 0.75], "mex": 1, "h": "p"}],
 ["Was heißt das? Tausend Millisievert sind ein Sievert. Ab etwa einem Sievert auf einmal wird ein Mensch strahlenkrank.", {"c": "obj", "o": "zahl", "val": "1 Sv", "sub": "STRAHLENKRANK", "h": "m"}],
 ["Übelkeit, Erbrechen, Schwäche. Ab etwa vier Sievert stirbt ohne Behandlung jeder Zweite.", {"c": "lista", "tt": "DOSIS AUF EINMAL", "it": ["1 Sv|krank", "4 Sv|jeder 2.", "7 Sv|tödlich"], "q": [0.05, 0.4, 0.75], "h": "m"}],
 ["Draußen würde ich also in einer einzigen Stunde krank werden. Hier unten bekomme ich in derselben Zeit ein Vierzigstel davon.", {"c": "ben", "h": "p", "n": 1}],
 ["Mein Herz hämmert trotzdem. Weil ich weiß, dass die Zahl nicht so bleibt.", {"c": "obj", "o": "coracao", "h": "m", "n": 1}],
 ["Sie wird kleiner. Und zwar nach einer Regel, die erstaunlich einfach ist.", {"c": "ben", "h": "c", "n": 1}],
])

bloco("msv", "Was ist ein Millisievert?", falas=[
 ["Bevor wir weitermachen: Was heißt eigentlich Millisievert? Ohne das klingen alle Zahlen gleich.", {"c": "ben", "h": "n", "n": 1}],
 ["In Deutschland bekommt jeder Mensch jedes Jahr etwa zwei Millisievert ab. Ganz natürlich. Aus dem Boden, aus der Luft, aus dem Weltall.", {"c": "obj", "o": "zahl", "val": "≈ 2 mSv", "sub": "PRO JAHR, NATÜRLICH", "h": "n"}],
 ["Eine Röntgenaufnahme vom Brustkorb: ungefähr null Komma null zwei.", {"c": "obj", "o": "zahl", "val": "0,02 mSv", "sub": "1 RÖNTGENBILD", "h": "n"}],
 ["Ab etwa hundert Millisievert steigt das Krebsrisiko messbar. Ab tausend, also einem Sievert, wird man akut krank.", {"c": "lista", "tt": "SKALA", "it": ["2 mSv|1 Jahr normal", "100 mSv|Risiko steigt", "1.000 mSv|krank"], "q": [0.05, 0.4, 0.75], "h": "p"}],
 ["Und jetzt die Zahl von vorhin: Draußen sind es in Stunde eins tausend Millisievert. Pro Stunde.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "1.000", "cor": "r", "h": "m"}],
 ["Das ist ein ganzes Leben natürliche Strahlung in zehn Minuten.", {"c": "ben", "h": "m", "n": 1}],
])

bloco("regel", "Die 7-10-Regel", falas=[
 ["Die Sieben-Zehn-Regel. Zivilschützer lernen sie seit dem Kalten Krieg.", {"c": "obj", "o": "kurve", "nn": 1, "h": "n", "t": "7 : 10", "tc": "y"}],
 ["Jedes Mal, wenn sich die Zeit seit der Explosion versiebenfacht, sinkt die Strahlung auf ein Zehntel.", {"c": "obj", "o": "kurve", "nn": 2, "h": "s"}],
 ["Stunde eins: hundert Prozent. Nach sieben Stunden: noch zehn Prozent.", {"c": "obj", "o": "kurve", "nn": 2, "h": "s"}],
 ["Nach neunundvierzig Stunden, also nach etwa zwei Tagen: ein Prozent.", {"c": "obj", "o": "kurve", "nn": 3, "h": "s"}],
 ["Und nach ungefähr zwei Wochen: ein Tausendstel.", {"c": "obj", "o": "kurve", "nn": 4, "h": "s"}],
 ["Deshalb ist der Anfang so gefährlich. Und deshalb ist Warten die stärkste Waffe, die ich habe.", {"c": "ben", "h": "s", "g": 0.8}],
 ["Die ersten Stunden entscheiden fast alles. Wer da draußen herumläuft, bekommt in kurzer Zeit den größten Teil seiner Dosis ab.", {"c": "lousa", "it": ["Stunde 1: 1.000", "Stunde 7: 100", "Stunde 49: 10", "Tag 14: 1"], "q": [0.05, 0.3, 0.55, 0.8], "mex": 1, "h": "p"}],
 ["Ich lege mich auf die Matratze in der Mitte des Kellers. Und ich warte.", {"c": "cama", "n": 1, "de": 1, "h": "p"}],
])

bloco("einrichten", "Stunde 3: Der beste Platz im Keller", falas=[
 ["Stunde drei. Ich nutze die Zeit, um den Keller einzurichten. Und auch das ist Physik.", {"c": "ben", "h": "n", "n": 1, "d": 3, "dose": "270 mSv/h"}],
 ["Nicht jede Ecke ist gleich gut. Die Wand zur Straße hat draußen nur Erde und dann freien Himmel mit Staub darauf.", {"c": "obj", "o": "haus", "staub": 0.8, "h": "p"}],
 ["Die Mitte des Kellers ist am weitesten von allen Außenwänden weg. Und über ihr liegt das ganze Haus.", {"c": "obj", "o": "haus", "staub": 0.8, "h": "s", "t": "MITTE", "tc": "g"}],
 ["Also kommt die Matratze in die Mitte. Und alles, was schwer ist, stelle ich an die Wand zur Straße.", {"c": "cama", "n": 1, "h": "n"}],
 ["Kisten mit Büchern. Wasserflaschen. Ein alter Sack Blumenerde. Jedes Kilo zwischen mir und draußen zählt.", {"c": "obj", "o": "livros", "h": "s"}],
 ["Wasser schirmt übrigens auch ab. Nicht so gut wie Beton, aber eine Reihe voller Flaschen ist besser als nichts.", {"c": "obj", "o": "schicht", "nn": 2, "mat": "WASSER", "h": "s"}],
 ["Nach einer Stunde Schleppen messe ich in der Mitte noch einmal. Der Wert ist etwas kleiner geworden. Es hat sich gelohnt.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "6", "cor": "y", "h": "s"}],
])

bloco("nacht", "Stunde 12: Die erste Nacht", falas=[
 ["Stunde zwölf. Die erste Nacht. Ich kann nicht schlafen.", {"c": "cama", "n": 2, "de": 1, "h": "m", "d": 12, "dose": "50 mSv/h"}],
 ["Jedes Mal, wenn ich mich umdrehe, frage ich mich: Ist mir schlecht? Habe ich Kopfschmerzen?", {"c": "ben", "h": "m", "n": 2}],
 ["Denn das ist das erste Zeichen einer hohen Dosis: Übelkeit und Erbrechen, schon wenige Stunden danach.", {"c": "lista", "tt": "ERSTE ZEICHEN", "it": ["-Übelkeit", "-Erbrechen", "-Schwäche"], "q": [0.2, 0.45, 0.7], "h": "m"}],
 ["Je früher sie kommen, desto höher war die Dosis.", {"c": "ben", "h": "p", "n": 2}],
 ["Mir ist nicht schlecht. Mir ist nur kalt. Und ich habe Angst. Das ist normal.", {"c": "ben", "h": "p", "n": 2, "g": 0.3}],
 ["Ich rechne, um ruhig zu werden. In den ersten zwölf Stunden habe ich hier unten etwa fünfzig Millisievert abbekommen.", {"c": "lousa", "it": ["Stunde 1 bis 12", "Keller: ≈ 50 mSv", "krank ab ≈ 1.000"], "q": [0.05, 0.45, 0.8], "mex": 1, "h": "p"}],
 ["Viel, für einen normalen Tag. Aber zwanzigmal weniger als die Grenze, ab der man krank wird.", {"c": "ben", "h": "s", "n": 1}],
])

bloco("stunde7", "Stunde 7: Klopfen an der Tür", tenso=1, falas=[
 ["Stunde sieben. Jemand klopft an die Kellertür.", {"c": "escuro", "k": 1, "h": "m", "d": 7, "dose": "100 mSv/h"}],
 ["Es ist Herr Kowalski aus dem Erdgeschoss. Er war draußen, als der Staub kam. Er will rein.", {"c": "ben", "h": "m", "n": 1}],
 ["Ich mache auf. Aber nicht einfach so.", {"c": "ben", "h": "p", "n": 1, "g": 0.5}],
 ["Der Staub sitzt jetzt auf seiner Jacke, in seinen Haaren, an seinen Schuhen. Und den will ich nicht hier unten haben.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "38", "cor": "r", "h": "m"}],
 ["Also: Jacke und Schuhe bleiben vor der Tür. Die Sachen kommen in einen Müllbeutel.", {"c": "obj", "o": "saco", "st": "KLEIDUNG", "h": "p"}],
 ["Dann wäscht er Hände, Gesicht und Haare. Mit Wasser und Shampoo, aber ohne Haarspülung. Die würde den Staub an die Haare binden.", {"c": "lista", "tt": "STAUB RUNTER", "it": ["+Kleidung raus", "+Schuhe raus", "+Haut waschen"], "q": [0.05, 0.3, 0.6], "h": "n"}],
 ["Danach zeigt mein Gerät wieder zweieinhalb Millisievert pro Stunde. Und da merke ich erst, was passiert ist.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "2,5", "cor": "y", "h": "s"}],
 ["Vor sechs Stunden waren es hier unten fünfundzwanzig. Draußen sind es jetzt nur noch hundert statt tausend.", {"c": "lousa", "it": ["Draußen: 100 mSv/h", "÷ 40", "Keller: 2,5 mSv/h"], "q": [0.05, 0.4, 0.75], "mex": 1, "h": "s"}],
 ["Die Regel stimmt. In sieben Stunden ist die Strahlung auf ein Zehntel gefallen.", {"c": "obj", "o": "kurve", "nn": 2, "h": "s"}],
 ["Herr Kowalski sitzt zitternd auf einer Kiste. Er hat Glück gehabt. Er war nur ein paar Minuten draußen.", {"c": "ben", "h": "p", "n": 1}],
])

bloco("jod", "Die Jodtabletten", falas=[
 ["Er fragt mich als Erstes: Hast du Jodtabletten?", {"c": "obj", "o": "jod", "h": "c", "d": 9}],
 ["Und hier glauben fast alle etwas Falsches.", {"c": "ben", "h": "c"}],
 ["Jodtabletten schützen nicht vor Strahlung. Nicht vor dem Staub. Nicht vor dem, was durch die Wände kommt.", {"c": "obj", "o": "jod", "h": "n", "t": "KEIN SCHUTZSCHILD", "tc": "r"}],
 ["Sie schützen nur ein einziges Organ: die Schilddrüse. Und nur vor radioaktivem Jod, das man einatmet oder isst.", {"c": "lista", "tt": "JODTABLETTE", "it": ["-Gegen Strahlung", "-Gegen Staub", "+Nur Schilddrüse"], "q": [0.1, 0.35, 0.65], "h": "n"}],
 ["In Deutschland sollen sie nur Menschen bis fünfundvierzig nehmen. Und Schwangere. Und erst, wenn die Behörden es sagen.", {"c": "obj", "o": "jod", "x45": 1, "h": "p"}],
 ["Über fünfundvierzig rät die Strahlenschutzkommission davon ab. Das Risiko von Nebenwirkungen ist dann höher als der Nutzen.", {"c": "obj", "o": "jod", "x45": 1, "h": "n"}],
 ["Herr Kowalski ist zweiundsechzig. Für ihn ist die beste Medizin dieselbe wie für mich: Beton und Zeit.", {"c": "ben", "h": "s", "g": 0.5}],
])

bloco("tag2", "Tag 2: Das Radio", falas=[
 ["Tag zwei. Ich drehe an der Kurbel. Das Radio rauscht. Dann eine Stimme.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "p", "rot": "TAG", "d": 2, "dose": "20 mSv/h"}],
 ["Bleiben Sie in Gebäuden. Verlassen Sie Keller und Schutzräume nicht, bis Sie dazu aufgefordert werden.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "n", "t": "IM GEBÄUDE BLEIBEN", "tc": "y"}],
 ["Das ist genau das, was die Zahlen auch sagen. Nach zwei Tagen ist die Strahlung draußen auf etwa ein Prozent gefallen.", {"c": "obj", "o": "kurve", "nn": 3, "h": "s"}],
 ["Ein Prozent von tausend ist zehn. Zehn Millisievert pro Stunde. Immer noch viel zu viel für einen Spaziergang.", {"c": "lousa", "it": ["1 % von 1.000", "= 10 mSv/h draußen", "Keller: 0,25"], "q": [0.05, 0.4, 0.8], "mex": 1, "h": "p"}],
 ["Hier unten sind es jetzt noch null Komma zwei fünf. Ich atme zum ersten Mal richtig durch.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "0,25", "cor": "g", "h": "s", "dose": "10 mSv/h"}],
])

bloco("essen", "Tag 2: Kann man das noch essen?", falas=[
 ["Am Abend von Tag zwei fragt Herr Kowalski: Können wir das Essen überhaupt noch essen?", {"c": "estoque", "h": "c"}],
 ["Die gute Nachricht: Strahlung macht Essen nicht selbst radioaktiv. Gefährlich ist nur der Staub, der darauf liegt.", {"c": "obj", "o": "lata", "cor2": "#3b78c2", "h": "s"}],
 ["Alles in geschlossenen Dosen, Gläsern und Packungen ist sicher. Man wischt die Dose außen ab, bevor man sie öffnet.", {"c": "lista", "tt": "ESSEN", "it": ["+Dosen, Gläser", "+Geschlossene Packungen", "-Offenes von draußen"], "q": [0.1, 0.4, 0.7], "h": "s"}],
 ["Was offen draußen lag, Obst vom Balkon oder Wasser aus der Regentonne, das bleibt draußen.", {"c": "ben", "h": "c", "g": 0.5}],
 ["Und Leitungswasser? Das, was schon vor dem Alarm in den Rohren war, ist sauber. Was danach kommt, weiß ich nicht. Also trinken wir nur aus Flaschen.", {"c": "obj", "o": "garrafa", "h": "n"}],
 ["Merk dir diesen Satz mit dem Wasser in den Rohren. Er wird an Tag sechs wichtig.", {"c": "ben", "h": "s", "a": 0.8}],
])

bloco("alltag", "Tag 3 bis 5: Alltag im Keller", falas=[
 ["Tag drei. Der Keller hat einen Rhythmus bekommen.", {"c": "ben", "h": "n", "d": 3}],
 ["Licht nur zwei Stunden am Abend, um die Batterien zu sparen. Zweimal am Tag Radio.", {"c": "obj", "o": "kurbel", "glow": 0.6, "h": "n"}],
 ["Der Eimer steht in der Ecke, mit Deckel und Müllbeutel. Jeden Abend kommt ein Löffel Kalk drauf, gegen den Geruch.", {"c": "obj", "o": "balde", "st": "WC", "h": "c"}],
 ["Mit zwei Leuten ist das ein Thema, über das keiner reden will. Aber es muss geregelt sein. Sonst gibt es Streit.", {"c": "ben", "h": "c", "g": 0.4}],
 ["Im Keller sind es zwölf Grad. Wir schlafen in Jacken.", {"c": "obj", "o": "thermo", "val": "12 °C", "pct": 0.4, "h": "p"}],
 ["Tag vier. Ich zähle die Wasserflaschen. Und mir wird schlecht. Diesmal nicht von der Strahlung.", {"c": "agua", "h": "m", "d": 4}],
 ["Ich hatte achtundzwanzig Liter für mich eingepackt. Jetzt sind wir zu zweit.", {"c": "lousa", "it": ["28 L : 2 Personen", "= 14 L pro Person", "= 7 Tage"], "q": [0.05, 0.4, 0.75], "mex": 1, "h": "m"}],
 ["Achtundzwanzig Liter durch zwei Personen sind sieben Tage. Nicht vierzehn.", {"c": "agua", "vz": 1, "h": "m"}],
 ["Am Ende von Tag fünf ist die Hälfte weg.", {"c": "agua", "vz": 1, "h": "p", "d": 5, "t": "NOCH 14 L", "tc": "r"}],
])

bloco("fehler", "Tag 6: Der Fehler, den ich fast gemacht hätte", tenso=1, falas=[
 ["Tag sechs. Und jetzt kommt der Moment, von dem ich dir am Anfang erzählt habe.", {"c": "ben", "h": "m", "n": 1, "d": 6, "dose": "3 mSv/h"}],
 ["Oben in meiner Wohnung stehen noch zwei Kisten Mineralwasser. Zwölf Liter. Drei Stockwerke über mir.", {"c": "obj", "o": "haus", "staub": 0.5, "h": "p", "t": "12 LITER", "tc": "b"}],
 ["Ich stehe schon an der Treppe. Die Hand an der Klinke.", {"c": "escuro", "k": 1, "h": "m"}],
 ["Und dann mache ich das, was ich vorher hätte tun sollen. Ich rechne.", {"c": "ben", "h": "c"}],
 ["Draußen sind es an Tag sechs etwa drei Millisievert pro Stunde. In der Wohnung, mit Fenstern und dünneren Decken, vielleicht ein Drittel davon.", {"c": "lousa", "it": ["Draußen: 3 mSv/h", "Wohnung: ≈ 1 mSv/h", "10 Minuten: ≈ 0,2 mSv"], "q": [0.05, 0.45, 0.8], "mex": 1, "h": "c"}],
 ["Zehn Minuten oben wären ungefähr null Komma zwei Millisievert. Ungefähr so viel wie zehn Röntgenbilder vom Brustkorb.", {"c": "obj", "o": "zahl", "val": "0,2 mSv", "sub": "10 MINUTEN OBEN", "h": "c"}],
 ["Das wäre kein Drama gewesen. Mein eigentlicher Fehler kam vorher.", {"c": "ben", "h": "p"}],
 ["Am Tag zwei war ich schon einmal fast oben. Da waren es draußen noch zehn Millisievert pro Stunde. Mehr als das Dreifache.", {"c": "obj", "o": "kurve", "nn": 3, "h": "m"}],
 ["Und der Staub lag frisch im Treppenhaus. Hereingetragen von Herrn Kowalski.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "38", "cor": "r", "h": "m"}],
 ["Die Regel ist brutal einfach: Wenn du schon raus musst, dann so spät wie möglich. Jeder Tag Warten macht es billiger.", {"c": "ben", "h": "s", "g": 0.8}],
 ["Und dann fällt mir etwas ein, das ich die ganze Zeit vor der Nase hatte.", {"c": "ben", "h": "s", "a": 0.9}],
])

bloco("boiler", "Wasser, das schon da war", falas=[
 ["In der Ecke des Kellers steht der Warmwasserspeicher des Hauses. Ein großer weißer Kessel.", {"c": "obj", "o": "barril", "h": "s", "t": "SPEICHER", "tc": "b"}],
 ["Da drin sind achtzig Liter. Sauberes Leitungswasser, das schon vor dem Alarm da drin war.", {"c": "obj", "o": "zahl", "val": "80 L", "sub": "IM SPEICHER", "h": "s"}],
 ["Strom aus, Zulauf zu, unten den Hahn auf. Und das Wasser läuft in den Eimer.", {"c": "obj", "o": "gota", "h": "s"}],
 ["Dazu kommen die Spülkästen der Toiletten im Erdgeschoss. Noch einmal neun Liter pro Stück.", {"c": "lista", "tt": "VERSTECKTES WASSER", "it": ["+Speicher|80 L", "+Spülkasten|9 L", "+Leitungen|ein paar L"], "q": [0.05, 0.45, 0.75], "h": "s"}],
 ["Achtzig Liter für zwei Personen sind zwanzig Tage. Das Wasserproblem ist gelöst.", {"c": "lousa", "it": ["80 L : 2 Personen", "= 40 L pro Person", "= 20 Tage"], "q": [0.05, 0.4, 0.75], "mex": 1, "h": "s"}],
 ["Ich hätte für Wasser beinahe die Treppe hochgehen wollen. Und das Wasser stand die ganze Zeit drei Meter neben mir.", {"c": "ben", "h": "s", "g": 0.6}],
])

bloco("tag7", "Tag 7: Eine Woche", falas=[
 ["Tag sieben. Eine Woche unter der Erde.", {"c": "ben", "h": "n", "d": 7, "dose": "2,5 mSv/h"}],
 ["Herr Kowalski will raus. Er sagt: Eine Woche reicht. Das Radio übertreibt.", {"c": "ben", "h": "c", "g": 0.4}],
 ["Ich zeige ihm die Zahlen. Draußen sind es jetzt etwa zwei Komma fünf Millisievert pro Stunde.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "2,5", "cor": "y", "h": "p", "t": "DRAUSSEN", "tc": "y"}],
 ["Ein ganzer Tag draußen wären sechzig Millisievert. Mehr als in meiner ganzen ersten Nacht hier unten.", {"c": "lousa", "it": ["2,5 mSv/h × 24 h", "= 60 mSv", "an einem Tag"], "q": [0.05, 0.45, 0.8], "mex": 1, "h": "p"}],
 ["Und wohin will er überhaupt? Die Geschäfte sind zu. Die Straßen sind leer. Alle anderen sitzen auch im Keller.", {"c": "ben", "h": "c"}],
 ["Er setzt sich wieder hin. Nicht wegen der Zahlen. Sondern weil draußen niemand ist.", {"c": "ben", "h": "p", "n": 1}],
])

bloco("husten", "Tag 8: Der Husten", tenso=1, falas=[
 ["Tag acht. In der Nacht hustet Herr Kowalski. Am Morgen hat er Fieber.", {"c": "cama", "n": 1, "h": "m", "d": 8}],
 ["Er sieht mich an und fragt leise: Ist das die Strahlung?", {"c": "ben", "h": "m", "n": 1}],
 ["Ich denke an die Minuten, die er am ersten Tag draußen war. Und ich rechne. Wieder einmal.", {"c": "ben", "h": "c", "n": 1}],
 ["Strahlenkrankheit beginnt mit Übelkeit und Erbrechen, oft schon in den ersten Stunden. Nicht mit Husten eine Woche später.", {"c": "lista", "tt": "STRAHLUNG ODER ERKÄLTUNG?", "it": ["-Übelkeit in Stunden", "+Husten nach Tagen", "+Fieber, Schnupfen"], "q": [0.1, 0.45, 0.75], "h": "p"}],
 ["Er war ein paar Minuten in Stunde eins draußen. Selbst bei tausend Millisievert pro Stunde wären das weniger als hundert gewesen.", {"c": "lousa", "it": ["5 Minuten × 1.000 mSv/h", "≈ 80 mSv", "krank ab ≈ 1.000"], "q": [0.05, 0.45, 0.8], "mex": 1, "h": "s"}],
 ["Das hier ist eine Erkältung. Zwölf Grad, feuchte Luft, zwei Männer auf engem Raum. Mehr nicht.", {"c": "obj", "o": "thermo", "val": "12 °C", "pct": 0.4, "h": "s"}],
 ["Ich gebe ihm meinen Schlafsack und die Hälfte meiner Haferflocken. Am Tag zehn ist das Fieber weg.", {"c": "ben", "h": "s", "g": 0.6}],
])

bloco("lichtschacht", "Tag 9: Der Lichtschacht", tenso=1, falas=[
 ["Tag neun. Es regnet. Ich höre es am Lichtschacht.", {"c": "obj", "o": "haus", "staub": 0.4, "h": "p", "d": 9, "dose": "1,5 mSv/h"}],
 ["Und am nächsten Morgen steigt mein Messgerät. Nicht überall. Nur in einer Ecke.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "0,4", "cor": "y", "h": "m"}],
 ["Genau unter dem Lichtschacht. Neben meiner Matratze.", {"c": "cama", "n": 1, "h": "m", "t": "LICHTSCHACHT", "tc": "r"}],
 ["Der Regen hat den Staub vom Hof gespült. Und er sammelt sich dort, wo das Wasser hinfließt. Im Lichtschacht, in den Dachrinnen, in den Pfützen.", {"c": "obj", "o": "haus", "staub": 0.8, "h": "p"}],
 ["Ein paar Kilo Erde liegen jetzt direkt vor dem kleinen Kellerfenster. Ohne Beton dazwischen.", {"c": "obj", "o": "schicht", "nn": 1, "mat": "NUR GLAS", "h": "m"}],
 ["Die Lösung ist wieder Physik. Abstand und Masse.", {"c": "ben", "h": "s"}],
 ["Ich schiebe die Matratze in die gegenüberliegende Ecke. Doppelter Abstand heißt nur noch ein Viertel der Strahlung von dort.", {"c": "lousa", "it": ["Abstand × 2", "Strahlung ÷ 4", "Abstand × 3: ÷ 9"], "q": [0.05, 0.45, 0.8], "mex": 1, "h": "s"}],
 ["Dann stapeln wir Sandsäcke vor das Fenster. Gefüllt mit Erde aus Blumenkübeln im Keller.", {"c": "obj", "o": "saco", "st": "ERDE", "h": "n"}],
 ["Neun Zentimeter Erde: die Hälfte. Achtzehn: ein Viertel. Nach einer Stunde Arbeit zeigt das Gerät wieder den alten Wert.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "0,04", "cor": "g", "h": "s"}],
])

bloco("licht", "Tag 11: Die letzte Batterie", falas=[
 ["Tag elf. Die Taschenlampe wird schwächer. Die letzte Batterie.", {"c": "escuro", "k": 1, "h": "p", "d": 11}],
 ["Ab jetzt gibt es Licht nur noch über die Kurbel. Eine Minute kurbeln, ein paar Minuten Licht.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "n"}],
 ["Herr Kowalski kurbelt. Ich lese vor. Ein altes Buch über Segelboote, das im Keller lag.", {"c": "obj", "o": "livros", "h": "s"}],
 ["Es ist absurd. Draußen ist die Welt stehen geblieben. Und wir lernen hier unten, was ein Klüver ist.", {"c": "ben", "h": "s", "g": 0.6}],
 ["Aber genau das hält uns zusammen. Wer etwas zu tun hat, rechnet nicht ständig die Tage bis zum Ende.", {"c": "ben", "h": "n", "n": 1}],
])

bloco("kopf", "Tag 10 bis 13: Warten", falas=[
 ["Tag zehn bis dreizehn. Das Schwerste an diesen Tagen ist nicht die Strahlung. Es ist das Nichtstun.", {"c": "ben", "h": "p", "d": 10}],
 ["Herr Kowalski erzählt mir sein ganzes Leben. Ich ihm meins. Wir spielen Karten mit einem Spiel, dem drei Karten fehlen.", {"c": "obj", "o": "livros", "h": "s"}],
 ["Jeden Morgen der gleiche Ablauf. Gerät an. Zahl aufschreiben. Mit der Regel vergleichen.", {"c": "obj", "o": "riscos", "nn": 11, "h": "n"}],
 ["Und jeden Morgen stimmt die Regel ungefähr. Das gibt mir mehr Ruhe als jede Durchsage.", {"c": "obj", "o": "kurve", "nn": 4, "h": "s"}],
 ["Kurze Frage an dich: Wärst du an Tag sechs für zwölf Liter Wasser nach oben gegangen? Ja oder nein?", {"c": "pergunta", "h": "n"}],
 ["Schreib es in die Kommentare. Ich bin gespannt, wie viele die Treppe genommen hätten.", {"c": "pergunta", "h": "s"}],
])

bloco("tag14", "Tag 14: Die Tür", falas=[
 ["Tag vierzehn. Das Radio sagt: Kurze Aufenthalte im Freien sind wieder möglich. Mit Maske und geschlossener Kleidung.", {"c": "obj", "o": "kurbel", "glow": 1, "h": "s", "d": 14, "dose": "1 mSv/h", "t": "KURZ RAUS", "tc": "g"}],
 ["Ich halte das Messgerät an den Spalt der Kellertür. Draußen etwa ein Millisievert pro Stunde.", {"c": "obj", "o": "visor", "r": "mSv/h", "val": "1", "cor": "y", "h": "n"}],
 ["Ein Tausendstel von dem, was in der ersten Stunde da draußen war. Genau wie die Regel es versprochen hat.", {"c": "obj", "o": "kurve", "nn": 4, "h": "s"}],
 ["Und was habe ich in den vierzehn Tagen hier unten abbekommen? Ich rechne es zusammen.", {"c": "ben", "h": "c"}],
 ["Rund neunzig Millisievert, fast alles davon in den ersten zwei Tagen. Draußen wären es in derselben Zeit mehrere Sievert gewesen.", {"c": "lousa", "it": ["Keller, 14 Tage: ≈ 90 mSv", "Draußen: mehrere Sv", "Unterschied: ≈ × 40"], "q": [0.05, 0.45, 0.8], "mex": 1, "h": "s"}],
 ["Neunzig Millisievert machen nicht krank. Sie erhöhen das Krebsrisiko etwas. Mehrere Sievert hätten mich umgebracht.", {"c": "obj", "o": "zahl", "val": "90 mSv", "sub": "STATT MEHRERE SIEVERT", "h": "s"}],
 ["Der ganze Unterschied zwischen diesen beiden Zahlen ist ein Keller. Und die Geduld, darin zu bleiben.", {"c": "ben", "h": "s", "g": 0.7}],
])

bloco("ende", "Was ich gelernt habe", falas=[
 ["Drei Dinge habe ich seitdem immer im Haus.", {"c": "lista", "tt": "FÜR DEN ALARM", "it": ["+Wasser für 10 Tage", "+Kurbelradio", "+Plan: wohin im Haus?"], "q": [2, 2, 2], "h": "s"}],
 ["Wasser für mindestens zehn Tage, so wie es das Bundesamt für Bevölkerungsschutz empfiehlt. Ein Radio, das ohne Strom läuft. Und einen Plan, wohin ich im Haus gehe, wenn die Sirene heult.", {"c": "lista", "tt": "FÜR DEN ALARM", "it": ["+Wasser für 10 Tage", "+Kurbelradio", "+Plan: wohin im Haus?"], "q": [0.05, 0.4, 0.7], "h": "s"}],
 ["Und das Wichtigste passt in einen Satz: Nach unten, in die Mitte, und dann warten.", {"c": "obj", "o": "haus", "staub": 0, "h": "s", "t": "UNTEN + MITTE + WARTEN", "tc": "g"}],
 ["Wenn du sehen willst, welche Krise Ben als Nächstes durchrechnet, abonnier den Kanal.", {"c": "fim", "tt": "14 TAGE", "sem": 1}],
 ["Herr Kowalski und ich gehen die Treppe hoch. Langsam. Mit dem Messgerät vorneweg.", {"c": "fim", "tt": "14 TAGE", "sem": 1}],
])

FATOS = [
 "7-10-Regel: Jedes Mal, wenn sich die Zeit seit der Detonation versiebenfacht, sinkt die Dosisleistung des Fallouts auf ein Zehntel (US Department of Homeland Security, CDP-Kurs AWR-923).",
 "Bedeutender Fallout erreicht den Boden kaum früher als 30 Minuten nach der Detonation (US DOT, Bericht zu Schutzbauten).",
 "Halbwertsdicke gegen Fallout-Gammastrahlung: ca. 6 cm Beton bzw. 9 cm verdichtete Erde (Fallout shelter, Wikipedia mit Quellen; Cresson Kearny).",
 "Akute Strahlenkrankheit ab ca. 1 Sv, ca. 4 Sv: schwere Strahlenkrankheit mit rund 50 % Todesfällen ohne Behandlung, ca. 7 Sv: tödlich (Spektrum Lexikon der Biologie).",
 "Jodtabletten: Ausgabe bis 100 km für alle bis 45 Jahre und Schwangere; über 45 rät die Strahlenschutzkommission ab; sie schützen nur die Schilddrüse vor radioaktivem Jod (BMUV-Merkblatt, Verbraucherzentrale).",
 "BBK: Vorrat für 10 Tage, 2 Liter Flüssigkeit pro Person und Tag.",
 "Nach Kontakt mit Fallout: Kleidung ablegen, Haut und Haare waschen, keine Haarspülung (US CDC, Decontamination).",
 "Eine Röntgenaufnahme des Brustkorbs: ca. 0,01 bis 0,03 mSv (Bundesamt für Strahlenschutz).",
 "Natürliche Strahlenexposition in Deutschland: im Mittel rund 2 mSv pro Jahr (Bundesamt für Strahlenschutz).",
 "Die Werte im Video (1.000 mSv/h in Stunde 1, Schutzfaktor 40) sind ein durchgerechnetes Beispiel, keine Prognose.",
]
FONTES = [
 "US DHS / CDP, AWR-923: The 7:10 Rule of Thumb",
 "US DOT (rosap.ntl.bts.gov): Shelter design, fallout arrival",
 "Wikipedia: Fallout shelter (halving thickness)",
 "OTA: The Effects of Nuclear War, Kapitel III (Zehntelwertdicken)",
 "Spektrum.de, Lexikon der Biologie: Bestrahlungssyndrom",
 "BMUV: Einnahme von Jodtabletten, Kurzinformation",
 "Verbraucherzentrale: Jod bei radiologischem oder nuklearem Notfall",
 "BBK: Vorsorgen für Krisen und Katastrophen",
 "US CDC: Self-decontamination after a radiation emergency",
 "BfS: Röntgendiagnostik, typische Strahlendosen",
 "BfS: Natürliche Strahlenbelastung in Deutschland",
]
EP = {"n": 7, "id": "bunker007-atomalarm", "pasta": "v07", "placa": "MINUTE",
      "titulos": ["Atomalarm: 14 Tage im Keller", "Fallout: Was die Strahlung Stunde für Stunde macht", "Atomalarm: Warum du 14 Tage unten bleiben musst"],
      "hospedeiro": "POVY Atombombe in 60 km Entfernung: 14 Tage im eigenen Keller (108 mil) · TAG NULL TV Atombombe um 13:12 (277 mil)",
      "gancho_desc": "Atomalarm, 80 Kilometer entfernt. Ben hat 30 Minuten, um seinen Keller für 14 Tage bereit zu machen. Stunde für Stunde, mit echten Zahlen: Wie stark schützt ein Keller wirklich? Wann sinkt die Strahlung? Und warum Jodtabletten nicht vor Fallout schützen.",
      "coment": "Wärst du an Tag 6 für 12 Liter Wasser nach oben gegangen?",
      "tags": "Atomalarm, Fallout, Atombombe, Keller, Schutzraum, 14 Tage überleben, 7-10-Regel, Strahlung, Jodtabletten, Notvorrat, Krisenvorsorge, Zivilschutz, Überleben, Survival Animation, Ben überlebt",
      "fatos": FATOS, "fontes": FONTES, "blocos": B}
json.dump(EP, open("/home/claude/ben/eps/ep07.json", "w"), ensure_ascii=False, indent=1)
pal = sum(len(f[0].split()) for b in B for f in b["falas"])
print("falas", sum(len(b["falas"]) for b in B), "palavras", pal, "≈ min", round(pal / 2.55 / 60, 1))
