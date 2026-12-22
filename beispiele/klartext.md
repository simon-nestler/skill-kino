---
titel: Vom Amtsdeutsch zum Klartext
beschreibung: Der Skill „klartext“ überarbeitet einen Absatz für die Website einer Stadt und findet dabei eine Lücke im Original.
hinweis: Nachgestelltes Demo-Beispiel. Skill, Stadt und Text sind erfunden.
---

:::kapitel Der Auftrag

# Mensch

/klartext Der Absatz soll morgen auf unsere Website. Kannst du ihn verständlich machen?

> Die Inanspruchnahme des Bewohnerparkausweises setzt die Vorlage eines Nachweises über die mit Hauptwohnsitz erfolgte Anmeldung im betreffenden Quartier voraus. Die Antragstellung hat spätestens 14 Tage vor Ablauf der Gültigkeit zu erfolgen; bei Fristversäumnis ist eine Neubeantragung erforderlich.

:::kommentar Was ist /klartext? {einsteiger}
Ein *Skill* ist eine Anleitung in einer Textdatei. Mit dem Schrägstrich rufst du sie auf. Claude liest sie und arbeitet danach.
:::

:::kommentar Kurzer Prompt {profis}
Im Prompt steht kein Wort zu Stil oder Zielgruppe. Beides liegt im Skill und muss nicht jedes Mal neu getippt werden.
:::

# Claude

:::denken 6 Sekunden nachgedacht
Zwei Sätze, vier Informationen: Wer bekommt den Ausweis, welcher Nachweis, welche Frist, was passiert danach.

Moment, die Frist. „Vor Ablauf der Gültigkeit“ passt nur zu einem Ausweis, den es schon gibt. Für den ersten Antrag ergibt das keinen Sinn. Das darf ich nicht glattbügeln, das muss ich fragen.
:::

:::werkzeug Skill gelesen: klartext/SKILL.md {offen}
```markdown
1. Sprich die Menschen mit „Sie“ an.
2. Ein Satz, ein Gedanke.
3. Ändere nie Fristen, Beträge oder Bedingungen.
4. Ist das Original unklar: nachfragen, nicht raten.
5. Lass zwei Agenten gegenlesen.
```
:::

:::kommentar Regel 4 macht den Unterschied
Ohne diese Zeile bekämst du vermutlich einen schönen Text. Mit ihr bekommst du eine Rückfrage. Achte auf das Ende der Antwort.
:::

:::kapitel Zwei Agenten lesen gegen

:::agent Faktenprüfung | Vergleicht Fristen und Bedingungen mit dem Original
Frist und Nachweis stimmen. **Offen:** Das Original sagt nicht, ob die 14 Tage auch für den ersten Antrag gelten.
:::

:::agent Erstleser | Liest nur den neuen Text, ohne das Original
Verstanden. Ich weiß, was ich mitbringen muss und bis wann.
:::

:::kommentar Warum zwei? {profis}
Der Erstleser kennt das Original nicht. Er kann also nichts in den Text hineinlesen, was dort gar nicht steht.
:::

Hier ist die neue Fassung:

> **Bewohnerparkausweis**
>
> Sie wohnen im Quartier und sind hier mit Hauptwohnsitz gemeldet? Dann können Sie einen Bewohnerparkausweis bekommen. Bringen Sie dafür Ihre Meldebestätigung mit.
>
> Ihr Ausweis läuft bald ab? Verlängern Sie ihn spätestens 14 Tage vorher. Danach müssen Sie ihn neu beantragen.

| Vorher | Nachher |
|---|---|
| Inanspruchnahme | bekommen |
| Vorlage eines Nachweises | Bringen Sie Ihre Meldebestätigung mit |
| bei Fristversäumnis | Danach |

Zwei Stellen musst du klären, bevor das online geht:

1. Gilt die Frist von 14 Tagen *nur* für die Verlängerung? So habe ich es verstanden, im Original steht es nicht.
2. Reicht die Meldebestätigung als Nachweis? Das Original lässt offen, welches Dokument gemeint ist.

:::kapitel Die Rückfrage

# Mensch

Stimmt beides: Die Frist gilt nur für die Verlängerung, die Meldebestätigung reicht. Mach mir bitte eine Datei daraus.

# Claude

:::datei bewohnerparkausweis.md {offen}
## Bewohnerparkausweis

Sie wohnen im Quartier und sind hier mit Hauptwohnsitz gemeldet? Dann können Sie einen Bewohnerparkausweis bekommen. Bringen Sie dafür Ihre Meldebestätigung mit.

Ihr Ausweis läuft bald ab? Verlängern Sie ihn spätestens 14 Tage vorher. Danach müssen Sie ihn neu beantragen.
:::

Die Datei ist fertig. Am Text habe ich nichts mehr geändert, deine Antworten haben beide Annahmen bestätigt.

:::kommentar Und jetzt du
Geh mit dem Pfeil zurück zum ersten Prompt und kopiere ihn. Welcher Absatz auf deiner Website hätte ihn nötig?
:::
