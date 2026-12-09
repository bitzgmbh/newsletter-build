# 0041 Eine öffentliche Seite pro Ausgabe zur Offenlegung

- Frage: Wohin führt der Link im Block "Offengelegt" (0040), damit Leser:innen nachprüfen können, was der Block über eine Ausgabe sagt?
- Optionen: der Link auf `disclosure.md` wie bisher; eine Seite pro Ausgabe in diesem Repository, aus den Spuren erzeugt; das Repository der Ausgaben öffentlich machen.
- Wahl: eine Seite pro Ausgabe in `offenlegung/<Ordner der Ausgabe>.md`, englisch mit `-en`. `skills/offenlegung/seite.py` schreibt sie aus den Spuren im privaten Repository: der Block, die Commits der Ausgabe mit Datum, Betreff und wer die Arbeit gemacht hat, die Prüfpunkte mit meinem Urteil. Meine Worte an einem Prüfpunkt stehen nie auf der Seite. Meine eigene Notiz und die Vorschläge einer Durchsicht kommen im Wortlaut dazu, wenn ich das für die Ausgabe entscheide. `offenlegung.R` verlinkt die Seite, sobald sie existiert, mit dem Linktext "So ist diese Ausgabe entstanden"; ohne Seite bleibt der Link auf `disclosure.md`.
- Warum: `disclosure.md` erklärt das System und zeigt keine einzelne Ausgabe. Die Ausgabe vom 10. Dezember 2026 sagt, mit Git lasse sich prüfen, was mein Beitrag war, und der Link löste das nicht ein. 0040 nennt denselben Mangel: Nichts liess sich nachprüfen, weil das Repository der Ausgaben privat ist. Das Repository bleibt privat, weil Entwürfe und Daten daneben liegen.
- Anlass: meine Durchsicht des Entwurfs der Ausgabe 2026-12-10-warum-github-lernen am 9. Dezember 2026. Für diese Ausgabe gewählt: Prüfpunkte mit Urteil, meine Notiz vom 8. Dezember und die Vorschläge der Durchsicht.
- Offen: Seiten für die Ausgaben vor dem 10. Dezember; die Seite auf der eigenen Website, sobald es sie gibt (0022, 0023).
- Ändert: 0040 (der Link des Blocks).
- Datum: 2026-12-09
