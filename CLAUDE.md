# Streckenwacht – Projektkontext für Claude

Home-Assistant-Custom-Integration (HACS), Domain `streckenwacht`. Zeigt Baustellen, Sperrungen, Staus und Unfälle für vom Nutzer definierte Beobachtungsbereiche – aus offenen Datenquellen: **Autobahn-API** (Autobahn GmbH), **MobiData BW** (GeoJSON), **Stadt Stuttgart** (WFS, als GeoJSON abgerufen), **Norddeutschland** (WFS des LBV.SH: SH, HH, MV, NI), **Berlin** (VIZ), **Brandenburg**, **Sachsen-Anhalt** (WFS), **Sachsen** (ZIP, UTM), **Rheinland-Pfalz** (WFS Mobilitätsatlas), Städte **München**, **Frankfurt**, **Dortmund** (ab 0.2.0; Köln 0.2.0–0.9.x, ausgebaut 2026-11), **Aachen**, **Duisburg** (ab 0.3.0; Münster 0.3.0–0.9.x, ausgebaut 2026-11), **Luxemburg** (DATEX II), **Karlsruhe**, **Rostock**, **Kiel**, **Ingolstadt** (ab 0.4.0), **Freiburg**, **Landesmeldestelle BW** (Verkehrsmeldungen, DATEX II, ab 0.5.0).

## Dokumentation

- **`docs/ENTWICKLUNG.md`** – Architektur, verifizierte Eigenheiten der Datenquellen, Entscheidungen, Risiken, Release-Ablauf, Backlog. Vor größeren Arbeiten lesen.
- **`docs/DATENQUELLEN.md`** – Planungsgrundlage für neue Datenquellen (Länder, Städte, Endpunkte).
- **`docs/BRAND.md`** – Bilder, Farben, Regenerierung.
- **`CHANGELOG.md`** – Versionsgeschichte und was auf `dev` unveröffentlicht liegt (Abschnitt „Unveröffentlicht“).
- **`NOTES.md`** (lokal, nicht im Repo) – aktueller Arbeitsstand und offene Punkte (wird jede Sitzung fortgeschrieben).

Stand: **`NOTES.md`** (lokal, nicht im Repo: Arbeitsstand, offene Punkte, Beobachtungen) und `CHANGELOG.md` (Versionen, „Unveröffentlicht“). Nach jeder Sitzung `NOTES.md` aktualisieren, nicht diesen Absatz. Interna (Zahlen, Vorlieben, Einschätzungen zu Personen) gehören nur dorthin, nie in eingecheckte Dateien – das Repo ist öffentlich.

## Verbindliche Entscheidungen (nicht neu diskutieren)

- **Eine** Integration mit Provider-Muster (`providers/autobahn.py`, `mobidata_bw.py`, `stuttgart.py`, `norddeutschland.py` auf Basis von `wfs.py`), gemeinsames Datenmodell `StreckenwachtEvent`.
- Ein Config-Entry + **Config-Subentries** je Beobachtungsbereich; **ein Coordinator pro Provider**, Bereiche filtern lokal. Autobahnen wählt der Nutzer aus (die API kann keine Umkreissuche).
- Nur UI-Config-Flow, kein YAML. `DataUpdateCoordinator`, durchgängig async, `async_get_clientsession(hass)`.
- Plattformen: `calendar`, `binary_sensor`, `sensor`, `event`, `geo_location` (Kartenpunkte, seit 0.3.0, auf Wunsch des Projektinhabers), `button` (nur „Bericht für Fehlermeldung“, seit 2026-11-05, in allen Wachten gleich). **Keine Webcams.** Deduplizierung zwischen Quellen seit 0.6.0 nur nach den engen Regeln in `docs/ENTWICKLUNG.md` Abschnitt 3 (gleiche Hauptstraße, ≤ 300 m, passender Zeitraum, nur Baustelle/Sperrung; abschaltbar).
- Lizenz MIT. Repo: `github.com/streckenwacht/integration`. `codeowners`: `@n42net`.
- Deployment auf die produktive HA-OS-Instanz über HACS aus GitHub.

## Arbeitsregeln

1. **Feldnamen nie raten.** Fixtures mit `uv run --python 3.13 --no-project tools/fetch_fixtures.py` aktualisieren; die Dateien in `tests/fixtures/` sind die Wahrheit über Formate. Weicht die Live-API von `docs/ENTWICKLUNG.md` ab, gilt die API – und die Abweichung wird dort nachgetragen.
2. **Entwickelt wird gegen eine produktive Home-Assistant-Instanz.** Provider-Logik (HTTP + Parsing) erst als reines Python außerhalb von HA testen. Ein fehlerhafter Provider darf nie die ganze Integration oder HA blockieren: Fehler pro Provider fangen und über die Repairs/Issue-Registry melden.
3. Alle HTTP-Requests mit User-Agent `Streckenwacht/<version> (+https://github.com/streckenwacht/integration)`. Polling konservativ (Default 15 min).
4. Attribution pro Quelle mitführen (Stuttgart CC BY 4.0, MobiData BW DL-DE-BY-2.0, Norddeutschland CC BY 4.0, Berlin/Brandenburg DL-DE-BY-2.0, Sachsen CC BY 4.0, Sachsen-Anhalt nur nichtkommerziell, Rheinland-Pfalz Landesbetrieb Mobilität, München dl-de-by-2.0, Dortmund dl-de-zero, Frankfurt Stadt Frankfurt, Aachen dl-de-by-2.0, Duisburg CC BY 3.0 DE, Luxemburg/Rostock CC0, Karlsruhe/Kiel/Ingolstadt CC BY 4.0, Freiburg/LMS BW dl-de-by-2.0, Autobahn GmbH, Verkehrslage INRIX). Abfragen dürfen keine genauen Bereichskoordinaten enthalten (WFS: nur grobes 0,5°-Raster).
5. Code, Kommentare, Entity-IDs auf Englisch; UI-Texte über `strings.json` + `translations/de.json` und `en.json`. Reine Logik (Provider, `model`, `geo`, `summary`, `changes`) ohne HA-Importe, damit sie lokal testbar bleibt.
6. Tests gegen Fixtures, nicht gegen Live-APIs. Logik- und Provider-Tests lokal; HA-Tests (`tests/ha/`, `pytest-homeassistant`) nur in GitHub Actions. Der Job `compat` (HA 2026.3) läuft noch mit dem eingestellten Vorgänger `pytest-homeassistant-custom-component`; `tests/ha/conftest.py` macht ihn unter dem neuen Namen importierbar.
7. **Branches:** Entwickelt wird auf `dev`; `main` erhält nur freigegebene Stände (Ablauf unter „Release“), weil die HACS-Installationen daran hängen. Ein Ruleset erzwingt grüne CI (`test`, `hassfest`, `compat`) für `main`. Kein Force-Push, Tags `v*` sind unveränderlich. Ausnahmen (z. B. reine Doku nach `main`) nur nach Rücksprache. Neue Actions müssen unter *Settings → Actions → General* erst erlaubt werden.
8. **Werkzeuge:** `uv run pytest`, `uv run ruff check .`, `uv run ruff format .`. Rechnerspezifisches (z. B. Pfad der virtuellen Umgebung) steht in `CLAUDE.local.md`; `UV_PROJECT_ENVIRONMENT` setzt `.claude/settings.local.json` (beide nicht im Repo). Die HA-Testbibliothek (`--group ha-tests`) läuft unter Windows nicht (`fcntl`). Ihre Version muss dieselbe `homeassistant`-Version pinnen wie die `dev`-Gruppe.
9. **Live-Check außerhalb von HA:** `uv run tools/live_check.py --lat 48.7758 --lon 9.1829 --radius 15 --roads A8 A81`; alle Quellen auf einmal: `uv run tools/source_check.py`. Unter Windows findet `aiodns` (kommt mit HA) keine DNS-Server – lokale Live-Skripte brauchen `aiohttp.ThreadedResolver()` (im Skript bereits drin).
10. **Warnungs-Fixtures (echte INRIX-Daten) nur lokal, nie committen.**

## Release

Gleicher Ablauf in allen Schwesterprojekten (Eilwacht, Einspeisewacht, Speicherwacht, Streckenwacht, Tarifwacht, Wärmewacht). Neue Erkenntnisse zum Ablauf hier eintragen und für die Schwestern melden.

**Schreiben auf GitHub schonend** (seit 2026-12-16, Andys Ja, gleich in allen sechs Wachten; Anlass: Sperre von n42net 20.11.–16.12.2026, Ursache unbekannt, zuvor viele Schreibzugriffe per API am Stück): Kommentare, Pushes, Freigaben und Einstellungen langsam und gebündelt, nicht viele am Stück und nicht in mehreren Repos in einem Rutsch; keine parallelen Sitzungen, die gleichzeitig per `gh` schreiben. Für Automatisierung ein fine-grained Token nur für die nötigen Repos. Nie ein zweites eigenes Konto, auch nicht als Notfall-Owner.

**Versionsnummer** (seit 2026-11-13, Andys Ja, gleich in allen sechs Wachten): die zweite Ziffer (0.x.0) bei neuen Sensoren, Blueprints oder Funktionen und bei allem mit „Bitte prüfen“; die dritte (0.x.y) nur bei Fehlerbehebungen und geänderten Texten. Nach Vorabversionen gilt zusätzlich Schritt 6.

**Version 1.0** (seit 2026-11-13, Andys Ja, gleich in allen sechs Wachten): 1.0.0 erst, wenn (1) ein paar Wochen kein Eintrag „Bitte prüfen“, keine umgezogenen Attribute und keine geänderte Bedeutung von Werten kamen, (2) der Kern fertig ist und die wichtigen Vorlagen bzw. Quellen von echten Nutzern bestätigt sind, (3) keine Fehlerberichte offen sind und die CI dauerhaft grün ist. Ab 1.0 bekommt alles, was bestehende Automationen, Dashboards oder Einstellungen bricht, eine neue erste Ziffer (2.0.0) und einen Eintrag „Bitte prüfen“. Stand 13.11.: erster Kandidat Streckenwacht (nach 0.10.0 und 2–3 Wochen ohne Fehler), Einspeisewacht zusammen mit dem EEG-2027-Update, Wärmewacht frühestens nach dem Winter.

**Texte vor dem Release** (seit 2026-11-16, Andys Ja, gleich in allen sechs Wachten; Anlass: englische READMEs und Sammeltexte waren mehrere Releases hinterher): Für jeden Eintrag unter „Neu“ und jedes „Geändert“, das Verhalten beschreibt, prüfen – und in der Release-Meldung an Andy in einer Zeile nennen, z. B. „Texte: Funktionsliste ✓, Übersicht ✓, Demo nicht nötig“:

- **README:** Funktionsliste („Was … kann“), bei Großem auch die Einleitung, in `README.md` und (falls vorhanden) `README.en.md`. Den Gleichlauf der Sprachen prüft `tests/test_readme_sync.py` (Abschnitte, Tabellen, Listen, Absätze, Code, Links, Länge; Ausnahmen in `tests/readme_sync_allow.json`); ob der Inhalt stimmt, nur der Mensch.
- **Mehrfach genannte Angaben** überall gleich, z. B. erprobte Quellen bzw. Vorlagen (Hinweis oben, Funktionsliste, Tabelle; bei Wärmewacht prüft das `tests/test_readme_templates.py`).
- **GitHub-Beschreibung** (= Zusammenfassung im Marketplace): `gh repo view <org>/integration --json description`, zweisprachig mit „ · “, höchstens 350 Zeichen. Ändern nur nach Andys Ja.
- **Übersichtsseite** `n42net.github.io/home-assistant/`: Steckbrief in `home-assistant/index.html` und `home-assistant/en.js`. Push veröffentlicht sofort, nur nach Andys Ja.
- **Demo:** Baut sie das nach (`docs/ENTWICKLUNG.md`, Absatz „Demo“)? Sonst mitziehen oder bewusst weglassen und das in der Meldung sagen.

1. Version in `manifest.json`, `const.py` und `pyproject.toml` anheben, `uv lock`; `tests/test_manifest.py` prüft die Gleichheit. „Unveröffentlicht“ in `CHANGELOG.md` zur Version machen und die Release-Notes als `docs/release-notes/vX.md` anlegen (Form unter „Release-Notes“; `tests/test_release_notes.py` prüft sie und vergleicht den deutschen Teil wörtlich mit dem `CHANGELOG.md`). Danach `uv run tools/make_demo.py` laufen lassen und geänderte Dateien unter `docs/demo/` in den Versions-Commit nehmen: Die Demo zeigt die Version und rechnet mit dem Code der Integration, Pages baut nur `main` (Eilwacht 0.3.2 zeigte so noch 0.3.1).
2. `dev` pushen und auf den CI-Lauf **genau dieses Commits** warten (`gh run list --commit <sha>` mit vollem SHA aus `git rev-parse HEAD`, ein Kurz-SHA findet nichts): Push-CI startet manchmal Minuten verspätet, ein älterer grüner Lauf täuscht.
3. `main` vorspulen mit `git push origin dev:main` – **ohne Branch-Wechsel** im Arbeitsverzeichnis (auf dem Netzlaufwerk hat `git switch` schon Dateien verloren, ein Release entstand so auf altem Stand). Danach prüfen, dass `origin/main` auf dem Versions-Commit steht.
4. **Tag pushen, den Rest macht der Bot** (seit 2026-12-14): `git tag vX origin/main && git push origin vX`. Der Workflow „Release“ (`.github/workflows/release-asset.yml`) prüft Tag gegen `manifest.json`, ob der Commit auf `main` liegt und ob es die Notes-Datei gibt, baut die ZIP und legt das Release mit `GITHUB_TOKEN` an: Verfasser ist `github-actions[bot]`, nicht n42net. **Warum:** Bei der Sperre von n42net (20.11.2026) blendete GitHub alle Releases aus, die das Konto angelegt hatte, und HACS bot keine Updates mehr an. Der Workflow setzt Titel = Tag (sonst zeigt HACS „v0.3.0 - 0.3.0“, `update.py` Z. 115–117, geprüft 13.11.) und legt immer ein **reguläres** Release mit `--latest` an, auch für Betas, nie eine Vorabversion: Sonst nimmt HACS den letzten Commit und sucht dort vergeblich die ZIP. Blockiert der Auto-Modus den Tag-Push: Befehl nennen, der Inhaber führt ihn aus – nie umgehen.
5. Workflow „Release“ prüfen (`gh run list --workflow release-asset.yml -L 1`): Das Release muss da sein, `streckenwacht.zip` daran hängen, Verfasser der Bot (`gh api repos/streckenwacht/integration/releases/tags/vX --jq .author.login`). Bricht er ab: Tags sind unveränderlich, also passt das Tag nicht zu `manifest.json`, die nächste Version nehmen; fehlt nur die Notes-Datei, sie auf `dev` nachtragen, nach `main` vorspulen und den Workflow per Hand mit dem Tag starten (er liest die Notes dann von `main`). Per Hand gestartet ersetzt er bei einem bestehenden Release nur die ZIP. **Rückfall**, wenn der Workflow gar nicht geht: `gh release create vX --verify-tag --latest --title vX --notes-file docs/release-notes/vX.md` (Verfasser dann n42net), danach den Workflow per Hand für die ZIP. Ohne ZIP scheitern HACS-Installationen.
6. Prüfen, dass HACS die neue Version sieht: `gh api repos/streckenwacht/integration/releases --jq '.[0].tag_name'` muss das neue Tag sein – HACS nimmt den **ersten** Eintrag dieser Liste, nicht „Latest“. GitHub sortiert sie offenbar nach der Basisversion; innerhalb derselben Basis (`0.1.0b1` … `0.1.0b10`, `0.1.0`) ist die Reihenfolge willkürlich (Tarifwacht 2026-10-27: b10 und 0.1.0 landeten hinter b6, HACS bot keine von beiden an). **Regel:** Nach Vorabversionen die nächste Version mit **höherer Basis** veröffentlichen (`0.1.1` statt `0.1.0` nach `0.1.0b…`), und Vorabnummern zweistellig gar nicht erst erreichen.
7. Bricht eine Sitzung mitten im Release ab: erst den Stand prüfen (`git log origin/dev origin/main`, CI des Commits, `gh release list`), dann weitermachen.

### Release-Notes (seit 2026-11-11, Anlass Wärmewacht-Issue #5)

HACS zeigt den Release-Text in der Update-Entität von HA. Deshalb **Englisch zuerst, Deutsch darunter** (gleich in allen sechs Wachten):

- Erste Zeile `*(German version below · Deutsche Fassung weiter unten)*`, dann `## English` mit der englischen Fassung, dann `## Deutsch` mit dem Abschnitt aus dem `CHANGELOG.md` wörtlich. **Kein eigenes `---`:** HACS hängt die Texte aller Releases zwischen installierter und neuester Version aneinander (höchstens fünf, Einstellung `release_limit`), je mit `# vX` davor und `---` danach (`update.py`, `async_release_notes`, geprüft 11.11.). Deshalb zählen auch die Texte der letzten fünf Releases, nicht nur der neueste.
- Gruppen, nur wenn belegt, in dieser Reihenfolge: **Action needed / Bitte prüfen** (Breaking Changes, alles, was man nach dem Update selbst tun muss), **New / Neu**, **Fixed / Behoben**, **Changed / Geändert**. Das `CHANGELOG.md` hat dieselben Gruppen als `###`.
- Jeder Eintrag: fette Überschrift, dann ein bis drei Sätze (was ändert sich, wen betrifft es, was ist zu tun). Hintergrund (Rechenweg, Quellen, Messwerte) gehört in README oder `docs/ENTWICKLUNG.md`, im Eintrag höchstens ein Link.
- Statt „Anlass: …“ am Ende des Eintrags „(thanks to … / danke an …)“. GitHub-Nutzer mit `@login` (GitHub benachrichtigt sie und zeigt sie als Beitragende am Release), Forum-Nutzer mit ihrem öffentlichen Namen und dem Forum, z. B. „(thanks to suedschwede, simon42 forum)“. Eigene Prüfung: nichts dazuschreiben.
- Im englischen Teil die Begriffe aus `translations/en.json` verwenden, keine eigene Übersetzung von Feldnamen.

„Unveränderliche Releases“ bleibt in GitHub aus, damit der Workflow die ZIP eines bestehenden Release ersetzen kann (Reparatur, Nachreichen); die Tags `v*` schützt das Ruleset.

## Fallstricke und Konventionen (dauerhaft)

- **HA-Tests mit Blueprints und Templates** (gefunden 2026-11-13 beim Release der Blueprints, gleich in allen sechs Wachten): (1) Wer in einem lokalen Test eine eigene `HomeAssistant`-Instanz baut und die Zeitzone setzt, setzt sie danach mit `dt_util.set_default_time_zone(datetime.UTC)` zurück – das Test-Plugin prüft nach jedem Test `DEFAULT_TIME_ZONE is datetime.UTC`, sonst scheitern die folgenden Tests in der CI (lokal ohne Plugin unsichtbar). (2) Automationen mit Zeit-Trigger lassen einen Timer stehen: Test mit `@pytest.mark.parametrize("expected_lingering_timers", [True])` markieren. (3) `homeassistant.helpers.template.extensions.*` gibt es in HA 2026.3 (Job `compat`) noch nicht: solche Importe in Tests absichern und die betroffenen Tests dort überspringen. (4) `integration_entities(<domain>)` findet nur geladene Entitäten (`entity_sources`), keine bloßen Registry-Einträge: in HA-Tests die Integration wirklich einrichten oder `entity_sources` füllen. (5) Optionales Handy in Blueprints nie über die Geräteaktion `domain: mobile_app` (ein leeres Gerät macht die Automation ungültig), sondern `notify.mobile_app_<Gerätename|slugify>` nur mit gewähltem Gerät; `device_attr(None, …)` wirft, `device_name(…)` nicht.
- **Schreiblast klein halten** (viele laufen HA auf SD-Karten): `.storage` nur gedrosselt schreiben (`known_events.py`: höchstens stündlich, erste Änderung plant, `async_flush()` beim Entladen – nie `async_delay_save()` bei jeder Änderung neu aufrufen, das verschiebt den Schreibvorgang endlos). Große oder oft wechselnde Attribute gehören in `_unrecorded_attributes`.
- **Kartenkarte** wird als Dashboard-Ressource angemeldet (`frontend_resource.py`), nicht per `add_extra_js_url` (nur Rückfall bei YAML-Ressourcen) – sonst „Custom element not found“ nach HA-Neustarts. Das JS definiert das Element nur einmal.
- **Fremde Pull Requests** gehen gegen `dev`: CI-Läufe aus Forks muss der Inhaber im PR freigeben („Approve and run workflows“), Mergen und Issue-Schließen ebenfalls im Browser (der Auto-Modus von Claude Code blockiert das). „Schließt #N“ greift nur bei `main` – Issue nach dem Release von Hand schließen. Durchsicht mit Befund-Tabelle, dann Dank im PR.
- **GitHub Actions:** Pfadfilter gelten nicht für Tags (Push-Trigger deshalb auf `branches`); zeitgesteuerte Läufe können sich um Stunden verspäten. Dependabot-Warnungen stammen aus `uv.lock` (Entwicklungsumgebung): `homeassistant` und `pytest-homeassistant` gemeinsam auf dieselbe Version anheben.
- **Öffentliche Texte** (Forum, Release-Notes, Issues) auf Deutsch, Release-Notes nutzerorientiert mit „Neu/Verbessert/Behoben/Intern“; Posten in Foren macht der Inhaber selbst.

## Brand-Bilder

Fertig in `custom_components/streckenwacht/brand/` (HA ≥ 2026.3 lädt sie von dort). Nicht verändern oder neu erzeugen, außer auf ausdrücklichen Wunsch – Details in `docs/BRAND.md`.

## Zurückgestellt

Impressumspflicht und Anfrage bei der Autobahn GmbH zu INRIX sind **auf Wunsch zurückgestellt** (2026-10-02) – nicht von sich aus erneut vorschlagen, erst beim breiteren öffentlichen Bewerben wieder aufgreifen. Die INRIX-Frage selbst ist entschieden (`docs/ENTWICKLUNG.md` Abschnitt 4).
