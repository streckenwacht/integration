<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/github/readme-header-dark@2x.png">
  <img alt="Streckenwacht – wacht über deine Strecke." src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/github/readme-header-light@2x.png" width="640">
</picture>

[![HACS Default](https://img.shields.io/badge/HACS-Default-005B8C.svg)](https://hacs.xyz/)
[![Release](https://img.shields.io/github/v/release/streckenwacht/integration?color=005B8C)](https://github.com/streckenwacht/integration/releases)
[![CI](https://github.com/streckenwacht/integration/actions/workflows/ci.yml/badge.svg)](https://github.com/streckenwacht/integration/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-F5A623.svg)](LICENSE)
[![Demo](https://img.shields.io/badge/Demo-erfundene_Daten-F5A623.svg)](https://streckenwacht.github.io/integration/?lang=de)

🇩🇪 **Deutsch** · 🇬🇧 [English](https://github.com/streckenwacht/integration/blob/main/README.en.md)

Streckenwacht wacht über deine Strecke – ob Autobahn, Bundesstraße oder dein täglicher Arbeitsweg. Baustellen, Sperrungen, Staus und Unfälle, direkt in deinem Home Assistant: als Kalender, Sensoren und Events für Automationen.

**Ausprobieren ohne Installation:** Die [Demo](https://streckenwacht.github.io/integration/?lang=de) zeigt Kartenkarte, Dashboard, Kalender und Push-Nachrichten zu verschiedenen Tageszeiten – mit erfundenen Meldungen, aber gerechnet vom Code der Integration. Dazu: Welche Datenquellen gibt es an deinem Ort?

Die Oberfläche gibt es auf Deutsch und Englisch; sie folgt der Sprache deines Home Assistant.

## Inhalt

- [Was Streckenwacht kann](#was-streckenwacht-kann) · [Datenquellen](#datenquellen) · [Was Streckenwacht nicht kann](#was-streckenwacht-nicht-kann)
- **Loslegen:** [Installation](#installation) · [Einrichtung](#einrichtung) · [Beobachtungsbereiche](#beobachtungsbereiche) · [Entitäten](#entitäten-pro-beobachtungsbereich)
- **[Was du damit bauen kannst](#was-du-damit-bauen-kannst):** [Blueprints](#fertige-blueprints) · [Push bei Reisezeitverlust](#push-nachricht-bei-reisezeitverlust) · [Neue Sperrung oder Unfall](#benachrichtigung-bei-neuer-sperrung-oder-neuem-unfall) · [Ansage beim Verlassen](#ansage-beim-verlassen-des-hauses) · [Dashboard](#dashboard-mit-reisezeitverlust) · [Auf lange Sicht](#reisezeitverlust-auf-lange-sicht) · [Kalender](#kalender-im-dashboard) · [Kartenkarte](#streckenwacht-kartenkarte) · [Eingebaute Karte](#karte-im-dashboard-eingebaute-kartenkarte)
- **Mehr:** [Datenschutz](#datenschutz) · [Fehlerbehebung](#fehlerbehebung) · [Fehler melden](#fehler-melden) · [Weitere Wachten](#weitere-wachten)

## Was Streckenwacht kann

- **Beobachtungsbereiche** frei festlegen: Kreis auf der Karte, z. B. „Zuhause“ oder „Arbeitsweg“.
- Pro Bereich wählbar: **Datenquellen**, **Autobahnen** und **Fahrtrichtungen** – etwa nur die A81 Richtung Stuttgart.
- Pro Bereich ein **Kalender** mit allen Baustellen und Sperrungen; Nachtbaustellen erscheinen als einzelne Termine pro Nacht.
- **„Störung aktiv“**, sobald im Bereich eine Sperrung, ein Unfall oder ein nennenswerter Stau aktiv ist – Dauerbaustellen, monatelange Sperrungen (nach ihrer ersten Woche) und kleine Verzögerungen lösen ihn bewusst nicht aus.
- **Reisezeitverlust** in Minuten (größter aktueller Wert im Bereich).
- **Event bei neuen und beendeten Meldungen** – ideal für Push-Nachrichten.
- **Fertige Blueprints** für Stau, Vorwarnung vor einer geplanten Sperrung und neue oder beendete Meldungen, aufs Handy und auf Wunsch an Telegram & Co. ([mehr](#fertige-blueprints)).
- **Karte:** alle aktuellen Meldungen als Punkte auf der Kartenkarte im Dashboard.
- Fällt eine Quelle aus, laufen die anderen weiter; nach wiederholten Fehlern erscheint ein Hinweis unter *Reparaturen*.

<img src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/screenshots/geraet.png" alt="Gerät eines Beobachtungsbereichs mit Kalender, Ereignissen, Reisezeitverlust, Störung aktiv und Ereignisänderung" width="720">

## Datenquellen

| Quelle | Abdeckung | Lizenz / Namensnennung |
|---|---|---|
| [Autobahn GmbH – Autobahn-API](https://verkehr.autobahn.de/o/autobahn) | Bundesautobahnen, bundesweit: Baustellen, Sperrungen, Warnungen inkl. Staus | Die Autobahn GmbH des Bundes |
| ↳ Staumeldungen darin | Verkehrslage aus Fahrzeugdaten | Verkehrslage: INRIX (abschaltbar, siehe [Optionen](#optionen)) |
| [MobiData BW](https://mobidata-bw.de/dataset/baustelleninformationen-baden-wurttemberg) | Bundes-, Landes- und Kreisstraßen in Baden-Württemberg, vereinzelt Gemeindestraßen | Datenlizenz Deutschland – Namensnennung 2.0 |
| [Landesmeldestelle Baden-Württemberg](https://mobidata-bw.de/dataset/f5459a52-a06e-4a1b-bf68-75d3788c716f) | Verkehrsmeldungen aus dem Verkehrsfunk außerhalb der Autobahnen: Sperrungen mit Umleitung, Unfälle, Staus und Gefahren – vor allem im Raum Stuttgart | Landesmeldestelle Baden-Württemberg / MobiData BW, dl-de/by-2-0 |
| [Stadt Stuttgart – Baustellenkalender](https://www.stuttgart.de/baustellenkalender) | Hauptverkehrsstraßen (Vorbehaltsstraßennetz) in Stuttgart | CC BY 4.0, © Landeshauptstadt Stuttgart |
| [Baustelleninformationen Norddeutschland (LBV.SH)](https://dienste.gdi-sh.de/WFS_SH_Baustelleninformationen?SERVICE=WFS&REQUEST=GetCapabilities) | Schleswig-Holstein (alle Straßenklassen, dazu aktuelle Verkehrsstörungen und Unfälle), Hamburg, Mecklenburg-Vorpommern, Bundesstraßen in Niedersachsen | CC BY 4.0, © Geokompetenz/LVermGeo SH |
| [VIZ Berlin](https://daten.berlin.de/datensaetze/baustellen-sperrungen-und-sonstige-storungen-von-besonderem-verkehrlichem-interesse) | Berliner Hauptstraßen: Baustellen, Sperrungen, Störungen (Autobahn-Baustellen kommen über die Autobahn GmbH) | Digitale Plattform Stadtverkehr Berlin, dl-de/by-2-0 |
| [Landesbetrieb Straßenwesen Brandenburg](https://isk.geobasis-bb.de/ows/baustelleninfo_wfs?SERVICE=WFS&REQUEST=GetCapabilities) | Bundes-, Landes- und Kreisstraßen in Brandenburg | © Landesbetrieb Straßenwesen Brandenburg, dl-de/by-2-0 |
| [Sperrinfo Sachsen-Anhalt](https://service.ifak.eu/sperrinfo/wfs?SERVICE=WFS&REQUEST=GetCapabilities) | Alle Straßenklassen in Sachsen-Anhalt inkl. Gemeindestraßen | Ministerium für Landesentwicklung und Verkehr; laut Dienst **nur nichtkommerzielle Nutzung** |
| [Baustelleninformationssystem Sachsen](https://www.baustellen.sachsen.de/baustellendaten-dienste-3997.html) | Alle Straßenklassen in Sachsen inkl. Gemeindestraßen (Autobahnen kommen über die Autobahn GmbH) | Baustelleninformationssystem Sachsen, CC BY 4.0 |
| [Mobilitätsatlas Rheinland-Pfalz](https://verkehr.rlp.de) | Alle Straßenklassen in Rheinland-Pfalz (Meldungen der Landes- und Kommunalbehörden) | Landesbetrieb Mobilität Rheinland-Pfalz; öffentlich bereitgestellt, ohne erklärte Lizenz |
| [Landeshauptstadt München](https://opendata.muenchen.de/dataset/baustellen_4_weeks_opendata) | Baustellen auf der Fahrbahn in München (nächste vier Wochen; reine Park- und Gehwegeinschränkungen ausgelassen) | dl-de/by-2-0: Landeshauptstadt München – opendata.muenchen.de |
| [Stadt Frankfurt am Main](https://geowebdienste.frankfurt.de/Baustellen?SERVICE=WFS&REQUEST=GetCapabilities) | Baustellen und Verkehrsmeldungen in Frankfurt | Stadt Frankfurt am Main; öffentlich bereitgestellt, ohne erklärte Lizenz |
| [Stadt Dortmund](https://open-data.dortmund.de/explore/dataset/fb66-baustellen-tagesaktuell/) | Baustellen in Dortmund (aktuell und geplant) | Stadt Dortmund, dl-de/zero-2-0 |
| [Stadt Aachen](https://bsis.aachen.de) | Baustellen in Aachen (ohne reine Gehweg- und Parkeinschränkungen) | Stadt Aachen, dl-de/by-2-0 |
| [Stadt Duisburg](https://opendata-duisburg.de/dataset/baustellen-duisburg) | Aktuelle Baustellen in Duisburg | Stadt Duisburg, CC BY 3.0 DE |
| [Ponts et Chaussées Luxemburg](https://data.public.lu/fr/datasets/pch-les-chantiers-actuels/) | Aktuelle und geplante Baustellen auf Luxemburgs Straßen – für Grenzpendler aus Trier, dem Saarland und der Eifel | Administration des Ponts et Chaussées, CC0 |
| [Mobilitätsportal Technologieregion Karlsruhe](https://mobil.trk.de/) | Baustellen mit Sperrung oder Verkehrsbehinderung in Karlsruhe und der Region | Stadt Karlsruhe / Mobilitätsportal Technologieregion Karlsruhe, CC BY 4.0 |
| [Hanse- und Universitätsstadt Rostock](https://www.opendata-hro.de/dataset/baustellen) | Baustellen in Rostock (ohne reine Gehweg- und Fassadensicherungen) | Hanse- und Universitätsstadt Rostock, CC0 |
| [Landeshauptstadt Kiel](https://ims.kiel.de/geodatenextern/services/Stadtplan/LHKielWmsWfs/MapServer/WFSServer?SERVICE=WFS&REQUEST=GetCapabilities) | Aktuelle und geplante Baustellen in Kiel | Landeshauptstadt Kiel, CC BY 4.0 |
| [Stadt Ingolstadt](https://open.bydata.de/datasets/baustellen_stadt_ingolstadt) | Baustellen mit Voll- oder halbseitiger Sperrung in Ingolstadt (nächste 14 Tage) | Stadt Ingolstadt, CC BY 4.0 |
| [Stadt Freiburg im Breisgau](https://geoportal.freiburg.de/wfs/gut_baustellen/gut_baustellen?SERVICE=WFS&REQUEST=GetCapabilities) | Größere Baustellen auf Freiburgs Hauptverkehrsstraßen | Stadt Freiburg i. Br. – Garten- und Tiefbauamt, dl-de/by-2-0 |

Alle Entitäten tragen die jeweilige Namensnennung im Attribut `attribution`.

**Für deine Region fehlt eine Quelle?** Gib gern Bescheid ([Fehler melden](#fehler-melden)), am besten mit einem Link auf offene Daten deiner Stadt oder deines Landes (Baustellen, Sperrungen). Die Einrichtung eines Beobachtungsbereichs sagt es auch.

### Doppelte Meldungen

Manche Baustellen melden mehrere Quellen – in Stuttgart etwa die Landesmeldestelle die Sperrung und die Stadt die Bauarbeiten dahinter. Solche Meldungen fasst Streckenwacht zu einer zusammen: gleiche Straße, höchstens 300 m auseinander, passender Zeitraum, nur Baustellen und Sperrungen. Die Sperrung führt; die anderen Quellen stehen in der Beschreibung, in `also_reported_by` und in der Namensnennung. Benachrichtigt wird einmal. Abschalten lässt sich das unter *Konfigurieren*.

## Was Streckenwacht nicht kann

Die Quellen sind nicht vollständig:

- Die Autobahn-API deckt nur Bundesautobahnen ab, nicht Landes-, Kreis- oder Kommunalstraßen.
- MobiData BW deckt Bundes-, Landes- und Kreisstraßen in Baden-Württemberg ab, kommunale Straßen nur vereinzelt.
- Der Stuttgarter Baustellenkalender deckt nur das „Vorbehaltsstraßennetz“ ab – Wohnstraßen, Notreparaturen und nicht verkehrsrelevante Arbeiten von Versorgern fehlen bewusst.
- Die norddeutschen Daten sind je Land unterschiedlich ausführlich: In Niedersachsen sind es nur Bundesstraßen, in Mecklenburg-Vorpommern fehlen oft Straßennamen.
- In Bayern, Hessen und Nordrhein-Westfalen gibt es bisher nur einzelne Städte (München, Frankfurt, Dortmund, Aachen, Duisburg; Kölns Verkehrskalender ist seit Ende Oktober 2026 abgeschaltet, Münsters Baustellendienst antwortet seitdem nicht mehr); in Thüringen, Bremen und dem Saarland nur die Autobahnen.
- Unfälle haben in keiner Quelle eine eigene Kategorie; Streckenwacht erkennt sie am Wort „Unfall“ in den Warnungen und Verkehrsstörungen.
- Keine der Quellen garantiert Vollständigkeit oder eine feste Aktualisierungsfrequenz; alle Angaben stammen ungefiltert von den jeweiligen Behörden und Betreibern.

Kurz: Streckenwacht eignet sich gut, um größere Störungen auf Hauptstrecken im Blick zu behalten – nicht, um jede kleine Baustelle in jeder Nebenstraße zu erfassen.

## Datenschutz

Dein Standort verlässt Home Assistant nicht. Streckenwacht lädt die Meldungen ganzer Autobahnen bzw. landes- oder stadtweite Dateien (z. B. MobiData BW, Sachsen, Berlin) herunter und filtert erst lokal auf deine Bereiche. Unveränderte Daten werden dank ETag nicht erneut übertragen.

Ausnahme sind große Landesquellen ohne ETag (Norddeutschland, Brandenburg): Sie sind zu groß, um bei jedem Abruf komplett geladen zu werden. Streckenwacht fragt dort deshalb einen groben Kartenausschnitt ab – auf ein Raster von etwa 55 × 35 km gerundet. Der Server erfährt so nur die ungefähre Region, nicht deinen Bereich.

Die Abrufe enthalten keine persönlichen Daten, nur eine Kennung der Integration (User-Agent). Die Streckenwacht-Kartenkarte lädt ihren Kartenhintergrund über Home Assistant selbst, nicht direkt bei OpenStreetMap.

## Installation

Voraussetzung: Home Assistant **2026.3** oder neuer; vor 2026.11 dazu [HACS](https://hacs.xyz/).

**Mit einem Klick:** [![Im Marketplace öffnen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=streckenwacht&repository=integration&category=integration) → installieren, Home Assistant neu starten → [![Integration hinzufügen](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=streckenwacht)

Oder von Hand:

1. *Einstellungen → Marketplace → Durchstöbern*, nach **Streckenwacht** suchen → **Installieren** (vor Home Assistant 2026.11: in HACS → **Herunterladen**).
2. Home Assistant neu starten.
3. **Einstellungen → Geräte & Dienste → Integration hinzufügen → Streckenwacht**.

## Einrichtung

### Datenquellen und Optionen

Beim Hinzufügen fragt Streckenwacht nur, ob Staumeldungen (INRIX) dabei sein sollen. Die Datenquellen wählst du pro Beobachtungsbereich (siehe unten); abgefragt wird, was irgendein Bereich nutzt.

<a id="optionen"></a>Später änderbar über **Geräte & Dienste → Streckenwacht → Konfigurieren**:

| Option | Standard | Bedeutung |
|---|---|---|
| Abrufintervall | 15 min | 10–60 Minuten |
| Staumeldungen einbeziehen (INRIX) | an | Staus und Reisezeitverlust aus der Autobahn-API |
| Doppelte Meldungen zusammenfassen | an | Dieselbe Baustelle aus mehreren Quellen erscheint nur einmal (siehe unten) |

<img src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/screenshots/optionen.png" alt="Optionen: oben die eingerichteten Bereiche, darunter Abrufintervall, Staumeldungen und Zusammenfassen" width="420">

### Beobachtungsbereiche

Auf der Streckenwacht-Seite **Beobachtungsbereich hinzufügen**. Der Dialog führt in bis zu vier Schritten durch die Einrichtung:

1. **Bereich** – Name (wird Teil der Entity-IDs, z. B. „Arbeitsweg“), Kreis auf der Karte (max. 100 km) und die **Meldungsarten** (Baustellen, Sperrungen, Staus, Unfälle, Warnungen). Wer in einer Stadt nur Sperrungen und Unfälle sehen will, wählt die Baustellen ab – das gilt dann für Kalender, Sensoren, Karte und Benachrichtigungen dieses Bereichs.
2. **Datenquellen** – angeboten werden die Autobahn und alle Quellen, deren Gebiet den Kreis berührt, alle vorausgewählt. Abwählen, was du nicht brauchst, z. B. alles außer der Autobahn für einen Arbeitsweg. Gibt es nur die Autobahn, entfällt der Schritt.
3. **Autobahnen** – nur wenn „Autobahn GmbH“ gewählt ist. Angezeigt werden nur ihre Meldungen innerhalb des Kreises. Die Auswahl ist nötig, weil die Autobahn-API immer eine ganze Autobahn liefert und keine Umkreissuche kennt. Hier stellst du auch ein, **ab wie vielen Minuten Reisezeitverlust ein Stau als Störung zählt** (Standard 10, 0 = jeder Stau).
4. **Fahrtrichtungen** – zur Auswahl stehen die Richtungen, die auf den gewählten Autobahnen aktuell vorkommen. Leer lassen für alle Richtungen. Meldungen an Anschlussstellen und ohne Richtung werden immer angezeigt.

<table>
  <tr>
    <td valign="top"><img src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/screenshots/bereich_1_bereich.png" alt="Schritt 1: Name, Kreis auf der Karte, Meldungsarten" width="200"></td>
    <td valign="top"><img src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/screenshots/bereich_2_quellen.png" alt="Schritt 2: Datenquellen passend zum Kreis" width="200"></td>
    <td valign="top"><img src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/screenshots/bereich_3_autobahnen.png" alt="Schritt 3: Autobahnen und Stau-Schwelle" width="200"></td>
    <td valign="top"><img src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/screenshots/bereich_4_richtungen.png" alt="Schritt 4: Fahrtrichtungen" width="200"></td>
  </tr>
  <tr>
    <td>1. Bereich und Meldungsarten</td>
    <td>2. Datenquellen</td>
    <td>3. Autobahnen</td>
    <td>4. Fahrtrichtungen</td>
  </tr>
</table>

> **Tipp für Arbeitswege über ein Autobahnkreuz:** Die Richtungsangabe wechselt am Kreuz. Wer z. B. auf der A81 von Böblingen nach Stuttgart-Feuerbach fährt, braucht „Singen -> Stuttgart“ **und** „Stuttgart -> Heilbronn“.

Bereiche lassen sich jederzeit über ⋮ → **Neu konfigurieren** ändern. Oben im Formular steht dann eine kurze Übersicht: Mittelpunkt und Radius, Quellen, Autobahnen und Richtungen, Meldungsarten, Automationen, die den Bereich nutzen, und was fehlt (z. B. eine Quelle, die den Kreis nicht abdeckt, oder Staus ohne INRIX).

## Entitäten pro Beobachtungsbereich

Beispiel für den Bereich „Arbeitsweg“ (Gerät *Streckenwacht Arbeitsweg*). Die Entity-IDs sind englisch, die angezeigten Namen folgen der Sprache von Home Assistant.

| Entität | Anzeigename | Inhalt |
|---|---|---|
| `calendar.streckenwacht_arbeitsweg` | Streckenwacht Arbeitsweg | Alle Meldungen als Termine |
| `binary_sensor.streckenwacht_arbeitsweg_disruption_active` | Störung aktiv | An bei aktiver Sperrung, Unfall oder Stau ab der eingestellten Schwelle. Sperrungen, deren aktuelles Zeitfenster länger als 30 Tage ist, zählen nur in ihrer ersten Woche (danach bleiben sie im Kalender und unter „Ereignisse“). Attribute: `count`, `disruptions` |
| `sensor.streckenwacht_arbeitsweg_events` | Ereignisse | Anzahl aktiver Meldungen. Attribute: Anzahl je Typ, `by_source`, `events` (bis zu 20, schwerste zuerst) |
| `sensor.streckenwacht_arbeitsweg_travel_time_loss` | Reisezeitverlust | Größter aktueller Reisezeitverlust in Minuten (nur mit Staumeldungen). Attribute: `title`, `road`, `direction` der Meldung mit dem größten Verlust; `by_direction` = größter Verlust je Fahrtrichtung („Start -> Ziel“, ohne Anschlussstellen), z. B. `{"Karlsruhe -> Heidelberg": 14, "Heidelberg -> Karlsruhe": 5}` – so lässt sich die eigene Richtungsfahrbahn herausgreifen |
| `sensor.streckenwacht_arbeitsweg_next_closure` | Nächste Sperrung | Beginn der nächsten geplanten Sperrung (innerhalb von 14 Tagen) als Zeitstempel. Attribute: `title`, `road`, `direction`, `end`, `source` |
| `event.streckenwacht_arbeitsweg_event_change` | Ereignisänderung | Event-Typ `new` oder `ended` |
| `button.streckenwacht_arbeitsweg_report_for_a_bug_report` | Bericht für Fehlermeldung | Unter *Diagnose*: zeigt einen Bericht zum Kopieren in ein Issue, siehe [Fehler melden](#fehler-melden) |

<img src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/screenshots/kalender.png" alt="Kalender in der Listenansicht: Nachtsperrungen als einzelne Termine, aktueller Stau" width="600">

**Typen** (`type`): `roadworks` (Baustelle), `closure` (Sperrung), `traffic_jam` (Stau), `accident` (Unfall), `warning` (sonstige Warnung).

Alle Entitäten haben das Attribut `unavailable_sources`: Ist eine Quelle gerade nicht erreichbar, steht sie dort – die angezeigten Daten sind dann der letzte bekannte Stand.

Ein `new`-Event enthält `id`, `title`, `type`, `source`, `road`, `direction`, `start`, `end`, `delay_minutes`, `latitude`, `longitude`, `also_reported_by`; ein `ended`-Event `id`, `title`, `type` und `source`. Nach einem Neustart oder einer Bereichsänderung werden bekannte Meldungen nicht erneut als neu gemeldet. Staus werden erst ab der Stau-Schwelle des Bereichs als neu gemeldet (und nur dann auch als beendet); vergibt die Verkehrslage für einen Stau eine neue Kennung, wird das nicht als neuer Stau gemeldet.

## Was du damit bauen kannst

### Fertige Blueprints

Ohne YAML: Blueprint importieren, Bereich und Handy auswählen, fertig.

| Blueprint | Was sie tut | |
|---|---|---|
| **Stau-Benachrichtigung** | Push-Nachricht, sobald der Reisezeitverlust einen Schwellwert überschreitet; optional nur für eine Fahrtrichtung (Fahrtziel genügt, z. B. „Heidelberg“ – die Gegenrichtung stört dann nicht) und nur in einem Zeitfenster | [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fstreckenwacht%2Fintegration%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fstreckenwacht%2Fstau_benachrichtigung.yaml) |
| **Vorwarnung vor geplanter Sperrung** | Push-Nachricht mit frei wählbarem Vorlauf (Standard 12 Stunden), bevor eine geplante Sperrung beginnt – etwa am Vorabend einer Nachtsperrung | [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fstreckenwacht%2Fintegration%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fstreckenwacht%2Fvorwarnung_sperrung.yaml) |
| **Neue oder beendete Meldung** | Push-Nachricht bei neuen Meldungen der gewählten Arten (z. B. Sperrung, Unfall), auf Wunsch auch bei deren Ende | [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fstreckenwacht%2Fintegration%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fstreckenwacht%2Fneue_meldung.yaml) |

Die Benachrichtigungen gehen an ein Handy mit der offiziellen Home-Assistant-App. Hast du mehrere Bereiche, nennt der Titel den Bereich, z. B. „Streckenwacht · Arbeitsweg: Neue Sperrung“; mit nur einem lautet er einfach „Streckenwacht: Neue Sperrung“. Unter „Sprache der Nachricht“ wählst du, ob die Nachricht deutsch oder englisch ist.

Soll die Nachricht zusätzlich woanders hin, etwa an Telegram, trag das im eingeklappten Abschnitt „Weitere Aktionen“ ein. `{{ title }}` und `{{ message }}` enthalten dort den fertigen Text:

```yaml
action: telegram_bot.send_message
data:
  message: "{{ title }}: {{ message }}"
```

Schon eingerichtete Automationen laufen unverändert weiter; Sprache, Bereich im Titel und „Weitere Aktionen“ gibt es nach einem erneuten Import des Blueprints. Wer es ganz anders braucht, findet unten die Beispiele als YAML zum Anpassen.

### Push-Nachricht bei Reisezeitverlust

```yaml
alias: Stau auf dem Arbeitsweg
triggers:
  - trigger: numeric_state
    entity_id: sensor.streckenwacht_arbeitsweg_travel_time_loss
    above: 15
actions:
  - action: notify.mobile_app_mein_telefon
    data:
      title: "Stau auf dem Arbeitsweg"
      message: >-
        +{{ states('sensor.streckenwacht_arbeitsweg_travel_time_loss') }} min:
        {{ state_attr('sensor.streckenwacht_arbeitsweg_travel_time_loss', 'title') }}
```

### Benachrichtigung bei neuer Sperrung oder neuem Unfall

```yaml
alias: Neue Sperrung auf dem Arbeitsweg
triggers:
  - trigger: state
    entity_id: event.streckenwacht_arbeitsweg_event_change
conditions:
  - condition: template
    value_template: >-
      {{ trigger.to_state.attributes.event_type == 'new'
         and trigger.to_state.attributes.type in ['closure', 'accident'] }}
actions:
  - action: notify.mobile_app_mein_telefon
    data:
      title: "Neu auf dem Arbeitsweg"
      message: "{{ trigger.to_state.attributes.title }}"
```

### Ansage beim Verlassen des Hauses

```yaml
alias: Störung auf dem Arbeitsweg ansagen
triggers:
  - trigger: state
    entity_id: person.ich
    from: home
conditions:
  - condition: state
    entity_id: binary_sensor.streckenwacht_arbeitsweg_disruption_active
    state: "on"
actions:
  - action: tts.speak
    target:
      entity_id: tts.home_assistant_cloud
    data:
      media_player_entity_id: media_player.flur
      message: >-
        Achtung, auf dem Arbeitsweg:
        {{ state_attr('binary_sensor.streckenwacht_arbeitsweg_disruption_active', 'disruptions')
           | map(attribute='title') | join(', ') }}
```

### Dashboard mit Reisezeitverlust

Pro Strecke eine Statuskarte (grün, orange, rot) mit der aktuellen Verzögerung, darunter die Meldungen, dazu der Verlauf des Reisezeitverlusts:

<img src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/screenshots/dashboard_strecken.png" alt="Zwei Strecken mit Statuskarte und Meldungsliste" width="720">
<img src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/screenshots/dashboard_verlauf.png" alt="Verlauf des Reisezeitverlusts über 24 Stunden" width="360">

Die Meldungsliste ist eine normale Markdown-Karte. Die Statuskarte nutzt [Mushroom](https://github.com/piitaya/lovelace-mushroom), der Verlauf im Bild [ApexCharts](https://github.com/RomRider/apexcharts-card) (beide aus dem Marketplace, vor Home Assistant 2026.11 über HACS); ohne Zusatzkarten tut es die eingebaute Verlaufskarte (`history-graph`). Beispiel für den Bereich „Arbeitsweg“:

```yaml
type: vertical-stack
cards:
  - type: custom:mushroom-template-card  # Mushroom (Marketplace)
    entity: sensor.streckenwacht_arbeitsweg_events
    icon: mdi:car-clock
    primary: >-
      {% set d = states('sensor.streckenwacht_arbeitsweg_travel_time_loss') | int(0) %}
      {{ 'Freie Fahrt' if d == 0 else '+' ~ d ~ ' min Verzögerung' }}
    secondary: >-
      {% set ent = 'sensor.streckenwacht_arbeitsweg_events' %}
      {% set labels = {'accident': ['Unfall', 'Unfälle'], 'traffic_jam': ['Stau', 'Staus'],
         'closure': ['Sperrung', 'Sperrungen'], 'warning': ['Warnung', 'Warnungen'],
         'roadworks': ['Baustelle', 'Baustellen']} %}
      {% set ns = namespace(p=[]) %}
      {% for k, v in labels.items() %}{% set n = state_attr(ent, k) | int(0) %}
      {% if n > 0 %}{% set ns.p = ns.p + [n ~ ' ' ~ (v[0] if n == 1 else v[1])] %}{% endif %}{% endfor %}
      {{ ns.p | join(' · ') if ns.p else 'Keine Meldungen' }}
    icon_color: >-
      {% set d = states('sensor.streckenwacht_arbeitsweg_travel_time_loss') | int(0) %}
      {% if is_state('binary_sensor.streckenwacht_arbeitsweg_disruption_active', 'on') or d >= 15 %}red
      {% elif d > 0 %}orange{% else %}green{% endif %}
    tap_action:
      action: more-info
  - type: markdown
    content: |
      {% set events = state_attr('sensor.streckenwacht_arbeitsweg_events', 'events') or [] %}
      {% set meta = {'accident': ['mdi:car-emergency', 'Unfall'], 'traffic_jam': ['mdi:car-multiple', 'Stau'],
         'closure': ['mdi:road-variant', 'Sperrung'], 'warning': ['mdi:alert-outline', 'Warnung'],
         'roadworks': ['mdi:sign-caution', 'Baustelle']} %}
      {% for e in events %}
      <ha-icon icon="{{ meta[e.type][0] }}"></ha-icon> **{{ e.title }}**{% if e.delay_minutes %} · **+{{ e.delay_minutes }} min**{% endif %}<br>
      <small>{{ meta[e.type][1] }}{% if e.direction %} · {{ e.direction }}{% endif %} · {{ 'bis ' ~ (as_datetime(e.end) | as_local).strftime('%d.%m.%Y') if e.end else 'Ende offen' }}</small>

      {% else %}
      <ha-icon icon="mdi:check-circle-outline"></ha-icon> Keine Meldungen – freie Fahrt.
      {% endfor %}
  - type: history-graph
    title: Reisezeitverlust (24 h)
    hours_to_show: 24
    entities:
      - entity: sensor.streckenwacht_arbeitsweg_travel_time_loss
        name: Arbeitsweg
```

### Reisezeitverlust auf lange Sicht

Home Assistant speichert für den Sensor „Reisezeitverlust“ automatisch Langzeitstatistiken. Die Statistik-Karte zeigt damit z. B. pro Woche den Durchschnitt und den schlimmsten Stau – praktisch, um zu sehen, ob eine Baustelle die Strecke dauerhaft bremst:

```yaml
type: statistics-graph
title: Reisezeitverlust pro Woche
entities:
  - sensor.streckenwacht_arbeitsweg_travel_time_loss
period: week
days_to_show: 90
stat_types:
  - mean
  - max
chart_type: bar
```

Der Durchschnitt enthält auch die staufreien Stunden (nachts 0 Minuten) und fällt deshalb niedrig aus; aussagekräftiger ist meist das Maximum. Mit `period: month` und `days_to_show: 365` gibt es den Jahresüberblick.

### Kalender im Dashboard

```yaml
type: calendar
initial_view: listWeek
entities:
  - calendar.streckenwacht_arbeitsweg
```

### Streckenwacht-Kartenkarte

Streckenwacht bringt eine eigene Dashboard-Karte mit: Sie zeigt die Meldungen eines oder mehrerer Bereiche mit ihrer echten Geometrie – Baustellen und Sperrungen als Linien oder Flächen entlang der Straße, farbig je Art (Sperrung rot, Baustelle orange, Stau braun, Unfall violett, Warnung gelb; die Legende nennt auch die gestrichelten Kreise der Beobachtungsbereiche). Was in den nächsten 14 Tagen beginnt, erscheint blass und gestrichelt. Beim Drüberfahren mit der Maus zeigt eine Meldung kurz, was und wo sie ist; ein Tipp öffnet Titel, Zeitraum, Beschreibung und Quelle(n). Der Ausschnitt folgt den Kreisen der Bereiche. Liegt eine Meldung in mehreren Bereichen, erscheint sie einmal. Beim Herauszoomen fasst die Karte nahe Meldungen zu Kreisen mit ihrer Anzahl zusammen (Farbe der schwersten Meldung); ein Tipp darauf zoomt hinein, ab Straßenebene erscheint jede Meldung einzeln.

<img src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/screenshots/streckenwacht_karte.png" alt="Streckenwacht-Kartenkarte: Stau als Linie auf der A81 mit Popup, Baustellen bei Leonberg" width="726">

Die Karte ist nach dem Update einfach da: *Karte hinzufügen* → „Streckenwacht“, dann im Editor einen oder mehrere Bereiche wählen (je eine Entität des Bereichs). Streckenwacht trägt sie dafür selbst unter *Einstellungen → Dashboards → ⋮ → Ressourcen* ein und hält den Eintrag aktuell. Oder per YAML:

```yaml
type: custom:streckenwacht-map-card
entities:                    # je eine beliebige Entität pro Bereich
  - sensor.streckenwacht_arbeitsweg_events
  - sensor.streckenwacht_zuhause_events
title: Arbeitsweg            # optional
height: 400                  # optional, Pixel
show_planned: true           # optional, geplante Meldungen zeigen
cluster: true                # optional, nahe Meldungen zusammenfassen
```

Den Kartenhintergrund lädt die Karte über den Kachel-Proxy von Home Assistant (ab 2026.9): Dein Browser spricht dabei nur mit Home Assistant, nicht mit OpenStreetMap. Auf älteren Versionen zeigt die Karte die Meldungen ohne Hintergrund und einen Hinweis.

### Karte im Dashboard (eingebaute Kartenkarte)

Alle aktuellen Meldungen deiner Bereiche erscheinen als Punkte auf der Kartenkarte (je Meldung eine `geo_location`-Entität, höchstens 150, die schwersten und nächsten zuerst):

```yaml
type: map
cluster: false  # jede Meldung einzeln statt Gruppen
geo_location_sources:
  - source: streckenwacht
    label_mode: icon
entities:
  - zone.home
```

<img src="https://raw.githubusercontent.com/streckenwacht/integration/main/assets/screenshots/karte.png" alt="Kartenkarte mit Baustellen-Symbolen an der A81 bei Leonberg" width="420">

Mit `label_mode: icon` zeigt jeder Punkt das Symbol seiner Art (Baustelle, Sperrung, Stau, Unfall, Warnung) statt eines Namenskürzels. Ein Tipp auf den Punkt öffnet Titel, Art, Straße, Zeitraum und die Namensnennung der Quelle. Die Punkte kommen und gehen mit den Meldungen und landen nicht in der Entitätsliste.

## Fehlerbehebung

- **Reparaturen:** Ist eine Quelle dreimal in Folge nicht erreichbar, erscheint unter *Einstellungen → System → Reparaturen* ein Hinweis. Er verschwindet von selbst, sobald der Abruf wieder klappt.
- **Bericht für Fehlermeldung:** Schaltfläche am Gerät eines Bereichs unter *Diagnose*, siehe [Fehler melden](#fehler-melden). **Diagnose:** *Geräte & Dienste → Streckenwacht → ⋮ → Diagnose herunterladen*. Die Koordinaten deiner Bereiche sind darin geschwärzt, Namen, Autobahnen und Meldungstexte nicht (siehe [Was steht in der Diagnose-Datei?](#was-steht-in-der-diagnose-datei)).
- **Kartenkarte zeigt „Custom element not found“:** Seite neu laden (in der Companion App: *Einstellungen → Companion App → Fehlerbehebung → Frontend-Cache zurücksetzen*). Das kann direkt nach einem Update passieren, wenn die Seite geöffnet wurde, während Home Assistant noch startete. Bleibt es, prüfen, ob unter *Einstellungen → Dashboards → ⋮ → Ressourcen* der Eintrag `/streckenwacht/frontend/streckenwacht-map-card.js` steht (wird beim Start von Streckenwacht angelegt).
- **Ausführliches Protokoll:**

  ```yaml
  logger:
    logs:
      custom_components.streckenwacht: debug
  ```

## Fehler melden

Fragen, Ideen und Erfahrungen sind in den [Discussions](https://github.com/streckenwacht/integration/discussions) gut aufgehoben. Für Fehler:

Fehler bitte als [GitHub-Issue](https://github.com/streckenwacht/integration/issues), mit dem **Bericht für Fehlermeldung**: *Geräte & Dienste → Streckenwacht → Gerät eines Bereichs → Diagnose → Bericht für Fehlermeldung* drücken. Der Bericht erscheint als Benachrichtigung (Glocke unten links) zum Kopieren und gilt für alle Bereiche, egal an welchem du drückst. Er enthält:

- die Versionen von Streckenwacht und Home Assistant;
- je Datenquelle den letzten Abruf: ok oder die Art des Fehlers (z. B. `timeout`, `HTTP 503`), wie lange er her ist und wie viele Meldungen kamen;
- je Bereich nur Form und Zahlen: Radius in Kilometern (unter 10 km auf eine Nachkommastelle), Anzahl der Quellen, Autobahnen und Fahrtrichtungen, Meldungsarten, Stau-Schwelle, Anzahl der Meldungen;
- die Optionen (Abrufintervall, Verkehrslage, doppelte Meldungen zusammenfassen), welche Entitäten keinen Wert haben, offene Reparaturhinweise und ob die Kartenkarte als Ressource angemeldet ist.

Koordinaten, Namen der Bereiche, Autobahnen, Fahrtrichtungen, Meldungstexte, Fehlertexte mit Adressen und Entity-IDs stehen nicht darin. Welche Datenquellen genutzt werden, verrät aber die grobe Region, bei einer Stadtquelle die Stadt. Lies den Bericht vor dem Teilen und lösche, was du nicht zeigen willst.

Sicherheitslücken bitte vertraulich, siehe [SECURITY.md](https://github.com/streckenwacht/integration/blob/main/SECURITY.md).

### Was steht in der Diagnose-Datei?

Reicht der Bericht nicht, kommt im Issue die Bitte um die Diagnose-Datei (*Geräte & Dienste → Streckenwacht → ⋮ → Diagnose herunterladen*). Sie ist ausführlicher, und nicht alles darin kommt von Streckenwacht:

- **Von Home Assistant** (jede Integration hat diesen Kopf, Streckenwacht kann ihn nicht ändern): Version und Installationsart, Betriebssystem, Zeitzone und unter `custom_components` die Liste **aller** installierten benutzerdefinierten Integrationen mit Versionen. Diese Blöcke darfst du vor dem Hochladen löschen, sie werden nicht gebraucht.
- **Von Streckenwacht** (unter `data`): die Optionen; je Bereich Name, Radius, Quellen, Autobahnen, Fahrtrichtungen, Meldungsarten und Stau-Schwelle; je Datenquelle der letzte Abruf mit dem vollständigen Fehlertext (er nennt die abgefragte Adresse, bei der Autobahn mit der Autobahnnummer), die Zahl der Meldungen insgesamt und je Bereich sowie bis zu fünf Beispielmeldungen mit Titel, Straße, Fahrtrichtung und Zeitraum. Die Koordinaten der Bereiche und der Meldungen sind geschwärzt.

Name, Autobahnen, Fahrtrichtungen und Beispielmeldungen eines Bereichs lassen zusammen oft auf Wohnort oder Arbeitsweg schließen. Den Namen darfst du vor dem Hochladen durch einen Platzhalter wie „Bereich 1“ ersetzen. Willst du die Datei nicht öffentlich teilen, ist das in Ordnung: Dann reichen meist der Bericht und gezielte Angaben, nach denen im Issue gefragt wird.

Pull Requests sind willkommen. Wie, steht in [CONTRIBUTING.md](https://github.com/streckenwacht/integration/blob/main/CONTRIBUTING.md).

## Weitere Wachten

Vom selben Autor und nach demselben Muster gebaut: Einrichtung über die Oberfläche, deutsch und englisch, schonend für SD-Karten.

- **Energie**
  - [Einspeisewacht](https://github.com/einspeisewacht/integration) – was negative Strompreise bei der PV-Einspeisung kosten (§ 51 EEG) · [Demo](https://einspeisewacht.github.io/integration/?lang=de)
  - [Tarifwacht](https://github.com/tarifwacht/integration) – was der eigene Strombezug mit anderen Tarifen gekostet hätte, auch dynamisch und mit Modul 3 · [Demo](https://tarifwacht.github.io/integration/?lang=de)
  - [Speicherwacht](https://github.com/speicherwacht/integration) – Wirkungsgrad, Zyklen und Kapazität des Batteriespeichers · [Demo](https://speicherwacht.github.io/integration/?lang=de)
  - [Wärmewacht](https://github.com/waermewacht/integration) – Arbeitszahlen und Gesundheits-Check der Wärmepumpe · [Demo](https://waermewacht.github.io/integration/?lang=de)
- **Alltag**
  - [Eilwacht](https://github.com/eilwacht/integration) – Tagesschau-Eilmeldungen und Regionalnachrichten als Auslöser für Automationen · [Demo](https://eilwacht.github.io/integration/?lang=de)

## Lizenz

Code: [MIT](LICENSE). Die angezeigten Daten unterliegen den Lizenzen der jeweiligen Quellen (siehe [Datenquellen](#datenquellen)).
