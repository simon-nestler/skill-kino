"""Prüft eine Kino-Datei: python3 pruefen.py beispiele/mein-chat.md
Fehler verhindern, dass der Film richtig läuft (Rückgabewert 1). Hinweise sind Empfehlungen."""
import re, sys
from datetime import date
BLOCK = {'denken','werkzeug','agent','datei','kommentar'}
ALLEIN = {'kapitel','spur','zusammen'}
KIS = {'claude','chatgpt','gemini','copilot','grok','lechat','deepseek','perplexity','meta-ai'}
WARNUNGEN = {'ab18','aufwuehlend'}
hinweise = []
zaun, offen, wer, fehler, n = '', None, '', [], {}
text = open(sys.argv[1], encoding='utf-8').read()
kopf = re.match(r'---\n.*?\n---\n', text, re.S)
if not kopf: fehler.append('Kopf mit titel fehlt')
meta = {}
if kopf:
    for l in kopf.group(0).split('\n'):
        m = re.match(r'([\wäöüß-]+):\s*(.*)$', l, re.I)
        if m: meta[m[1].lower()] = m[2].strip().strip('"\'')
    liste = lambda k: [x.strip().lower() for x in re.split('[,;]', meta.get(k, '')) if x.strip()]
    if not (meta.get('titel') or meta.get('title')): fehler.append('Kopf: titel fehlt')
    for x in liste('ki'):
        if x not in KIS: fehler.append(f'Kopf: ki „{x}“ kenne ich nicht. Erlaubt: {", ".join(sorted(KIS))}')
    for x in liste('warnung'):
        if x not in WARNUNGEN: fehler.append(f'Kopf: warnung „{x}“ kenne ich nicht. Erlaubt: ab18, aufwuehlend')
    if meta.get('warnung_text') and not liste('warnung'): fehler.append('Kopf: warnung_text wirkt nur zusammen mit warnung')
    if 'echt' in meta and meta['echt'].lower() not in ('ja', 'nein'): fehler.append('Kopf: echt muss ja oder nein sein')
    if meta.get('datum'):
        try:
            if not re.fullmatch(r'\d{4}-\d\d-\d\d', meta['datum']): raise ValueError
            if date.fromisoformat(meta['datum']) > date.today(): fehler.append('Kopf: datum liegt in der Zukunft')
        except ValueError: fehler.append('Kopf: datum als JJJJ-MM-TT schreiben, zum Beispiel 2026-12-22')
    if meta.get('echt', '').lower() == 'ja':
        for k in ('ki', 'modell', 'datum'):
            if not meta.get(k): fehler.append(f'Kopf: Bei echt: ja fehlt {k}')
    elif 'echt' not in meta: hinweise.append('Kopf: echt fehlt, der Film sagt dann nicht, ob er ein echter Durchlauf ist')
start = kopf.group(0).count('\n') if kopf else 0
for nr, z in enumerate(text.split('\n')[start:], start + 1):
    f = re.match(r'\s*(`{3,}|~{3,})', z)
    if f:
        if not zaun: zaun = f[1]
        elif z.strip()[0] == zaun[0] and not z.strip(zaun[0] + ' \t') and len(f[1]) >= len(zaun): zaun = ''
        continue
    if zaun: continue
    if re.match(r':::\s*$', z):
        if not offen: fehler.append(f'Zeile {nr}: ::: ohne offenen Block')
        offen = None; continue
    if offen:
        if z.startswith(':::'): fehler.append(f'Zeile {nr}: neuer Block, aber Block aus Zeile {offen} ist noch offen')
        continue
    b = re.match(r':::\s*([^\W\d]+)', z)
    if b:
        art = b[1].lower(); n[art] = n.get(art, 0) + 1
        if art in BLOCK: offen = nr
        elif art not in ALLEIN: fehler.append(f'Zeile {nr}: unbekannter Block {art}')
        if art in ('spur', 'zusammen'): wer = 'KI'
        continue
    s = re.match(r'# (Mensch|Human|Claude|Assistant|KI)\s*$', z)
    if s: wer = 'Mensch' if s[1] in ('Mensch', 'Human') else 'KI'; n[wer] = n.get(wer, 0) + 1
    elif z.strip() and not wer: fehler.append(f'Zeile {nr}: Text vor der ersten Nachricht geht verloren')
if zaun: fehler.append('Ein Codeblock ist nicht geschlossen')
if offen: fehler.append(f'Zeile {offen}: Block ist nicht geschlossen')
print('Gezählt:', n)
print('\n'.join(fehler) or 'Format in Ordnung')
for h in hinweise: print('Hinweis:', h)
sys.exit(1 if fehler else 0)
