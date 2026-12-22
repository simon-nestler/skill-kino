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
- Statt `# Mensch` geht auch `# Human`, statt `# Claude` auch `# Assistant`.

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

## Zusätze für den Link

| Zusatz | Wirkung |
|---|---|
| `&repo=REPO-NAME` | Lädt das Beispiel aus einem anderen Repo |
| `&fuer=einsteiger` | Zeigt nur Kommentare für diese Zielgruppe (`aus` blendet alle aus) |
| `&start=1` | Startet sofort |
| `&auto=1` | Hält bei Kommentaren nicht an |
| `&embed=1` | Ohne Kopfzeile, zum Einbetten per `<iframe>` |

## Verwendet

[Font Awesome Free](https://fontawesome.com) (Icons, CC BY 4.0) und [marked](https://marked.js.org) (MIT). Beides steckt in `index.html`. Nur Beispiele aus anderen Repos lädt die Seite von `raw.githubusercontent.com`. Dies ist kein Angebot von Anthropic.
