"""Optional: Kartenbilder aus dem Container cardscan-stammdaten (STAMMDATEN_URL, leer = aus).

Hat der Container ein Bild, wird es hier nicht noch einmal gespeichert, sondern bei Bedarf von dort
durchgereicht (400 px). Fehlt es dort, lädt der Kalender es wie bisher selbst. Bereits lokal
gespeicherte Bilder bleiben und werden weiter lokal ausgeliefert.
Besucher sprechen nur mit dem Kalender, der Stammdaten-Container muss nicht öffentlich sein.
"""
import hashlib
import logging
import os
import re
import urllib.error
import urllib.request

from . import db

log = logging.getLogger("tcg-kalender.stammdaten")
URL = (os.environ.get("STAMMDATEN_URL") or "").strip().rstrip("/")
MAX_BYTES = 5 * 1024 * 1024
_NAME = re.compile(r"^[0-9a-f]{24}\.webp$")


def aktiv() -> bool:
    return bool(URL)


def name_fuer(url: str) -> str:
    """Dateiname im Stammdaten-Container: Hash der Quelladresse in voller Größe."""
    if "cards.scryfall.io/normal/" in url:
        url = url.replace("/normal/", "/large/")
    url = url.replace("_400w.", "_in_1000x1000.") if "tcgplayer-cdn.tcgplayer.com" in url else url
    return hashlib.sha1(url.encode()).hexdigest()[:24] + ".webp"


def _abrufen(name: str) -> bytes | None:
    if not aktiv() or not _NAME.match(name or ""):
        return None
    try:
        with urllib.request.urlopen(f"{URL}/bild/{name}?w=400", timeout=15) as r:
            daten = r.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as e:
        if e.code != 404:
            log.warning("Stammdaten: Bild %s: %s", name, e)
        return None
    except OSError as e:
        log.warning("Stammdaten nicht erreichbar: %s", e)
        return None
    return daten if len(daten) <= MAX_BYTES and daten[:4] == b"RIFF" and daten[8:12] == b"WEBP" else None


def suchen(url: str) -> str | None:
    """Name des Bildes im Stammdaten-Container, None wenn es dort (noch) fehlt."""
    if not aktiv():
        return None
    name = name_fuer(url)
    return name if _abrufen(name) else None


def bild(spiel: str, datei: str) -> bytes | None:
    """Bild, das nur im Stammdaten-Container liegt."""
    if not aktiv():
        return None
    with db.verbindung() as con:
        r = con.execute("SELECT zentral FROM kartenbilder WHERE spiel = ? AND datei = ?", (spiel, datei)).fetchone()
    return _abrufen(r["zentral"]) if r and r["zentral"] else None


def zuruecksetzen() -> set[str]:
    """Ohne STAMMDATEN_URL: durchgereichte Bilder wieder selbst laden. Ergebnis: betroffene Spiele."""
    if aktiv():
        return set()
    with db.verbindung() as con:
        spiele = {r[0] for r in con.execute("SELECT DISTINCT spiel FROM kartenbilder WHERE zentral IS NOT NULL")}
        con.execute("UPDATE kartenbilder SET datei = NULL, bytes = NULL, fehler = 0, zentral = NULL WHERE zentral IS NOT NULL")
    return spiele
