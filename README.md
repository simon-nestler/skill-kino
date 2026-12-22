# Skill-Kino

Spielt einen KI-Chat aus einer Markdown-Datei im Browser ab: mit Denkschritten, Werkzeugen, Agenten und Kommentaren.

## Neues Beispiel

1. Chat als `beispiele/mein-skill.md` ablegen (Dateiname ohne Umlaute und Leerzeichen).
2. Den Namen in `beispiele/index.json` ergänzen: `["klartext", "mein-skill"]`.
3. Aufrufen: `…/?chat=mein-skill`

Zum Testen am eigenen Rechner `index.html` doppelklicken und die Markdown-Datei ins Fenster ziehen.

## Aus einem anderen Repo abspielen

Skills und Beispiele können in ihrem eigenen Repo bleiben. Dort liegt nur die Markdown-Datei, das Kino lädt sie direkt von GitHub:

1. Im anderen Repo `beispiele/mein-skill.md` ablegen. Das Repo muss öffentlich sein, GitHub Pages braucht es nicht.
2. Den Link in die README des Skills setzen:

```markdown
[▶ Beispiel ansehen](https://simon-nestler.github.io/skill-kino/?repo=REPO-NAME&chat=mein-skill)
```

- Liegt die Datei woanders, kommt der Pfad ohne `.md` in den Link: `&chat=skills/klartext/demo`
- Soll das Beispiel auch in der Übersicht stehen, kommt es mit Repo-Namen in `beispiele/index.json`: `["klartext", "REPO-NAME:mein-skill"]`
- Erlaubt sind nur Repos der Konten, die in `index.html` unter `KONTEN` stehen. So kann niemand fremde Inhalte unter dieser Adresse zeigen. Ein anderes Konto wird dann so aufgerufen: `?repo=konto/repo&chat=…`
- Nach einer Änderung zeigt GitHub manchmal noch einige Minuten die alte Fassung.

Wer ein eigenes Kino möchte, kopiert dieses Repo und schaltet GitHub Pages ein.

## Aufbau der Markdown-Datei

````markdown
---
titel: Vom Amtsdeutsch zum Klartext
beschreibung: Ein Satz für die Übersicht
hinweis: Optional, steht auf der Startansicht
skill: https://github.com/NAME/REPO/tree/main/klartext
ki: chatgpt
modell: GPT-5.5
datum: 2026-12-22
echt: ja
warnung: ab18, aufwuehlend
warnung_text: Optional, ein bis zwei Sätze dazu, was kommt
---

:::kapitel Der Auftrag

# Mensch
Der Prompt.

:::kommentar Überschrift {einsteiger}
Dieser Kommentar erscheint nur für Einsteiger (und bei „Alle Kommentare“).
:::

# Claude

:::denken 6 Sekunden nachgedacht
Der Denkprozess.
:::

:::werkzeug Skill gelesen: SKILL.md {offen}
Was das Werkzeug geliefert hat.
:::

:::agent Faktenprüfung | Vergleicht Fristen mit dem Original
Ergebnis des ersten Agenten.
:::

:::agent Erstleser | Liest nur den neuen Text
Ergebnis des zweiten Agenten.
:::

Die Antwort, ganz normales Markdown.

:::datei ergebnis.md
Inhalt der Datei.
:::
````

- Jeder Block endet mit einer Zeile `:::`. Nur `:::kapitel`, `:::spur` und `:::zusammen` stehen allein.
- `{offen}` lässt Denkprozess, Werkzeug oder Datei aufgeklappt.
- `{einsteiger}` und `{profis}` sind frei wählbare Zielgruppen. Mehrere mit Komma trennen. Ohne Angabe sehen alle den Kommentar.
- Agenten, die direkt aufeinander folgen, laufen parallel.
- Statt `# Mensch` geht auch `# Human`, statt `# Claude` auch `# Assistant` oder `# KI`.

### Felder im Kopf

Pflicht ist nur `titel`. Alte Dateien laufen unverändert weiter.

| Feld | Werte | Wirkung |
|---|---|---|
| `ki` | `claude`, `chatgpt`, `gemini`, `copilot`, `grok`, `lechat`, `deepseek`, `perplexity`, `meta-ai` | Farben und Formen erinnern an diese KI, ihr Name steht über den Antworten. Ohne Angabe bleibt der bisherige Stil |
| `modell` | freier Text | steht über dem Film |
| `datum` | `JJJJ-MM-TT` | Tag der Aufnahme |
| `echt` | `ja` oder `nein` | „Echter Durchlauf mit …“ oder „Nachgestellt“ |
| `warnung` | `ab18`, `aufwuehlend` oder beide mit Komma | gelber Hinweis vor dem Start, der bestätigt werden muss |
| `warnung_text` | freier Text | ersetzt den Standardtext im Hinweis |

Für einen Vergleich zweier KIs kommen beide in den Kopf: `ki: chatgpt, claude`. Die erste Spur bekommt dann den ersten Stil, die zweite Spur den zweiten.

Die Stile verwenden keine Logos, Bilder oder Schriften der Anbieter. Unter jedem Film mit `ki` steht: „Darstellung nachempfunden. Kein Angebot von …“

### Datei prüfen

`python3 pruefen.py beispiele/mein-skill.md` meldet vergessene Blockenden, unbekannte Felder und fehlende Angaben.

## Zwei Verläufe nebeneinander

Derselbe Prompt, einmal ohne und einmal mit Skill. Beide Spuren laufen gleichzeitig:

```markdown
# Mensch
Der gemeinsame Prompt.

:::spur Ohne Skill
Die Antwort ohne Skill.

:::spur Mit Skill
:::denken
Auch Denkprozess, Agenten, Dateien und Kommentare gehen in einer Spur.
:::
Die Antwort mit Skill.

:::zusammen

:::kommentar Was ist anders?
Steht in voller Breite unter beiden Spuren.
:::
```

- `:::spur` beginnt eine Spur, die nächste `:::spur` die zweite. `:::zusammen` (oder ein neues Kapitel) beendet den Vergleich.
- In einer Spur gehört Text automatisch zu Claude. Rückfragen gehen wie sonst mit `# Mensch`.
- Auf schmalen Bildschirmen wird zwischen den Spuren umgeschaltet.

## Kapitelseiten für ein Buch

Ein Repo mit Skills zu einem Buch bekommt eine Übersicht und je Kapitel eine Seite: oben der Film, darunter die Skills zum Kopieren.

| Adresse | Zeigt |
|---|---|
| `?buch=REPO-NAME` | Übersicht aller Kapitel |
| `?buch=REPO-NAME&kapitel=10` | Kapitelseite |
| `?buch=REPO-NAME&seite=anleitung` | eine Textseite, zum Beispiel die Anleitung |

Das Repo muss öffentlich sein. Es enthält:

- `buch.json` mit `titel`, `untertitel`, `autor`, `kapitel_gesamt`, `seiten` (Name → Markdown-Datei) und `kapitel` (Liste mit `nummer`, `ordner`, `titel`, `denkfehler`, `skills` und `filme` als Anzahl)
- je Kapitelordner eine `kapitel.json` mit `titel`, `denkfehler`, `prueffrage`, `worum` und `skills`
- je Skill einen Ordner mit `SKILL.md`, `prompt.txt` und den Filmen unter `beispiele/`

Ein Skill in `kapitel.json`:

```json
{
  "ordner": "der-abschied",
  "titel": "Der Abschied",
  "dauer": "ca. 10 Minuten",
  "kurz": "Ein Satz dazu, was passiert.",
  "warnung": "aufwuehlend",
  "filme": ["abschied-claude"]
}
```

`filme` nennt die Dateien in `beispiele/` ohne `.md`. Ist die Liste leer, steht auf der Seite „Film folgt“. Optional sind `voraussetzung`, `prompts` (weitere Texte mit eigenem Kopierknopf), `getrennt` (nur diese einzelnen Texte anbieten) und `film_bei` (der Film liegt bei einem anderen Skill). Eine `warnung` hier gilt auch dann, wenn sie in der Filmdatei fehlt.

**Vorschau am eigenen Rechner:** Beide Repos nebeneinander in einen Ordner legen, dort `python3 -m http.server` starten und `http://localhost:8000/skill-kino/?buch=REPO-NAME` öffnen. So lassen sich auch private Repos ansehen.

## Zusätze für den Link

| Zusatz | Wirkung |
|---|---|
| `&repo=REPO-NAME` | Lädt das Beispiel aus einem anderen Repo |
| `&fuer=einsteiger` | Zeigt nur Kommentare für diese Zielgruppe (`aus` blendet alle aus) |
| `&start=1` | Startet sofort |
| `&auto=1` | Hält bei Kommentaren nicht an |
| `&embed=1` | Ohne Kopfzeile, zum Einbetten per `<iframe>` |
| `&warnung=ab18,aufwuehlend` | Zeigt den Warnhinweis, auch wenn er in der Datei fehlt |

## Verwendet

[Font Awesome Free](https://fontawesome.com) (Icons, CC BY 4.0) und [marked](https://marked.js.org) (MIT). Beides steckt in `index.html`. Nur Beispiele und Bücher aus anderen Repos lädt die Seite von `raw.githubusercontent.com`. Dies ist kein Angebot von Anthropic.
