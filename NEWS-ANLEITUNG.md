# Anleitung: News-Beitrag auf taxomation.at anlegen

Für Menschen und für KI-Assistenten (z. B. Claude). Ein Beitrag ist **eine Markdown-Datei** im Repo. Die Website ist statisch (Hugo); Übersicht (`/news/`), Beitragsseite (`/news/<slug>/`), Sitemap, RSS-Feed (`/news/index.xml`) und Suchmaschinen-Angaben entstehen automatisch.

- Repo: `4mm4g4cjrp-blip/taxomation-site` (Branch `main`), lokal `/workspace/taxomation/site`
- Live: https://taxomation.at/news/
- Hugo: 0.169.0 extended, Binary `/workspace/taxomation/hugo-bin/hugo`

---

## 1. Kurzablauf

1. Datei `content/news/<slug>.md` anlegen (Vorlage unten oder `hugo new content news/<slug>.md`).
2. Optional Titelbild unter `static/img/news/` und Downloads unter `static/downloads/` ablegen.
3. Lokal bauen und prüfen (Abschnitt 5).
4. Commit und Push (Abschnitt 6).
5. Auf Cloudflare Pages deployen (Abschnitt 7). **Erst das Deployment macht den Beitrag öffentlich.**
6. Live prüfen (Abschnitt 8).

Entwürfe: `draft: true` setzen. Entwürfe werden beim normalen Build **nicht** veröffentlicht.

---

## 2. Dateiort, Dateiname, Front Matter

**Ort:** `content/news/<slug>.md`

**Slug (= Dateiname ohne `.md`):** nur Kleinbuchstaben, Ziffern und Bindestriche, ohne Umlaute, kurz und sprechend, z. B. `steuerspar-checkliste-2026-2027`. Die Beitragsadresse lautet dann `https://taxomation.at/news/steuerspar-checkliste-2026-2027/`. Einen veröffentlichten Slug nicht mehr ändern (Links, Suchmaschinen).

**Vorlage:**

```markdown
---
title: "Titel des Beitrags"
date: 2026-12-01
description: "Ein bis zwei Sätze, ca. 120–155 Zeichen. Erscheint in der Übersicht, in Suchmaschinen und bei Social Media."
image: "/img/news/<slug>.jpg"
imageAlt: "Kurze Bildbeschreibung"
imageAi: true
toc: true
downloads:
  - title: "Titel der Datei (PDF, 2 Seiten)"
    file: "/downloads/<dateiname>.pdf"
draft: false
---

Einleitung in ein bis zwei Sätzen.

## Zwischenüberschrift

Text.
```

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `title` | ja | Titel (wird als H1 angezeigt und als Seitentitel verwendet, möglichst unter ca. 70 Zeichen) |
| `date` | ja | Veröffentlichungsdatum `JJJJ-MM-TT`. Sortierung: neueste zuerst. **Liegt das Datum in der Zukunft, wird der Beitrag erst bei einem Build ab diesem Tag veröffentlicht.** |
| `description` | ja | Kurzbeschreibung für Karte, Suchmaschine, Social Media, RSS |
| `image` | nein | Titelbild, Pfad beginnt mit `/img/news/` |
| `imageAlt` | bei Bild ja | Bildbeschreibung (Barrierefreiheit) |
| `imageAi` | nein | `true`, wenn das Bild mit KI erstellt wurde: zeigt unter dem Bild „Titelbild: mit KI erstellt (#KI)“. Zusätzlich muss im Bild selbst ein kleines Badge „KI“ sichtbar sein. |
| `toc` | nein | `true` zeigt ein Inhaltsverzeichnis (sinnvoll bei langen Beiträgen mit mehreren `##`-Überschriften) |
| `downloads` | nein | Liste von Downloads mit `title` und `file` (Datei muss unter `static/` liegen, siehe 3.). Fehlt die Datei, bricht der Build mit einer Fehlermeldung ab. |
| `draft` | ja | `true` = Entwurf (nicht veröffentlicht), `false` = veröffentlichen |

---

## 3. Bilder und Downloads

**Titelbild**
- Ablage: `static/img/news/<slug>.jpg` (im Front Matter als `/img/news/<slug>.jpg`).
- Format: JPG, **1200 × 675 px (16:9)**, **höchstens 200 KB**, weboptimiert (z. B. mit Pillow: `im.resize((1200, 675)).save(pfad, quality=80, optimize=True, progressive=True)`).
- Keine erkennbaren Personen ohne Einwilligung, keine Stockfotos mit Firmenlogos, keine Marken Dritter.
- **KI-Bilder kennzeichnen:** Badge „KI“ im Bild und `imageAi: true`. Social-Media-Texte dazu mit `#KI`.
- Weitere Bilder im Text: Datei unter `static/img/news/`, im Text `![Beschreibung](/img/news/datei.jpg)`. Breite höchstens 1200 px.

**Downloads (PDF u. a.)**
- Ablage: `static/downloads/<dateiname>.pdf`, Dateinamen klein und mit Bindestrichen.
- Eintrag unter `downloads:` im Front Matter. Die Downloads erscheinen automatisch am Ende des Beitrags mit Dateityp und Größe.
- PDFs ohne Firmennennung des Steuerberaters, ohne Telefonnummer; Kontakt nur `taxomation.at` und `office@taxomation.at`; Ort nur Eisenstadt. Beim Erzeugen darauf achten, dass Schriften eingebettet sind.
- Beispiel aus dem Repo: `static/downloads/steuerspar-checkliste-2026-2027.pdf`.

**Nicht erlaubt (Sicherheitsrichtlinie der Seite, CSP):** externe Bilder, Videos, Einbettungen (iframes), Skripte, externe Schriften, Inline-Styles. Alles muss als Datei im Repo liegen und per `/pfad` verlinkt werden. Rohes HTML im Text möglichst vermeiden.

---

## 4. Stilregeln

**Inhalt und Werbung (WT-AARL)**
- Sachlich und belegbar. **Keine Superlative** („beste“, „führend“, „einzigartig“, „garantiert“), keine Erfolgs- oder Ersparnisversprechen, keine Vergleiche mit Mitbewerbern.
- Steuerliche Aussagen mit Rechtsquelle (z. B. § 11 EStG) und Datum des Standes. Zahlen und Fristen vor Veröffentlichung gegen BMF, USP oder Gesetzestext prüfen. Bei Unsicherheit weglassen oder als „noch nicht beschlossen“ kennzeichnen.
- Hinweis „ersetzt keine individuelle Beratung“ steht automatisch unter jedem Beitrag.

**Wer wir sind**
- **Kein Hinweis auf Roth** (weder Name noch Firma noch roth.tax) und keine Nennung von Firmennamen oder Rechtsform des Betreibers im Beitrag.
- **Standort nur Eisenstadt.** Kein anderer Ort.
- Keine Telefonnummer. Kontakt: `office@taxomation.at` und `taxomation.at`.
- Qualitätssicherung immer so formulieren: **„Prüfung durch unsere Mitarbeiter:innen“** (nicht „Steuerberater prüft“, nicht „Kanzlei“).
- Dienstleistungs- und Preisangaben nur so, wie sie auf der Website stehen (z. B. Lohn „ab 13,49 € je Dienstnehmer:in“).

**Sprache**
- Deutsch (Österreich): „Jänner“, „heuer“, „Steuererklärung“, „Dienstnehmer:in“, „€“ oder „Euro“ einheitlich je Beitrag.
- **Leser:innen werden gesiezt** („Sie“, „Ihre“). Gendern mit Doppelpunkt: Mitarbeiter:innen, Unternehmer:innen.
- Kurze Absätze, Zwischenüberschriften (`##`, `###`), Listen für Fristen und Voraussetzungen. Keine Ausrufezeichen-Werbung.
- Überschriften im Text beginnen bei `##` (die Titelzeile `#` erzeugt die Vorlage).
- Beginnt eine Listenzeile mit einer Zahl und Punkt (z. B. Datum „31. Jänner“), den Punkt mit Backslash schreiben: `31\. Jänner`, sonst entsteht eine Nummerierung.
- Gedankenstrich „–“ statt „-“ im Satz; Anführungszeichen „so“.

---

## 5. Lokal bauen und prüfen

```bash
cd /workspace/taxomation/site
export TZ=Europe/Vienna HUGO_ENVIRONMENT=production

# Vorschau mit Entwürfen (http://localhost:1313/news/)
/workspace/taxomation/hugo-bin/hugo server -D

# Produktions-Build wie beim Deployment (ohne Entwürfe), in einen Testordner
/workspace/taxomation/hugo-bin/hugo --gc --minify -d /tmp/news-test
```

Prüfen:
1. Build läuft ohne `ERROR` (fehlende Download-Dateien melden sich hier).
2. `/tmp/news-test/news/<slug>/index.html` existiert (bei Entwurf oder Zukunftsdatum fehlt sie, Absicht).
3. Verbotene Begriffe im Quelltext: `grep -n -i -E 'roth|oberwart|kanzlei' content/news/<slug>.md` (Treffer prüfen; „GmbH“ nur als allgemeine Rechtsform in Fachtexten zulässig).
4. Titelbild höchstens 200 KB: `ls -l static/img/news/<slug>.jpg`.
5. Optional Sichtprüfung als Screenshot: `google-chrome --headless=new --no-sandbox --screenshot=/tmp/s.png --window-size=1280,900 http://localhost:1313/news/<slug>/`

---

## 6. Commit und Push

```bash
cd /workspace/taxomation/site
git add content/news static/img/news static/downloads
git commit -m "News: <Titel kurz>"
git push origin main
```

GitHub Pages ist abgeschaltet, der Push veröffentlicht **nichts**. Er sichert nur den Stand im Repo.

---

## 7. Deploy auf Cloudflare Pages (macht den Beitrag öffentlich)

Cloudflare Pages Projekt `taxomation-site` (Account-ID `dd73079bbc6eea841e86bbcc8ed4361a`), Domain taxomation.at. **Direct Upload, kein Auto-Deploy bei Push.**

**Weg A: über das Cloudflare-Tool `execute` (so läuft es beim Taxomation-Assistenten)**

```bash
cd /workspace/taxomation
# vorherigen Stand sichern, dann neu bauen
rm -rf cf-build-prev && cp -r cf-build cf-build-prev
cd site
export TZ=Europe/Vienna HUGO_ENVIRONMENT=production
/workspace/taxomation/hugo-bin/hugo --gc --minify --cleanDestinationDir -d /workspace/taxomation/cf-build
# Upload-Skript erzeugen (Paket blake3 steckt im Venv cf-tools/v)
/workspace/taxomation/cf-tools/v/bin/python tools/cf-deploy-gen.py /workspace/taxomation/cf-build /workspace/taxomation/cf-tools/deploy.js
```

Dann das Tool **`execute`** des Cloudflare-Connectors (Namespace `user-Cloudflare`) aufrufen, Parameter `code` = Inhalt von `/workspace/taxomation/cf-tools/deploy.js` (bei Aufrufen über `CallDynamicTool`: `"code": "$file:/workspace/taxomation/cf-tools/deploy.js"`). Das Skript lädt nur neue Dateien hoch und legt ein Produktions-Deployment (`branch: main`) an. Rückgabe prüfen: `dep.id`, `dep.env = production`.

**Weg B: mit Wrangler und eigenem API-Token** (für Menschen am eigenen Rechner)

```bash
export CLOUDFLARE_API_TOKEN=…        # Token mit Recht „Cloudflare Pages: Edit“ (nie ins Repo oder in den Chat schreiben)
export CLOUDFLARE_ACCOUNT_ID=dd73079bbc6eea841e86bbcc8ed4361a
hugo --gc --minify --cleanDestinationDir -d build-pages
npx wrangler pages deploy build-pages --project-name taxomation-site --branch main
```

**Zurücknehmen:** in Cloudflare unter Workers & Pages → taxomation-site → Deployments das vorherige Produktions-Deployment per „Rollback“ wieder aktivieren.

---

## 8. Live prüfen

```bash
curl -sI https://taxomation.at/news/                      | head -3   # 200
curl -sI https://taxomation.at/news/<slug>/               | head -3   # 200
curl -sI https://taxomation.at/downloads/<datei>.pdf      | grep -i -E 'HTTP|content-type'   # 200, application/pdf
curl -sI https://taxomation.at/                           | head -3   # 200
curl -s  https://taxomation.at/news/index.xml | grep -c '<item>'      # Anzahl Beiträge im Feed
```

Bei einem Beitrag zusätzlich im Browser Titelbild, Inhaltsverzeichnis und Download ansehen. Neue Beiträge erscheinen automatisch in `https://taxomation.at/sitemap.xml`.

---

## 9. Checkliste vor dem Veröffentlichen

- [ ] Slug ohne Umlaute, einmalig; Datei unter `content/news/`
- [ ] `title`, `date`, `description` gesetzt; Beschreibung ca. 120–155 Zeichen
- [ ] Inhalt sachlich, ohne Superlative und Versprechen (WT-AARL)
- [ ] Fachliche Angaben (Beträge, Fristen, Paragrafen) geprüft, Stand genannt
- [ ] Sie-Form, de-AT, Gendern mit Doppelpunkt, „Prüfung durch unsere Mitarbeiter:innen“
- [ ] Kein Roth, kein Firmenname, kein anderer Ort als Eisenstadt, keine Telefonnummer
- [ ] Titelbild 1200 × 675, höchstens 200 KB, Alt-Text; KI-Bild mit Badge und `imageAi: true`
- [ ] Downloads liegen unter `static/downloads/`, Pfade stimmen, PDF ohne Firmenbezug
- [ ] `draft: false` (für Entwürfe `draft: true` lassen und **nicht** deployen, wenn der Beitrag noch nicht öffentlich sein soll)
- [ ] Build ohne Fehler, Vorschau angesehen
- [ ] Freigabe von Andreas liegt vor, wenn der Beitrag nicht ausdrücklich ohne Freigabe online gehen darf
- [ ] Commit, Push, Deploy, Live-Prüfung

> Hinweis zum Deploy: Ein Deployment veröffentlicht den **gesamten** aktuellen Stand des Repos, nicht nur den neuen Beitrag. Entwürfe (`draft: true`) und Beiträge mit Zukunftsdatum bleiben dabei verborgen.
