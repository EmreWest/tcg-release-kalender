# TCG-Release-Kalender

Ein selbst gehosteter Release-Kalender für Sammelkartenspiele (Pokémon, One Piece, Magic: The Gathering, Disney Lorcana, Yu-Gi-Oh!, Riftbound, Star Wars: Unlimited, Flesh and Blood, Union Arena und weitere – 20 Spiele ab Werk, beliebig erweiterbar). Die Oberfläche ist deutsch, die Termine beziehen sich auf Deutschland bzw. die EU.

Besucher filtern nach Spielen, Status und Produkttyp und abonnieren genau diese Auswahl als Kalender in Apple-, Google-, Outlook- oder Thunderbird-Kalender. Neue Sets und Terminverschiebungen landen dann automatisch im eigenen Kalender.

## Funktionen

- Liste, Monats- und Wochenansicht. Jedes Spiel hat eine eigene Farbe, ein Klick auf einen Termin zeigt alle Details.
- Die Leiste mit den Ansichten bleibt beim Scrollen oben stehen; „Heute“ (oder Taste T) springt in jeder Ansicht zum heutigen Datum.
- Archiv mit allen vergangenen Releases, nach Jahr und Monat gruppiert und mit denselben Filtern durchsuchbar. Beim ersten Start werden einmalig die bisherigen Sets aller Spiele abgerufen (rund 1.900 Einträge seit 1993) und bleiben dauerhaft gespeichert.
- Set-Symbole und Logos (automatisch für Magic, Pokémon, Yu-Gi-Oh!, Flesh and Blood, für alle Spiele auch eigene hochladbar) in Liste, Archiv, Detailansicht und Kartenlisten – einmal geladen und lokal gespeichert.
- Deutscher und englischer Set-Name: Ist ein deutscher Name hinterlegt, steht er als Titel, der englische darunter; die Suche findet beide.
- Optional Kartenlisten mit Bildern je Set, mit Cardmarket-Preistrend und -Link je Karte (nur angemeldet sichtbar) und den versiegelten Produkten des Sets (Display, Booster, Bundle …), pro Spiel in der Verwaltung freischaltbar, mit eigener Übersicht aller Sets (`/karten`). Daten und Bilder werden einmal abgerufen und lokal gespeichert.
- Eigene Logos je Spiel: In der Verwaltung hochladen, sie erscheinen in den Filtern, an den Terminen und in der Detailansicht.
- Kalender-Abo (`webcal://`) mit den gewählten Filtern; einzelne Termine lassen sich auch als `.ics`-Datei speichern.
- Helles und dunkles Design (folgt standardmäßig der Systemeinstellung, umschaltbar).
- Status je Termin: Gerücht, Angekündigt, Bestätigt, Verschoben, Abgesagt; „Erschienen“ ergibt sich automatisch aus dem Datum.
- Ungefähre Termine („ca. März“, „ca. Q2“) werden als solche gekennzeichnet und lassen sich ausblenden.
- Prerelease-Termine optional als eigene Einträge.
- Markierung „Neu“ und „Geändert“ für alles, was sich seit dem letzten Besuch getan hat.
- Änderungsprotokoll auf der Seite und als Atom-Feed (`/feed.xml`).
- Benachrichtigungen bei Änderungen per Discord-Webhook oder beliebigem JSON-Webhook.
- Teilbare Links: Filter, Ansicht und geöffneter Termin stehen in der Adresse.
- Verwaltung mit Passwortschutz: Termine und Spiele (Name, Farbe, Reihenfolge) pflegen, Vorschläge prüfen, JSON-Import und -Export.
- Automatischer Abgleich mit offenen Daten-APIs für Magic, Yu-Gi-Oh!, Star Wars: Unlimited, Flesh and Blood und Pokémon (deutsche Ausgaben), optional zusätzlich mit dem TCGplayer-Katalog für alle übrigen Spiele – ohne Kosten und ohne manuelles Zutun.
- Optional Recherche mit Claude für alle anderen Spiele: Neue Sets und Terminänderungen aus offiziellen Quellen werden automatisch übernommen, alles Unsichere landet als Vorschlag zur Prüfung.
- Eigener Titel, Untertitel, Logo und Favicon, einstellbar in der Verwaltung.
- Auf Mobilgeräten einmalig ein Hinweis mit Anleitung, wie man die Seite auf den Home-Bildschirm legt; sie startet dann wie eine App.
- Speicher-Hinweis nach § 25 TDDDG: keine Cookies, kein Tracking; Komfort-Funktionen speichern erst nach Einwilligung.
- Impressum und Datenschutzerklärung mit Vorlagen, pflegbar in der Verwaltung.

## Schnellstart mit Docker

Ein fertiges Image für amd64 und arm64 (z. B. Raspberry Pi) liegt in der GitHub Container Registry. Es muss nichts selbst gebaut werden.

1. Einen Ordner anlegen, z. B. `tcg-kalender`.
2. Darin die beiden Dateien unten anlegen: `docker-compose.yml` und `.env`.
3. In der `.env` mindestens `ADMIN_PASSWORT` setzen.
4. Starten:

```bash
docker compose up -d
```

Danach:

- Kalender: `http://<server>:8085/`
- Verwaltung: `http://<server>:8085/admin` – leitet zur Anmeldeseite `/login` (Benutzer und Passwort aus der `.env`)

### docker-compose.yml

```yaml
services:
  tcg-kalender:
    image: ghcr.io/emrewest/tcg-release-kalender:latest
    container_name: tcg-kalender
    restart: unless-stopped
    ports:
      - "8085:8000"
    volumes:
      - ./data:/data
    env_file: .env
```

Den Port links (`8085`) nach Bedarf anpassen.

### .env

```env
# Einstellungen für den TCG-Release-Kalender
ADMIN_USER=admin
ADMIN_PASSWORT=hier-ein-langes-passwort

# Öffentliche Adresse der Seite, z. B. https://kalender.example.org (leer = automatisch)
OEFFENTLICHE_URL=
# Domain für die IDs der Kalendereinträge – nach dem ersten Abo nicht mehr ändern
UID_DOMAIN=tcg-kalender.local

# Startwerte für Titel und Untertitel – später in der Verwaltung unter „Darstellung“ änderbar
SEITENTITEL=TCG-Release-Kalender
SEITENUNTERTITEL=

# Startwert für die automatisch abgeglichenen Daten-APIs: alle, leer (= aus) oder eine Liste aus
# scryfall, ygoprodeck, swudb, fabcube, tcgdex, tcgcsv – danach in der Verwaltung unter „System“ umschaltbar
QUELLEN=alle
QUELLEN_INTERVALL_STUNDEN=12
# Vergangene Releases beim ersten Start einmalig ins Archiv laden (1 = an, 0 = aus)
HISTORIE=1
# Kartenlisten (in der Verwaltung je Spiel freischalten): Abstand der automatischen Aktualisierung, 0 = aus
KARTEN_INTERVALL_STUNDEN=24

# Optional: Kartenbilder aus dem Container cardscan-stammdaten, z. B. http://192.168.1.10:8002 (leer = aus)
STAMMDATEN_URL=

# Optional: automatische Recherche mit Claude für alle anderen Spiele
ANTHROPIC_API_KEY=
CLAUDE_MODEL=claude-sonnet-5-5
CHECK_INTERVALL_TAGE=7
CHECK_STUNDE=6
CLAUDE_MAX_SUCHEN_PRO_SPIEL=6
# Startwert für die automatische Übernahme: aus, offiziell oder alle (in der Verwaltung änderbar)
CLAUDE_AUTO_UEBERNAHME=offiziell

# Optional: Benachrichtigungen bei Änderungen
DISCORD_WEBHOOK_URL=
WEBHOOK_URL=
WEBHOOK_SPIELE=
WEBHOOK_ARTEN=neu,verschoben,geaendert,geloescht
```

Leere Werte bedeuten „aus“. Was die einzelnen Einstellungen bewirken, steht unter [Konfiguration](#konfiguration).

Die Daten liegen in `./data/kalender.db` (SQLite). Beim ersten Start wird eine Liste aktueller Termine eingespielt; danach wird sie nie wieder überschrieben.

### Ohne Compose

```bash
docker run -d --name tcg-kalender -p 8085:8000 -v "$PWD/data:/data" \
  -e ADMIN_PASSWORT=geheim ghcr.io/emrewest/tcg-release-kalender:latest
```

### Aktualisieren

```bash
docker compose pull && docker compose up -d
```

Das Image wird bei jeder Änderung am Code und zusätzlich einmal pro Woche neu gebaut, damit Sicherheitsupdates des Basis-Images enthalten sind. Verfügbare Tags:

| Tag | Bedeutung |
|---|---|
| `latest` | aktueller Stand von `main` |
| `1.2.3`, `1.2` | feste Version (sobald Versionen getaggt werden) |
| `sha-abc1234` | ein bestimmter Commit |

## Konfiguration

Alle Einstellungen laufen über Umgebungsvariablen (in der `.env`).

| Variable | Bedeutung | Standard |
|---|---|---|
| `ADMIN_USER` | Benutzername für `/admin` | `admin` |
| `ADMIN_PASSWORT` | Passwort für `/admin`. Ohne Passwort ist die Verwaltung gesperrt. | leer |
| `OEFFENTLICHE_URL` | Adresse, unter der die Seite erreichbar ist, z. B. `https://kalender.example.org`. Wird für Links im Feed, in Kalendereinträgen und Benachrichtigungen verwendet. | wird aus der Anfrage ermittelt |
| `UID_DOMAIN` | Domain für die eindeutigen IDs der Kalendereinträge. Nach dem ersten Abo nicht mehr ändern, sonst entstehen doppelte Einträge. | `tcg-kalender.local` |
| `SEITENTITEL` | Startwert für Überschrift, Browser-Tab und Kalendername. Danach in der Verwaltung unter „Darstellung“ änderbar. | `TCG-Release-Kalender` |
| `SEITENUNTERTITEL` | Startwert für den Untertitel | kurzer Beschreibungstext |
| `QUELLEN` | Startwert für die aktiven Daten-APIs: `alle`, leer (= aus) oder kommagetrennt aus `scryfall`, `ygoprodeck`, `swudb`, `fabcube`, `tcgdex`, `tcgcsv`. Danach in der Verwaltung unter „System“ umschaltbar. | `alle` |
| `QUELLEN_INTERVALL_STUNDEN` | Abstand des Abgleichs in Stunden | `12` |
| `HISTORIE` | Vergangene Releases beim ersten Start einmalig ins Archiv laden (`1`/`0`). Unabhängig von `QUELLEN`. | `1` |
| `KARTEN_INTERVALL_STUNDEN` | Abstand, in dem freigeschaltete Kartenlisten aktualisiert werden (neue Sets, Spoiler, fehlende Bilder); `0` = nur manuell | `24` |
| `STAMMDATEN_URL` | Optional: Adresse des Containers `cardscan-stammdaten`, z. B. `http://192.168.1.10:8002`. Neue Kartenbilder, die es dort gibt, reicht der Kalender in 400 px durch und speichert sie nicht selbst. Bereits gespeicherte Bilder bleiben. Fehlt ein Bild dort, lädt er es wie bisher. Zum Abschalten leeren, der Kalender lädt die Bilder dann wieder selbst. | leer |
| `TZ` | Zeitzone des Containers | `Europe/Berlin` |
| `ANTHROPIC_API_KEY` | Aktiviert die automatische Recherche (siehe unten) | leer |
| `CLAUDE_MODEL` | Modell für die Recherche | `claude-sonnet-5-5` |
| `CLAUDE_WEBSEARCH_TOOL` | Version des Websuche-Tools | `web_search_20250305` |
| `CLAUDE_MAX_SUCHEN_PRO_SPIEL` | Websuchen je Spiel und Durchlauf | `6` |
| `CHECK_INTERVALL_TAGE` | Abstand der Recherche in Tagen, `0` schaltet sie ab | `7` |
| `CHECK_STUNDE` | Frühester Start der Recherche (Stunde, Ortszeit) | `6` |
| `CLAUDE_AUTO_UEBERNAHME` | Startwert für die automatische Übernahme: `aus`, `offiziell` oder `alle`. Danach in der Verwaltung änderbar. | `aus` |
| `DISCORD_WEBHOOK_URL` | Änderungen an einen Discord-Kanal schicken | leer |
| `WEBHOOK_URL` | Änderungen als JSON an eine beliebige Adresse schicken (z. B. Home Assistant, n8n) | leer |
| `WEBHOOK_SPIELE` | Nur Änderungen dieser Spiele senden, z. B. `pokemon,onepiece` | alle |
| `WEBHOOK_ARTEN` | Welche Änderungen gesendet werden | `neu,verschoben,geaendert,geloescht` |

## Erreichbarkeit und HTTPS

Google Kalender holt Abos von Googles Servern ab. Dafür muss die Seite öffentlich per HTTPS erreichbar sein, zum Beispiel hinter einem Reverse Proxy (Caddy, Traefik, Nginx Proxy Manager) oder einem Cloudflare Tunnel. Apple-Kalender ruft Abos direkt vom Gerät ab; im Heimnetz oder über VPN reicht dort eine interne Adresse.

Beispiel für Caddy:

```
kalender.example.org {
    reverse_proxy tcg-kalender:8000
}
```

Die Verwaltung ist per Anmeldeseite geschützt (`/login`, auf allen öffentlichen Seiten unten als „Anmelden“ verlinkt; danach geht es zurück auf die Seite, von der man kam). Angemeldet erscheint oben „Verwaltung“ und unten „Abmelden“.

- Sitzungs-Cookie: HttpOnly, SameSite=Strict, über HTTPS mit Secure; gültig 12 Stunden, mit „Angemeldet bleiben“ 30 Tage. Die Sitzungen liegen serverseitig in der Datenbank (nur als Hash): Abmelden macht den Cookie sofort ungültig, ein Neustart nicht. Ein geändertes `ADMIN_PASSWORT` beendet alle Sitzungen.
- Nach 5 Fehlversuchen ist die Anmeldung von dieser Adresse 15 Minuten gesperrt, nach 30 Fehlversuchen insgesamt (viele Adressen) für alle. Bestehende Sitzungen bleiben davon unberührt. Gezählt wird der letzte Eintrag in `X-Forwarded-For`, also der, den der Reverse Proxy anhängt (bei HAProxy die Option „forwardfor“); vorne selbst eingetragene Adressen helfen einem Angreifer nicht.
- Für Skripte funktionieren Benutzer und Passwort per HTTP Basic Auth weiterhin, mit derselben Sperre.
- Ein langes, zufälliges `ADMIN_PASSWORT` (20+ Zeichen) ist der wichtigste Schutz.

Öffentlich nur über HTTPS betreiben. Wer mag, beschränkt `/login`, `/admin` und `/api/admin/*` im Reverse Proxy zusätzlich auf das eigene Netz.

## Kalender abonnieren

Auf der Seite die gewünschten Filter setzen und auf „Abonnieren“ tippen. Der Link lässt sich auch von Hand bauen:

```
https://kalender.example.org/kalender.ics?spiele=pokemon,onepiece&status=bestaetigt,angekuendigt&prerelease=1
```

| Parameter | Werte | Standard |
|---|---|---|
| `spiele` | IDs der Spiele, kommagetrennt. Die Standard-IDs: `pokemon`, `onepiece`, `magic`, `lorcana`, `yugioh`, `riftbound`, `swu`, `gundam`, `digimon`, `dbfw`, `fab`, `unionarena`, `weiss`, `vanguard`, `shadowverse`, `hololive`, `fftcg`, `sorcery`, `grandarchive`, `cyberpunk` | alle |
| `status` | `geruecht`, `angekuendigt`, `bestaetigt`, `verschoben`, `abgesagt`, `erschienen` | alle |
| `typ` | `hauptset`, `spezialset`, `deck`, `sonstiges` | alle |
| `prerelease` | `1` = Prerelease-Termine als eigene Einträge | aus |
| `ungenau` | `0` = nur Termine mit festem Tag | an |
| `rueckblick` | wie viele Tage zurück der Kalender reicht | `90` |
| `name` | eigener Kalendername | automatisch |

Ändert sich ein Termin, behält er seine ID. Kalender-Apps aktualisieren den vorhandenen Eintrag, statt einen zweiten anzulegen.

## Darstellung anpassen

Unter Verwaltung → Darstellung:

- Titel: steht oben auf der Seite, im Browser-Tab, als Name des abonnierten Kalenders und im Feed.
- Untertitel: die Zeile unter dem Titel; leer lassen, um sie auszublenden.
- Logo: erscheint links neben dem Titel. Enthält dein Logo den Namen schon, kannst du den Titel daneben ausblenden; er bleibt dann für Screenreader und im Browser-Tab erhalten.
- Favicon: das Symbol im Browser-Tab und auf dem Homescreen. Ohne eigenes Favicon wird das Logo verwendet.

`SEITENTITEL` und `SEITENUNTERTITEL` in der `.env` sind nur Startwerte; was du in der Verwaltung speicherst, hat Vorrang.

## Impressum, Datenschutz und Speicher-Hinweis

Die Seite setzt keine Cookies und bindet nichts von fremden Servern ein. Einige Werte speichert sie im lokalen Speicher des Browsers (localStorage); sie verlassen das Gerät nie. Rechtlich gilt dafür trotzdem § 25 TDDDG, deshalb wird unterschieden:

| Schlüssel | Zweck | Einwilligung nötig |
|---|---|---|
| `tcg-design` | selbst gewähltes Design (nur gespeichert, wenn umgeschaltet wird) | nein |
| `tcg-einwilligung` | Entscheidung zum Speicher-Hinweis | nein |
| `tcg-homescreen-hinweis` | Home-Bildschirm-Hinweis wurde schon gezeigt | nein |
| `tcg-filter` | gemerkte Filter und Ansicht | ja |
| `tcg-letzter-besuch` | Markierung „Neu“ und „Geändert“ | ja |

Beim ersten Besuch erscheint unten ein kleiner Hinweis mit zwei gleichwertigen Schaltflächen, „Nur notwendige“ und „Alle erlauben“. Er überdeckt nichts und lässt sich jederzeit über „Speicher-Einstellungen“ im Fuß der Seite wieder öffnen; ein Widerruf löscht die Komfort-Daten sofort.

Auf Smartphones und Tablets erscheint danach einmalig ein Hinweis mit kurzer Anleitung (iPhone/iPad, Android Chrome, Samsung Internet, Firefox), wie man die Seite auf den Home-Bildschirm legt. Wo der Browser es anbietet, gibt es direkt eine Schaltfläche dafür. Der Hinweis lässt sich wegklicken und verschwindet nach 15 Sekunden von selbst; beim Antippen pausiert der Countdown. Auf Desktop-Rechnern und in der bereits installierten App erscheint er nicht.

Unter Verwaltung → Rechtliches pflegst du Impressum und Datenschutzerklärung. Für beide gibt es Vorlagen, die genau beschreiben, was diese Software speichert und verarbeitet; die Felder in eckigen Klammern füllst du aus. Sobald ein Text gespeichert ist, erscheint der Link im Fuß der Seite. Die Vorlagen ersetzen keine Rechtsberatung.

## Neue Spiele bei bestehenden Installationen

Kommen mit einem Update neue Spiele in die Startdaten, werden sie beim nächsten Start einmalig ergänzt, samt bekannter Termine. Spiele, die du danach löschst, kommen nicht wieder.

## Termine pflegen

In der Verwaltung unter `/admin`:

- Vorschläge: Was die automatische Recherche oder ein Import gefunden hat. Übernehmen, vor dem Übernehmen bearbeiten oder ablehnen. Bei Änderungen wird alt gegen neu angezeigt.
- Termine: Alle Einträge anlegen, bearbeiten, löschen. Wird das Datum eines bestätigten Termins geändert, gilt er automatisch als „Verschoben“ und das alte Datum bleibt sichtbar – außer du setzt den Status selbst.
- Spiele: Name, Farbe, Logo und Reihenfolge ändern, neue Spiele hinzufügen. Spiele mit Terminen lassen sich nicht löschen.

### Logos

Das Projekt enthält keine Logos. Wer welche zeigen möchte, lädt sie unter Verwaltung → Spiele hoch (PNG, WebP, JPEG oder SVG, höchstens 1 MB; SVGs mit Skripten werden abgelehnt). Sie werden in `data/logos/` gespeichert. Ohne Logo zeigt die Seite den Farbpunkt des Spiels. Logos von Sammelkartenspielen sind in der Regel markenrechtlich geschützt; ob du sie auf deiner Seite verwenden darfst, klärst du bitte selbst, etwa über die Richtlinien des Herstellers oder eine Händlervereinbarung.
- Import: Vorschläge als JSON einfügen (Format unten).
- System: Status der Recherche und der Benachrichtigungen, Datensicherung als JSON.

Bei Monats- oder Quartalsangaben ist das Datum der erste Tag des Zeitraums (z. B. `2027-04-01` mit Genauigkeit „Quartal“ für Q2 2027).

## Datenquellen (automatisch)

Für einige Spiele gibt es offene, frei nutzbare Daten-APIs. Der Container gleicht sie standardmäßig alle 12 Stunden ab; einzeln an- und abschalten lassen sie sich unter Verwaltung → System:

| Quelle | Spiel | Liefert |
|---|---|---|
| [Scryfall](https://scryfall.com/docs/api) | Magic: The Gathering | alle angekündigten Sets mit weltweitem Release-Datum, inkl. Commander-Decks |
| [YGOPRODeck](https://ygoprodeck.com/api-guide/) | Yu-Gi-Oh! | Sets mit TCG-Termin (Europa/Nordamerika), sobald die ersten Karten bekannt sind |
| [SWU-DB](https://www.swu-db.com/api) | Star Wars: Unlimited | Hauptsets, Icons-Sets und Twin-Suns-Decks mit Release-Datum, oft Monate im Voraus |
| [The FaB Cube](https://github.com/the-fab-cube/flesh-and-blood-cards) | Flesh and Blood | Booster-Sets, Armory-, Blitz- und Silver-Age-Decks, Mastery Packs, sobald sie im Datensatz stehen |
| [TCGdex](https://tcgdex.dev/) | Pokémon | deutsche Ausgaben mit deutschem Set-Namen und Erscheinungsdatum; neue Sets erscheinen dort erst kurz vor Release |
| [TCGCSV](https://tcgcsv.com/) (TCGplayer-Katalog) | One Piece, Lorcana, Riftbound, Gundam, Digimon, Dragon Ball Super Fusion World, Union Arena, Weiß Schwarz, Vanguard, Shadowverse: Evolve, hololive OCG, Final Fantasy, Sorcery, Grand Archive, Cyberpunk | Sets mit Termin laut TCGplayer (US-Handel), Promos und Prerelease-Karten ausgefiltert; kommende Sets oft erst wenige Wochen vorher. Bestehende Termine werden nur verknüpft, nicht angeglichen. |

So arbeitet der Abgleich:

- Neue Sets werden direkt als „Bestätigt“ angelegt.
- Bestehende Termine werden über Name oder Set-Code zugeordnet und beim ersten Treffer an die Quelle angeglichen (gilt als Korrektur, nicht als Verschiebung).
- Ändert sich ein Termin später in der Quelle, wird er übernommen und als „Verschoben“ markiert.
- Deine manuellen Änderungen bleiben erhalten, solange sich der Wert in der Quelle nicht ändert.
- Löschst du einen Termin in der Verwaltung, wird er nicht wieder angelegt.

Unter Verwaltung → System siehst du das Ergebnis des letzten Abgleichs und kannst ihn sofort starten. Der Container braucht dafür ausgehenden Zugriff auf `api.scryfall.com`, `db.ygoprodeck.com`, `api.swu-db.com`, `raw.githubusercontent.com`, `api.tcgdex.net` und `tcgcsv.com`.

Für One Piece, Lorcana, Digimon und die übrigen Spiele kennt der TCGplayer-Katalog kommende Sets meist erst kurz vor Release, und die Termine sind US-Termine. Herstellerankündigungen mit langem Vorlauf liefert dort die Recherche mit Claude. Eigene Scraper für die Herstellerseiten sind bewusst nicht eingebaut: Sie brechen bei jedem Redesign, viele Seiten blocken automatisierte Abrufe, und manche Nutzungsbedingungen schließen sie aus.

### Archiv und einmaliger Historien-Import

Vergangene Releases verschwinden aus der Liste und stehen im Archiv (Reiter „Archiv“). Monats- und Wochenansicht zeigen beim Zurückblättern ebenfalls die archivierten Termine.

Beim ersten Start ruft der Container einmalig alle bisherigen Sets aus den Quellen oben ab – unabhängig davon, welche Quellen für den laufenden Abgleich aktiv sind. Das dauert etwa eine Minute. Danach liegen die Einträge dauerhaft in der Datenbank und werden nicht erneut abgerufen:

- Vergangene Sets erscheinen nicht im Änderungsprotokoll und lösen keine Benachrichtigungen aus.
- Bereits vorhandene Termine werden nur verknüpft; ihr Datum bleibt unverändert.
- Gelöschte Einträge werden nicht wieder angelegt.

Unter Verwaltung → System zeigt die Karte „Archiv (Historie)“, wann jede Quelle importiert wurde. Dort lässt sich der Import erneut anstoßen, etwa nach dem Anlegen eines neuen Spiels; bereits vorhandene Einträge werden dabei nicht doppelt angelegt. Mit `HISTORIE=0` entfällt der automatische Import beim Start.

Hinweis zu alten Daten: Bei manchen frühen Sets (vor allem aus dem TCGplayer-Katalog) ist das Datum das US-Erscheinungsdatum oder das Datum, an dem das Set in den Katalog aufgenommen wurde. Einzelne Einträge lassen sich in der Verwaltung korrigieren.

## Kartenlisten mit Bildern (optional)

Für jedes Spiel lässt sich unter Verwaltung → Kartenlisten eine Kartenliste je Set freischalten. Standardmäßig ist alles aus, und auf der öffentlichen Seite ist nichts davon zu sehen.

Ablauf:

1. Spiel freischalten (Haken setzen).
2. „Daten abrufen“ klicken. Der Container ordnet die Sets im Kalender ihren Sets in der Datenquelle zu, lädt die Kartenlisten und danach alle Bilder. Der Fortschritt steht in der Verwaltung, ein Abruf lässt sich abbrechen und später fortsetzen.
3. Danach hat jedes Set mit Kartenliste in der Detailansicht einen Knopf „Kartenliste“ (Seite `/karten/{id}`) und in Liste und Archiv einen kleinen Hinweis. Die Kartenseite bietet Suche, Filter nach Seltenheit und eine Großansicht mit Blättern (Pfeiltasten oder Wischen).
4. Oben auf der Seite erscheint der Knopf „Kartenlisten“. Er führt zur Übersicht aller Sets mit Kartenliste (`/karten`), filterbar nach Spiel und durchsuchbar – unabhängig vom Kalender.

Speicherung und Aktualisierung:

- Listen liegen in der Datenbank, Bilder als WebP (400 px breit) unter `data/karten/`. Beides überlebt Neustarts, `docker compose pull` und neue Container.
- Jedes Bild wird genau einmal geladen. Besucher laden Bilder nur von deinem Server, nie von fremden.
- Automatisch (alle `KARTEN_INTERVALL_STUNDEN`) werden nur die Listen neuer und kommender Sets aktualisiert – dort kommen während der Spoiler-Phase laufend Karten dazu – und fehlende Bilder ergänzt. „Alle Listen neu“ lädt bei Bedarf auch ältere Listen neu, vorhandene Bilder bleiben. Wird der Container währenddessen neu gestartet, geht der Lauf danach mit den noch nicht erneuerten Sets weiter.
- Wird ein Container mitten im ersten Abruf neu gestartet, geht es nach etwa zwei Minuten automatisch weiter. Nach einem Abbruch in der Verwaltung geht es erst mit einem erneuten Klick weiter.
- Ausschalten blendet alles aus, die Daten bleiben erhalten. „Löschen“ entfernt Listen und Bilder des Spiels vollständig.

Datenquellen und Platzbedarf (alle Sets im Kalender, grob geschätzt):

| Spiel | Quelle | Platz |
|---|---|---|
| Magic: The Gathering | Scryfall (rund 85.000 Karten inklusive Varianten, erster Abruf etwa 2 Stunden) | 4–5 GB |
| Yu-Gi-Oh! | YGOPRODeck (Bilder werden wie dort verlangt einmal geladen und selbst ausgeliefert; Nachdrucke teilen sich ein Bild) | 0,5–1 GB |
| Pokémon | TCGdex, deutsche Karten (der erste Abruf dauert wegen der Seltenheiten je Karte länger) | etwa 1 GB |
| Star Wars: Unlimited | SWU-DB (inklusive Hyperspace-, Showcase- und Prestige-Varianten) | etwa 0,25 GB |
| Flesh and Blood | The FaB Cube | etwa 0,5 GB |
| Alle übrigen Spiele | TCGplayer-Katalog über TCGCSV | je nach Spiel 0,1–2 GB |

Zusätzlich braucht der Container ausgehenden Zugriff auf `cards.scryfall.io`, `images.ygoprodeck.com`, `cdn.swu-db.com`, `assets.tcgdex.net`, `tcgplayer-cdn.tcgplayer.com` und `legendstory-production-s3-public.s3.amazonaws.com`.

Hinweise:

- Ein Set bekommt nur dann eine Kartenliste, wenn es einem Set in der Quelle zugeordnet werden kann (gleicher Name oder Set-Code). Manuell angelegte Termine mit abweichendem Namen bleiben ohne Liste.
- Fehlt in der Datenquelle ein Kartenbild (z. B. bei Pokémon-Sonderserien wie der „30th Classic Collection“), wird das Bild aus dem TCGplayer-Katalog genommen.
- Bei manchen Herstellern sind die Bilder Pressebilder mit „SAMPLE“-Aufdruck (z. B. One Piece, Dragon Ball Super, Gundam aus dem TCGplayer-Katalog).
- Die Kartenbilder sind urheberrechtlich geschützt. Prüfe vor dem Freischalten, ob die Nutzung auf deiner Seite zulässig ist.

### Cardmarket-Preise

Standardmäßig an (abschaltbar unter Verwaltung → Kartenlisten). Preise und Cardmarket-Links sieht nur die angemeldete Verwaltung; öffentliche Besucher sehen Kartenlisten und Produkte ohne beides (der Server liefert sie ohne Anmeldung gar nicht aus). Cardmarket veröffentlicht Produktkatalog und Preisführer täglich als freie Dateien; der Container lädt sie einmal am Tag für die Spiele mit freigeschalteten Kartenlisten und zeigt je Karte den Preistrend, in der Großansicht zusätzlich 30-Tage-Schnitt, günstigstes Angebot und Foil-Trend, sowie einen Link zu Cardmarket. Die Kartenseite lässt sich nach Preis sortieren.

- Magic und Pokémon werden über die Cardmarket-Produktnummer der Datenquelle zugeordnet, alle anderen Spiele über Erweiterung, Kartennummer und Namen.
- Gibt es mehrere Versionen einer Karte (normale und Alternate-Art-Version, verschiedene Seltenheiten), werden sie über die Preisreihenfolge einander zugeordnet: Die eigenen Karten werden nach dem TCGplayer-Marktpreis des Sets geordnet (fehlt der, nach Seltenheit), die Cardmarket-Versionen nach Preistrend, dann wird paarweise zugeordnet. So landet z. B. bei Pokémon die meist teurere Special Illustration Rare richtig, auch wenn die Mega Hyper Rare (Gold) die höhere Seltenheit ist. Die Großansicht weist auf diese Zuordnung hin. Lässt es sich nicht entscheiden (z. B. zwei gleichwertige Versionen), stehen Preisspanne und ein Link auf die Versionsliste bei Cardmarket da.
- Für Union Arena, Shadowverse: Evolve, hololive OCG und Grand Archive führt Cardmarket keine Einzelkarten, für Weiß Schwarz nur ältere Sets.
- Nötig ist ausgehender Zugriff auf `downloads.s3.cardmarket.com`.

### Produkte je Set

Mit den Kartenlisten lädt der Container auch die versiegelten Produkte jedes Sets aus dem TCGplayer-Katalog (Display, Booster, Bundle, Top-Trainer-Box, Blister …) samt Produktbild; Kartons, Code-Karten und Händler-Sonderausgaben werden weggelassen. Sie stehen auf der Kartenseite und in der Detailansicht des Kalenders unter „Produkte in diesem Set“ mit Preistrend und Cardmarket-Link. Auch die kleinen Displays (bei Pokémon 18 Booster, bei TCGplayer „Half Booster Box“) sind dabei. Die Namen werden ins Deutsche übertragen, wenn das Muster passt (z. B. „Surging Sparks Elite Trainer Box“ → „Stürmische Funken Top-Trainer-Box“), sonst bleibt der englische Name. Hat ein Set noch keine Karten, aber schon Produkte, führt der Knopf in der Detailansicht zu „Produkte“.

### Mehrere Wellen

Termine wie „30th Celebration Premium (Welle 4)“ bekommen automatisch die Kartenliste des Sets, dessen Name am längsten übereinstimmt (hier „30th Celebration“).

## Offizielle Herstellerseiten

Unter jedem Termin steht für Besucher ein Link auf die Seite des Herstellers, im Kalender-Abo ebenso. Welche Seite, entscheidet diese Reihenfolge:

1. die in der Verwaltung beim Termin eingetragene „Offizielle Seite“,
2. eine automatisch gefundene Produktseite: Einmal am Tag lädt der Container die Produktübersichten der Hersteller (pokemon.com, magic.wizards.com, yugioh-card.com, onepiece-cardgame.com, digimoncard.com, dbs-cardgame.com, cf-vanguard.com, ws-tcg.com u. a.) und ordnet Links nur zu, wenn der Set-Name eindeutig passt; bei One Piece, Gundam und Shadowverse zusätzlich über den Set-Code (OP-18 → `op18.html`), bei Yu-Gi-Oh! über den Namen, übernommen nur, wenn der Seitentitel Code bzw. Namen enthält. Ableger wie Commander-Decks, weitere Wellen oder Tins bekommen die Seite ihres Hauptsets. Das betrifft kommende und bis zu 180 Tage alte Termine,
3. die Quelle des Termins, wenn sie auf einer Seite des Herstellers liegt (z. B. aus der Claude-Recherche, die gezielt nach offiziellen Seiten sucht und nur Adressen auf der Domain des Herstellers vorschlagen darf),
4. sonst die Produktübersicht des Herstellers („Produkte bei …“).

Die eigentliche Datenquelle (TCGdex, TCGplayer, Fan-Seiten) sieht nur die angemeldete Verwaltung. Termine liest der Container von den Herstellerseiten weiterhin nicht aus; es geht nur um die Links.

## Set-Symbole und Logos

Standardmäßig an (abschaltbar unter Verwaltung → Darstellung). Kurz nach dem Start und danach täglich holt der Container, was die Datenquellen anbieten:

| Spiel | Was | Quelle |
|---|---|---|
| Magic: The Gathering | Set-Symbol (SVG, im dunklen Design hell dargestellt) | Scryfall |
| Pokémon | Set-Logo (deutsch, sonst englisch), Set-Symbol, sofern TCGdex es bereitstellt | TCGdex |
| Yu-Gi-Oh! | Produktbild des Sets | YGOPRODeck |
| Flesh and Blood | Set-Logo, wo vorhanden | The FaB Cube |

Fehlt bei Pokémon das deutsche Logo oder Kartenbild, wird das englische verwendet. Für die übrigen Spiele liefern die Quellen keine Symbole.

Eigene Bilder: Unter Verwaltung → Termine → Bearbeiten lassen sich für jeden Termin ein Set-Logo und ein Set-Symbol hochladen (PNG, WebP, JPEG oder SVG, höchstens 1 MB; Rasterbilder werden verkleinert und als WebP gespeichert, SVGs mit Skripten abgelehnt). Eigene Bilder haben Vorrang vor den automatisch gefundenen und werden beim täglichen Abgleich nicht überschrieben; nach dem Entfernen gilt wieder das automatische Bild. So lassen sich auch Spiele ohne Symbol-Quelle (One Piece, Lorcana …) ausstatten.

Im selben täglichen Lauf werden deutsche Set-Namen ergänzt, wo ein Termin noch keinen hat: Pokémon aus TCGdex, Magic aus MTGJSON (dort gepflegt bis etwa 2023, zusätzlich nötig: `mtgjson.com`). Für alle anderen Spiele trägst du den deutschen Namen in der Verwaltung beim Termin ein; die Claude-Recherche schlägt ihn ebenfalls vor. Eingetragene Namen werden nie überschrieben. Die Dateien liegen unter `data/setbilder` (insgesamt nur wenige MB), werden nur einmal geladen und ausschließlich von deinem Server ausgeliefert. Symbole stehen vor dem Set-Namen, Logos rechts im Eintrag, in der Detailansicht und auf den Kartenseiten. Zusätzlich nötig ist ausgehender Zugriff auf `svgs.scryfall.io` und `dhhim4ltzu1pj.cloudfront.net`.

## Automatische Recherche mit Claude (optional)

Mit gesetztem `ANTHROPIC_API_KEY` (erhältlich unter https://console.anthropic.com) durchsucht der Container im eingestellten Abstand für jedes Spiel einzeln das Web nach neuen Sets und Terminänderungen. Die Ergebnisse erscheinen als Vorschläge in der Verwaltung; ohne deine Bestätigung ändert sich nichts. Unter „System“ lässt sich ein Durchlauf auch sofort starten.

Pro Durchlauf fallen API-Kosten für Tokens und Websuchen an. Die aktuellen Preise stehen unter https://docs.claude.com/en/docs/about-claude/pricing.

Spiele, die bereits über eine Datenquelle mit Vorlauf abgeglichen werden (Magic, Yu-Gi-Oh!, Star Wars: Unlimited, Flesh and Blood), überspringt die Recherche, um Kosten zu sparen. Einzeln lassen sie sich unter „System“ trotzdem recherchieren.

### Automatische Übernahme

Unter Verwaltung → System → „Gefundene Vorschläge“ legst du fest, was mit den Ergebnissen passiert:

| Einstellung | Verhalten |
|---|---|
| Aus | Alle Vorschläge warten auf deine Prüfung. |
| Offizielle Quellen | Automatisch übernommen wird, wenn die Quelle auf einer Domain aus der Liste offizieller Quellen liegt und der Termin ein festes Tagesdatum hat. Neue Sets zusätzlich nur mit Status „Bestätigt“. Alles andere bleibt zur Prüfung liegen. |
| Alle | Jeder Vorschlag wird sofort übernommen. |

Die Liste offizieller Quellen ist mit den Herstellerseiten vorbelegt und lässt sich dort bearbeiten (eine Domain pro Zeile, Subdomains zählen mit). Jede automatische Übernahme erscheint im Änderungsprotokoll und, falls eingerichtet, als Benachrichtigung. Vorschläge aus dem manuellen Import werden nie automatisch übernommen.

Ohne API-Key funktioniert alles andere wie gewohnt. Vorschläge lassen sich dann über den Import einspielen.

## Vorschlagsformat für den Import

```json
[
  {
    "aktion": "neu",
    "daten": {
      "spiel": "swu",
      "name": "Legacy of Skywalker",
      "code": null,
      "typ": "hauptset",
      "datum": "2027-03-12",
      "genauigkeit": "tag",
      "prerelease": null,
      "status": "angekuendigt",
      "notiz": "EU-Termin noch offen"
    },
    "quelle": "https://example.org/ankuendigung",
    "begruendung": "Neu angekündigt"
  },
  {
    "aktion": "aenderung",
    "release_id": 12,
    "daten": { "datum": "2027-02-19" },
    "quelle": "https://example.org/verschiebung",
    "begruendung": "Termin verschoben"
  }
]
```

- `genauigkeit`: `tag`, `monat` oder `quartal`
- `status`: `geruecht`, `angekuendigt`, `bestaetigt`, `verschoben`, `abgesagt`
- `typ`: `hauptset`, `spezialset`, `deck`, `sonstiges`
- Bei `aenderung` enthält `daten` nur die Felder, die sich ändern. Die `release_id` steht in der Datensicherung (System → „Alle Daten als JSON herunterladen“).

## Benachrichtigungen

Mit `DISCORD_WEBHOOK_URL` erscheint jede Änderung als Nachricht im Discord-Kanal, eingefärbt in der Farbe des Spiels. Mit `WEBHOOK_URL` wird bei jeder Änderung ein JSON-Objekt per POST geschickt:

```json
{
  "ereignis": "verschoben",
  "titel": "Termin geändert: Delta Reign",
  "text": "Datum: 06.11.2026 → 13.11.2026",
  "link": "https://kalender.example.org/?r=2",
  "aenderung": { "...": "Eintrag aus dem Änderungsprotokoll" },
  "termin": { "...": "aktueller Stand des Termins" }
}
```

Mögliche Ereignisse: `neu`, `verschoben`, `geaendert`, `geloescht`.

## Schnittstellen

Alle öffentlichen Endpunkte liefern JSON bzw. Kalender- oder Feed-Dateien und brauchen keine Anmeldung.

| Pfad | Inhalt |
|---|---|
| `GET /api/meta` | Spiele mit Farben, Status- und Typbezeichnungen |
| `GET /api/releases` | Termine; Parameter `spiele`, `status`, `typ`, `rueckblick` (Tage) |
| `GET /api/archiv` | vergangene Releases, neueste zuerst; Parameter `spiele`, `typ` |
| `GET /api/releases/{id}` | ein Termin (mit `karten`, wenn eine Kartenliste freigeschaltet ist) |
| `GET /api/karten/{id}` | Kartenliste eines Termins (nur für freigeschaltete Spiele) |
| `GET /karten/{id}` | Kartenseite eines Sets |
| `GET /karten`, `GET /api/kartenlisten` | Übersicht aller Sets mit Kartenliste |
| `GET /api/aenderungen` | Änderungsprotokoll; Parameter `spiele`, `limit` |
| `GET /kalender.ics` | Kalender-Abo (Parameter siehe oben) |
| `GET /release/{id}.ics` | ein einzelner Termin als Kalenderdatei |
| `GET /feed.xml` | Änderungen als Atom-Feed; Parameter `spiele` |
| `GET /logos/{datei}` | hochgeladene Logos (Adresse steht in `/api/meta`) |
| `GET /favicon` | aktuelles Favicon |
| `GET /manifest.webmanifest` | Web-App-Manifest für den Home-Bildschirm |
| `GET /impressum`, `GET /datenschutz` | Rechtstexte aus der Verwaltung |
| `GET /healthz` | Zustandsprüfung |

Verwaltungs-Endpunkte unter `/api/admin/` erwarten eine Sitzung (`POST /api/login`) oder Benutzer und Passwort per Basic Auth; schreibende Anfragen zusätzlich den Header `X-Admin-Anfrage: 1` (Schutz gegen Anfragen fremder Webseiten).

## Datensicherung

Es reicht, den Ordner `data` zu sichern (Datenbank, Logos, Kartenbilder unter `data/karten` und Set-Symbole unter `data/setbilder`; die Bilder lassen sich notfalls auch neu abrufen). Alternativ unter System → „Alle Daten als JSON herunterladen“.

## Entwicklung und Betrieb ohne Docker

Voraussetzung: Python 3.12 oder neuer.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
DB_PFAD=./data/kalender.db ADMIN_PASSWORT=geheim uvicorn app.main:app --reload --port 8085
python -m pytest -q
```

Aufbau:

| Datei | Aufgabe |
|---|---|
| `app/main.py` | Webserver und Endpunkte (FastAPI) |
| `app/db.py` | Datenhaltung (SQLite), Status-Logik, Änderungsprotokoll |
| `app/ics.py` | Kalenderdateien nach RFC 5545 |
| `app/atom.py` | Atom-Feed |
| `app/notify.py` | Discord- und JSON-Webhooks |
| `app/logos.py` | Hochgeladene Logos prüfen und speichern |
| `app/setbilder.py` | Set-Symbole und -Logos: Abruf und Speicherung |
| `app/karten.py` | Kartenlisten und Kartenbilder: Abruf, Speicherung, Aktualisierung |
| `app/quellen.py` | Abgleich und Historien-Import mit Scryfall, YGOPRODeck, SWU-DB, The FaB Cube, TCGdex und TCGCSV |
| `app/einstellungen.py` | In der Verwaltung änderbare Einstellungen |
| `app/rechtliches.py` | Vorlagen und Formatierung für Impressum und Datenschutz |
| `app/static/hinweise.js` | Speicher-Hinweis und Home-Bildschirm-Hinweis |
| `app/checker.py` | Automatische Recherche mit Claude |
| `app/seed.json` | Startdaten für eine leere Datenbank |
| `app/static/` | Oberfläche (HTML, CSS, JavaScript ohne Build-Schritt) |

Die Seite lädt keine externen Schriften, Skripte oder Tracker.
