# Offengelegt: Warum soll ich GitHub lernen?

Ausgabe vom 10. Dezember 2026 des Newsletters bitz. Diese Seite zeigt, woraus der Block "Offengelegt" am Ende der Ausgabe entstanden ist. Die Ausgaben liegen in einem privaten Repository, weil Entwürfe und Daten daneben liegen. Ein Skript schreibt diese Seite aus den Spuren dort, Stand 9. Dezember 2026.

## Der Block der Ausgabe

Den Text habe ich am 8. Dezember als Notiz selbst geschrieben. Claude Code hat ihn geordnet und korrigiert. Was Claude Code sonst getan hat (Modell Claude Fable 5.2):

- **Recherchiert:** Quellen und Zahlen zum Thema.
- **Gegliedert:** den Aufbau der Ausgabe, von mir bestätigt.
- **Geprüft:** Stil, Zahlen und Links. Der Link zu den Folien führte noch nicht zum Talk und ist korrigiert.
- **Vorgeschlagen:** 13 Änderungen nach einer Durchsicht auf Klarheit und Argumentation, darunter mehrere Sätze und ein Absatz. Ich habe alle gelesen und behalten.
- **Gebaut:** die Grafik, aus Code und meinen Commits bis zum 9. Dezember.
- **Übersetzt:** die englische Fassung, von mir durchgesehen.

Die Ideen, die Entscheidungen und das letzte Ja sind von mir.

## Die Commits

Jeder Commit sagt, wer die Arbeit gemacht hat: `Assisted-by` steht für Claude Code, `Human-authored` für mich, beide zusammen für gemischte Arbeit. An dieser Ausgabe sind es 17 Commits: 10 von Claude Code, 3 von mir, 4 gemischt. Modell: claude-fable-5-2.

| Datum | Commit | Wer |
|---|---|---|
| 2026-12-08 | feat(ausgabe): 2026-12-10-warum-github-lernen aus dem Entwurf 2026-12-08-warum-github-lernen.md | Lars |
| 2026-12-08 | feat(ausgabe): Recherche, Text und Grafik für Warum soll ich GitHub lernen | Lars und Claude Code |
| 2026-12-08 | chore(ausgabe): Antworten von Lars zur Recherche eingearbeitet | Lars und Claude Code |
| 2026-12-08 | feat(ausgabe): Grafik zählt auch die Arbeit für bitz | Claude Code |
| 2026-12-08 | feat(ausgabe): zwei Antworten ohne Gegenargument getrennt, Durchsicht des Textes | Lars und Claude Code |
| 2026-12-08 | feat(ausgabe): Vorschläge der Durchsicht eingearbeitet | Claude Code |
| 2026-12-08 | feat(ausgabe): mein System als Liste und Verweis auf den Talk | Claude Code |
| 2026-12-08 | feat(ausgabe): Ja am Prüfpunkt 5b, Zahlen nur ETH, Satz ohne Zahl | Lars und Claude Code |
| 2026-12-08 | docs(ausgabe): Prüfbericht der Stufe 6 | Claude Code |
| 2026-12-09 | feat(ausgabe): Daten vom 9. Dezember, Ja an den Stufen 6 und 7 | Claude Code |
| 2026-12-09 | feat(ausgabe): englische Fassung der Ausgabe vom 10. Dezember | Claude Code |
| 2026-12-09 | feat(ausgabe): Offengelegt in beiden Fassungen, doppeltes Wort | Claude Code |
| 2026-12-09 | feat(ausgabe): zwei Ergänzungen von Lars auch im deutschen Text | Claude Code |
| 2026-12-09 | chore(ausgabe): Ja an Stufe 8 und Freigabe der Ausgabe vom 10. Dezember | Claude Code |
| 2026-12-09 | chore(ausgabe): Buttondown Entwurf 2026-12-10-warum-github-lernen | Lars |
| 2026-12-09 | chore(ausgabe): Buttondown Entwurf 2026-12-10-warum-github-lernen (englisch) | Lars |
| 2026-12-09 | chore(ausgabe): Entwürfe in Buttondown, Publikum und Nummer 4 | Claude Code |

## Die Prüfpunkte

Nach jeder Stufe, die Claude Code macht, halte ich an und entscheide. Hier steht mein Urteil pro Stufe, ohne meine Worte dazu.

| Datum | Stufe | Urteil |
|---|---|---|
| 2026-12-08 | 4 Recherche | ja, mit Änderungen |
| 2026-12-08 | 5a Gliederung | ja |
| 2026-12-08 | 5b Text | ja |
| 2026-12-09 | 6 Prüfungen | ja, mit Änderungen |
| 2026-12-09 | 7 Grafiken | ja |
| 2026-12-09 | 6 Prüfungen | geändert |
| 2026-12-09 | 8 Übersetzung | geändert |
| 2026-12-09 | 8 Übersetzung | ja |
| 2026-12-09 | 9 Freigabe | ja |

## Meine Notiz vom 8. Dezember 2026, im Wortlaut

So sah der Text aus, bevor Claude Code daran gearbeitet hat. Nichts daran ist geändert, auch die Tippfehler nicht.

Eine Frage bleibt: Warum soll ich GitHub lernen?

Seit fast 10 Jahren nutze ich Git, ein System mit welchem sich Veränderungen an Dateien nachvollziehen lassen. Seit 10 Jahren versuche ich eine gute Antwort auf die Frage zu finden, warum genau es nun hilfreich ist dies zu lernen.

Meine Antworten über die Jahre waren vielfältig:

- Du kannst zu einer früheren Version deiner Dateien zurückkehren -> habe ich in 10 Jahren fast nie gemacht.
- Du kannst sehen wer, wann, warum, was gemacht hat -> ist heute eher eine Warnung, da Arbeitgeber:innen oder Markt-Kontrahenten damit auch analysieren können wie du arbeitest.
- Du kannst deine Arbeit öffentlich mit anderen teilen -> die Allerwenigsten wollen das, vor Allem in der Privatwirtschaft
- Du bekommst eine gratis Webseite -> Da gibt's auch andere, viel benutzerfreundliche Möglichkeiten
- Du kannst mit anderen gemeinsam an einem Projekt arbeiten -> Kann ich auch mit Google Drive, Dropbox, usw. und da muss ich nicht vergessen zu pushen
- Du kannst Aufgaben für deine Projekte dort ablegen wo sie relevant sind (eine Aufgabe an einen Ordner kleben -> GitHub issue tracker)
- gib mir ein paar zusätzliche Ideen

Seitdem agentische KI (Claude Code, Codex, etc.) in unserem Arbeitsalltag aufgetaucht ist, sind noch ein paar neue Antworten aufgetaucht:

- Ein:e KI-Agent:in kann die Schritte übernehmen, welche sich nach Mehraufwand anfühlen (Commit, Branch, Pull Request, etc.) 
- Du hast die gesamte Welt der Open Source Community zur Verfügung um deine eigenen Projekte darauf aufbauend mit anderen zu teilen
- Der KI-Agent ist nun dein Kollaborator, auch wenn du alleine arbeitest.
- Wenn KI Veränderungen an deinen Dateien macht, dann kannst du zu jede deiner Anweisungen (Prompts) genau sehen was der KI-Agent verändert hat
- gib mir ein paar zusätzliche Ideen

Und trotzdem: Die Fragen bleibt. Warum soll ich das lernen. Warum lohnt sich der Mehraufwand?

Seit Juli hat sich meine Aktivität auf GitHub in etwa verzehnfacht. Das heisst erstmal nicht unbedingt, dass ich produktiver war, aber da ich in diesem Zeitraum X Proposal, Y Workshops, Z Talks produziert habe, und damit viel Zeit mit anderen Menschen verbracht habe, zeigt sich für mich ganz eindeutig, dass mein System funktioniert.

Zwischen Mai/Juni und Juli hat sich 50% meiner Aktivität ausserhalb meiner Hauptarbeitszeiten bewegt. Das muss ich unbedingt weiter hinterfragen, aber was ich jetzt schon sagen kann, ist dass ich in diesem 50% nicht am Laptop sitze, nicht mehr in die Tastatur tippe, sondern Wäsche wasche, koche, und Zeit mit meinen Kindern verbringe. Es braucht mich immernoch ab und zu, um über mein Handy Entscheidungen zu treffen, die mir über die Remote Control zu meinem Laptop präsentiert werden, jedoch habe ich da früher zum 20. die SRF Nachrichten-Seite geöffnet um den Drang nach Dopamin über das Handy zu befriedigen. Ich habe nicht das Gefühl, dass mich die Entscheidungen mehr kosten, im Gegenteil, sie helfen mir beruflich vorwärst zu kommen. 

Was gehört noch mir? Was habe ich noch generiert?

Wenn all meine Ideen durch KI umgesetzt werden, was habe ich dann noch dazu beigetragen? Und wie zeige ich das? Die sind Fragen die mich zunehmend beschäftigen und welche sowohl in der Wissenschaft, als auch in der öffentlichen Verwaltung von grosser Bedeutung sind. Ich glaube auch in der Privatwirtschaft wird es in der Zukunft wichtiger werden zu zeigen, was Du gemacht hast, wenn Alle Alles können und man nicht mehr weiss wieviel Aufwand, Zeit, kritische Gedanken und intellektuelle Auseinadersetzung zwischen einem Prompt und einem Ergebnis oder Produkt stehen. Noch nutzen weitaus weniger als 1 Person in 1000 die aussergewöhnlichen und transformierenden Möglichkeiten agentischer KI, aber das wird sich ändern und an dem Punkt an dem wir mit Inhalten und Angeboten einzelner Personen überflutet werden, wird die Frage nachdem was darin noch du als Mensch bist, wieder wichtiger. Human Connection bleibt uns und ironischerweise gibt uns ein hoch-technisches Werkzeug wie Git und GitHub die Möglichkeit zu zeigen was wir als Mensch zu unseren Angeboten beitragen haben. 

Dieser Newsletter Eintrag ist ein Einblick in meine Gedanken über die Zukunft unseres Beitrags. Ich werde die einzelnen Themen in weiteren Ausgaben vertiefend behandeln und im Jahr 2027 neue Angebote generieren, die euch helfen die Frage nach dem "Warum soll ich GitHub lernen?" zu beantworten.

## Die Vorschläge von Claude Code

Claude Code hat den Text auf Klarheit, Argumentation und Zusammenhang gelesen. Das ist die Liste der Vorschläge, im Wortlaut. Ich habe entschieden, welche in den Text kommen.

### Durchsicht: Warum soll ich GitHub lernen?

Am 8. Dezember 2026, auf Wunsch von Lars: Klarheit, Argumentation und Zusammenhang. Gelesen ist der Stand nach seinen Änderungen und den zwei eingearbeiteten TODOs. Kein Skill der Pipeline deckt diese Durchsicht ab; `stimme` prüft Regeln und Stimme, `pruefung` prüft Fakten, Links und wo fünf Leser:innen aufhören zu lesen. Nichts hiervon ist im Text geändert. Jeder Punkt ist ein Vorschlag für Lars.

#### Der Gang des Arguments

1. Frage: Warum soll ich GitHub lernen?
2. Acht Antworten aus zehn Jahren, sechs mit Einwand, zwei ohne.
3. Sieben neue Antworten seit den KI-Agenten, alle ohne Einwand.
4. "Und trotzdem: Die Frage bleibt."
5. Mein System seit Juli, mit Zahlen und Grafik.
6. Was gehört noch mir, und wie zeige ich das.
7. Antwort: Git und GitHub zeigen, was wir als Mensch beigetragen haben.

#### Argumentation

- **A1 Warum die Frage bleibt, steht nicht da.** Nach Schritt 3 hat der Text neun Antworten ohne Einwand. Der Satz "Und trotzdem: Die Frage bleibt" kommt ohne Grund. Ein Satz fehlt, der sagt, warum diese Antworten nicht reichen, zum Beispiel weil sie sagen, was das Werkzeug kann, und nicht, warum sich der Mehraufwand für jemanden lohnt, der noch nicht angefangen hat. Seit den zwei TODOs ist die Lücke grösser, weil nun auch zwei alte Antworten stehen bleiben.
- **A2 Dieselbe Eigenschaft ist oben Warnung und unten Antwort.** Oben: "Du kannst sehen, wer wann warum was gemacht hat" ist "eher eine Warnung". Unten: Git und GitHub geben die Möglichkeit zu zeigen, was du beigetragen hast. Beides ist dasselbe Protokoll. Der Text sagt das nicht, und wer genau liest, sieht einen Widerspruch. Ein Satz im letzten Teil, der die Warnung von oben aufnimmt, macht daraus die Wendung der Ausgabe.
- **A3 Die Antwort am Schluss wird behauptet, nicht gezeigt.** Wie Git zeigt, was von dir ist, steht nirgends. Aus dem Entwurf vom 1. Dezember passt das Beispiel in zwei Sätzen: die Gliederung eines Talks als deine committen, bevor die KI-Agenten daran arbeiten, und in den Commits steht "Assisted-by", wo ein Agent geholfen hat.
- **A4 Öffentlich teilen und öffentliches Portfolio.** Der dritte Einwand sagt, die Allerwenigsten wollen ihre Arbeit öffentlich teilen. Die Antwort ohne Gegenargument ist ein öffentliches Portfolio. Der Einwand von oben trifft auch sie. Entweder ein Halbsatz dazu, für wen das Portfolio zählt, oder das Portfolio rückt zurück zu den Antworten mit Einwand.
- **A5 Vom System zur Frage fehlt die Brücke.** Der Teil "Mein System seit Juli" sagt nicht, was das System ist, und nicht, was es mit GitHub zu tun hat. Ein Satz am Anfang reicht: Alle Arbeit liegt in Repositories auf GitHub, und die KI-Agenten arbeiten dort.
- **A6 "Daran zeigt sich, dass mein System funktioniert".** Der Schluss von Proposals, Workshops und Talks auf das System ist deine Einschätzung. Der Satz davor sagt selbst, dass mehr Aktivität nicht mehr Produktivität heisst. Das ist ehrlich und kann so bleiben. "Ganz eindeutig" ist stärker als der Beleg.
- **A7 Zwei Vergleiche nebeneinander.** Der Faktor fünf vergleicht mit den Monaten vor der Auszeit, die Grafik mit Mai und Juni. Leser:innen wissen nicht, was die Auszeit war und warum Mai und Juni ein eigener Zeitraum sind. Ein Halbsatz: drei Monate unbezahlter Urlaub von Februar bis April.
- **A8 Die Daten sagen nicht, wo du warst.** "In dieser Zeit sitze ich nicht am Laptop" ist deine Auskunft, die Commits zeigen es nicht. Der Satz "Das muss ich unbedingt weiter hinterfragen" deckt das ab, sein "Das" zeigt aber auf nichts Bestimmtes.

#### Zusammenhang

- **Z1 "Human Connection bleibt uns" steht allein.** Der Satz davor handelt von der Flut an Inhalten, der Satz danach von Git. Die Verbindung zwischen Menschen ist im Text sonst nur einmal da, bei "viel Zeit mit anderen Menschen verbracht". Ein Bezug darauf würde den Satz tragen.
- **Z2 Aktivität und Commits.** Der Text sagt "Aktivität auf GitHub", die Grafik "Commits". Für Leser:innen sind das zwei Dinge. Einmal sagen, dass ein Commit eine gespeicherte Änderung ist und die Aktivität daran gemessen wird.
- **Z3 Die Leserfrage passt zum Text.** Drei der vier Antworten zum Klicken kommen im Text vor. "Mit anderen zusammenarbeiten" hat oben einen Einwand erhalten; das ist in Ordnung, die Antwort zeigt dann, ob der Einwand zieht.
- **Z4 Der letzte Absatz.** "Neue Angebote schaffen" bleibt unbestimmt. Der Hinweis auf gitklar steht erst unter "Weiterlesen". Ein Wort dazu im letzten Absatz würde beides verbinden.

#### Klarheit

- **K1 Begriffe ohne Erklärung.** Für Leser:innen ohne Git: Commit, Branch, Pull Request, pushen, Issue, Issue Tracker, Open Source Community, Prompt, Remote Control, agiler CV. Erklärt sind Git und GitHub. Am meisten zählen "pushen" in der ersten Liste und "Commit, Branch, Pull Request" in der zweiten, weil sie früh kommen. Die Regel 11 verlangt einen Halbsatz beim ersten Mal.
- **K2 Die zwei Listen sind lang.** Bis zum ersten eigenen Erlebnis vergehen etwa 370 Wörter Aufzählung. Die erste Liste trägt, weil jeder Punkt einen Einwand hat. Die zweite hat sieben Punkte ohne Gegenstimme und liest sich wie eine Liste von Funktionen. Vier Punkte würden reichen, der Rest kann in die Ausgaben, die vertiefen.
- **K3 "Remote Control zu meinem Laptop".** Wer Claude Code nicht kennt, versteht den Satz nicht. Vorschlag: sagen, was passiert (der KI-Agent auf dem Laptop stellt mir eine Frage, ich beantworte sie am Handy).
- **K4 Der Einstieg ist klar.** Frage, zehn Jahre, die Suche nach der Antwort. Nichts zu ändern.
- **K5 Rhetorische Fragen.** "Was gehört noch mir? Was habe ich noch generiert?" und die zwei folgenden sind vier Fragen hintereinander. Sie sind der Kern des Teils und sollen bleiben; zwei statt vier wären stärker.

#### Die drei Punkte, die am meisten bringen

1. A2 und A3 zusammen: die Warnung von oben am Schluss aufnehmen und mit dem Beispiel der Gliederung zeigen, wie Git zeigt, was von dir ist.
2. A1: ein Satz, warum die Frage trotz der Antworten bleibt.
3. A5: ein Satz, was "mein System" ist.

---

Wie ich den Einsatz von KI im ganzen System festhalte, steht in [disclosure.md](../disclosure.md).
