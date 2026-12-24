# Fernweh

*[English below](#english)*

Deine Reisen als Video, gebaut aus deinen Fotos. Ein Fahrzeug fährt die Route auf der Weltkarte ab, besuchte Länder färben sich in ihre Flagge, an jedem Halt blitzen deine Fotos auf. Das Ergebnis speicherst du als MP4 (9:16, 1:1 oder 16:9).

Eine einzige HTML-Seite, ohne Framework, ohne Build-Schritt, ohne Server. Fotos und Daten bleiben im Browser.

## So geht's

1. Fotos auf die Seite ziehen. Datum und GPS liest die Seite aus den EXIF-Daten.
2. „Route aus Fotos bauen“: Fotos im Umkreis von 25 km werden ein Halt, mehr als 3 Tage Pause beginnen eine neue Reise.
3. Bei der Reise auf „Ändern“ tippen und je Strecke das Verkehrsmittel wählen: Flugzeug, Zug, Bus, Auto, Schiff, Kanu, Fahrrad oder zu Fuß. Dort lassen sich auch Orte, Daten und Koordinaten ändern, Halte und Reisen hinzufügen oder löschen. Fotos ohne Datum und Ort gibst du einem Halt, indem du dort auf „Fotos hinzufügen“ tippst oder sie auf den Halt ziehst.
4. „Video aufnehmen“, danach speichern, mit oder ohne Kaffee.

Ohne Fotos: „Neue Reise“ öffnet eine Karte. Jeder angetippte Ort wird ein Halt, auch am Handy (zwei Finger zoomen). Bestehende Reisen erweiterst du unter „Ändern“ genauso.

Alternativ lassen sich Reisen als CSV, GPX, KML oder JSON importieren. Format der CSV:

```
reise,datum,ort,lat,lon,mittel,art
London,2026-09-29,Berlin,52.520,13.405,,
London,2026-09-29,London,51.507,-0.128,flug,
```

`mittel` ist das Verkehrsmittel, mit dem du am Halt ankommst. `umstieg` in `art` blendet den Halt aus. Für größere Städte dürfen `lat` und `lon` leer bleiben.

## Musik

- Eingebaut: „Auld Lang Syne“ und „Fluffing a Duck“, oder eine eigene Datei (MP3, M4A, WAV).
- Suche: [Openverse](https://openverse.org), ohne Konto und Schlüssel. Gezeigt werden nur CC0, gemeinfreie Titel und CC BY, weil NC, ND und SA das Schneiden oder die freie Nutzung im Video einschränken. Die Namensnennung lässt sich kopieren.
- Bekannte Songs: Video ohne Musik speichern und den Song beim Posten in Instagram oder TikTok hinzufügen.
- Spotify geht nicht: Die [Entwicklerregeln](https://developer.spotify.com/policy) verbieten es, Aufnahmen mit Bildern zu synchronisieren.

## Unterstützen

Fernweh ist kostenlos und werbefrei. Wer mag, gibt mir einen Kaffee aus: [Buy me a coffee](https://buymeacoffee.com/dennisjunger).

## Lokal starten

Die Seite lädt ihre Dateien per `fetch`, braucht also einen einfachen Webserver:

```
python -m http.server 8000
```

Dann `http://localhost:8000` öffnen.

## Dateien

| Datei | Inhalt |
|---|---|
| `index.html` | die ganze App |
| `laender.json` | Ländergrenzen, aus `build_map.py` |
| `build_map.py` | verkleinert Natural Earth 50m auf `laender.json` (`python build_map.py ne_50m_admin_0_countries.geojson`) |
| `beispiel.csv` | erfundene Beispielreisen, die beim Start geladen werden |
| `flaggen/` | Flaggen als SVG |
| `fotos/` | freie Ersatzfotos für Halte ohne eigenes Foto |
| `musik/` | Standard-Song |

## Quellen und Lizenzen

- Code: © 2026 Dennis Junger, alle Rechte vorbehalten. Kopieren, Ändern oder eigenes Hosten nur mit Erlaubnis, siehe `LICENSE`.
- Ländergrenzen: [Natural Earth](https://www.naturalearthdata.com/), gemeinfrei.
- Flaggen: [flag-icons](https://github.com/lipis/flag-icons) von Panayiotis Lipiridis, MIT-Lizenz (`flaggen/LICENSE.txt`).
- Musik (Standard): „Auld Lang Syne“, gespielt von Starlifter and Roots in Blue, United States Air Force Band of Mid-America, Album *The Spirit of the Season* (2020). Werk der US-Regierung, gemeinfrei. [Quelle](https://commons.wikimedia.org/wiki/File:Auld_Land_Syne_(2020)_-_Starlifter_and_Roots_in_Blue_-_United_States_Air_Force_Band_of_Mid-America.mp3)
- Musik (Alternative): „Fluffing a Duck“ Kevin MacLeod (incompetech.com), Licensed under Creative Commons: By Attribution 4.0 License, http://creativecommons.org/licenses/by/4.0/
- Fotos von Wikimedia Commons:

| Ort | Urheber | Lizenz | Quelle |
|---|---|---|---|
| Tübingen | Dktue | CC BY-SA 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Altstadt-tuebingen-1.jpg) |
| Kuala Lumpur | Renek78 | CC0 | [Commons](https://commons.wikimedia.org/wiki/File:Bukit_Bintang_Junction_in_2023.jpg) |
| Siem Reap | Bjørn Christian Tørrissen | CC BY-SA 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Angkor_Wat.jpg) |
| Phnom Penh | Looppty | CC BY-SA 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Phnom_Penh_skyline_from_TK_district_Dec_2024.jpg) |
| Surat Thani | ILikelargeFries | CC0 | [Commons](https://commons.wikimedia.org/wiki/File:Surat_Thani_skyline.jpg) |
| Koh Samui | Manfred Werner | CC BY-SA 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:Koh_Samui_Lipa_Noi2.jpg) |
| Koh Tao | kallerna | CC BY-SA 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Ban_Mae_Haad_Ko_Tao.jpg) |
| Phuket | Bennypc | CC BY-SA 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Phuket_Aerial.jpg) |
| Magdeburg | Olivier Cleynen | CC BY 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Aerial_view_of_Magdeburg.jpg) |
| Rio de Janeiro | Rafael Rabello de Barros | CC BY-SA 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:Cidade_Maravilhosa.jpg) |
| Ilhabela | Igorh84 | CC BY-SA 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Vista_do_Pico_do_Baepi.jpg) |
| Czaplinek | Kapitel | CC0 | [Commons](https://commons.wikimedia.org/wiki/File:Czaplinek_rynek_(1).jpg) |
| Łódź | Michał Tomczak | CC BY-SA 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Ko%C5%9Bci%C3%B3%C5%82_Zes%C5%82ania_Ducha_%C5%9Awi%C4%99tego.jpg) |
| London | Ilya Grigorik | CC BY-SA 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:London_Skyline_(125508655).jpeg) |
| Volos | konstantinos kolimpa… | CC BY 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:VOLOS-GREECE_-_panoramio_(1).jpg) |
| Thessaloniki | Berthold Werner | CC BY-SA 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:Tessaloniki_BW_2017-10-05_18-22-47.jpg) |
| Athen | Andrew Parlette | CC BY 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Athens_Acropolis_at_Daybreak.jpg) |
| Stuttgart | Julian Herzog (Website) | CC BY 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Neues_Schloss_Schlossplatzspringbrunnen_Schlossplatz_Stuttgart_2015_01.jpg) |
| Berlin | Thomas Wolf, www.foto-tw.de | CC BY-SA 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:Brandenburger_Tor_abends.jpg) |

## English

Your trips as a video, built from your photos. A vehicle travels your route on a world map, visited countries fill with their flag, and your photos flash up at every stop. Save the result as MP4 (9:16, 1:1 or 16:9). The page switches between German and English with the button at the top.

1. Drop your photos on the page. Date and GPS are read from their EXIF data.
2. “Build route from photos”: photos within 25 km become one stop, a gap of more than 3 days starts a new trip.
3. Tap “Edit” on a trip and choose the transport for each leg and fix places, dates or coordinates. To put photos without date or place on a stop, tap “Add photos” there or drop them onto it.
4. “Record video”, then save it.

No photos? “New trip” opens a map: every place you tap becomes a stop, on phones too (pinch to zoom). “Edit” extends existing trips the same way.

One HTML page, no framework, no build step, no server. Photos and data stay in your browser. Run it locally with `python -m http.server 8000`. Sources and licences are listed above. The code is proprietary (all rights reserved, see `LICENSE`); the third-party files keep their own licences. Fernweh is free and ad-free; if you like it, [buy me a coffee](https://buymeacoffee.com/dennisjunger).
