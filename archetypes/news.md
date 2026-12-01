---
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
date: {{ .Date }}
description: "Ein bis zwei Sätze (ca. 120–155 Zeichen) für Übersicht, Suchmaschinen und Social Media."
# Titelbild (optional): Datei unter static/img/news/, Breite 1200 px, Seitenverhältnis 16:9, höchstens 200 KB
# image: "/img/news/{{ .File.ContentBaseName }}.jpg"
# imageAlt: "Kurze Bildbeschreibung"
# imageAi: true          # true, wenn das Bild mit KI erstellt wurde (Hinweis unter dem Bild)
# toc: true              # Inhaltsverzeichnis anzeigen (bei langen Beiträgen)
# downloads:             # Dateien unter static/downloads/ ablegen
#   - title: "Titel der Datei (PDF)"
#     file: "/downloads/dateiname.pdf"
draft: true
---

Einleitung in ein bis zwei Sätzen.

## Zwischenüberschrift

Text.
