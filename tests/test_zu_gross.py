"""Dateien, die Paperless als Bild zu groß sind, und Office-Dateien, die es nicht umwandeln konnte (alles erfunden)."""

import hashlib
import io

from PIL import Image
from pypdf import PdfReader
import pytest

from conftest import dienst, einrichten, fertig

IMPORT = "/home/Drive/HA Dokumentenimport"
MELDUNG = ("scan.pdf: Error occurred while consuming document scan.pdf: DecompressionBombError: Image size "
           "(246608800 pixels) exceeds limit of 178956970 pixels, could be decompression bomb DOS attack.")
OFFICE = "brief.docx: Error occurred while consuming document brief.docx: Error while converting document to PDF: "


def scan(breite=3264, hoehe=2448):
    """Scan, bei dem die Seite so viele Punkt groß ist wie das Foto Pixel hat."""
    aus = io.BytesIO()
    Image.new("RGB", (breite, hoehe), (240, 240, 230)).save(aus, "PDF", resolution=72)
    return aus.getvalue()


def senden_mit(paperless, fehler, wie_oft):
    """Die ersten ``wie_oft`` Dateien lehnt Paperless mit ``fehler`` ab (Antwort wie Paperless 3)."""
    echt = paperless.senden

    async def senden(*a, **k):
        kennung = await echt(*a, **k)
        if len(paperless.gesendet) <= wie_oft:
            paperless.dokumente.clear()
            paperless.aufgaben[kennung] = [{"task_id": kennung, "status": "failure", "result_data": {
                "traceback": "File x", "error_type": "ConsumerError", "error_message": fehler}}]
        return kennung

    paperless.senden = senden


def test_meldung_und_verkleinern():
    from custom_components.pebs_assistent import zu_gross

    assert zu_gross.meldung(MELDUNG) == (246608800, 178956970) and zu_gross.meldung("Kaputte Datei") is None
    klein, was = zu_gross.verkleinern(scan(), 246608800, 178956970)
    seite = PdfReader(io.BytesIO(klein)).pages[0]
    w, h = float(seite.mediabox.width), float(seite.mediabox.height)
    assert was == "seite" and (w / 72 * 400) * (h / 72 * 400) < 178956970
    assert abs(w / h - 3264 / 2448) < 0.01 and seite.images[0].image.size == (3264, 2448)  # volle Schärfe

    aus = io.BytesIO()
    Image.new("L", (15000, 14000), 200).save(aus, "PNG")
    klein, was = zu_gross.verkleinern(aus.getvalue())
    with Image.open(io.BytesIO(klein)) as bild:
        assert was == "bild" and bild.width * bild.height < 178956970 and abs(bild.width / bild.height - 15 / 14) < 0.01
    with pytest.raises(zu_gross.ZuGrossFehler):
        zu_gross.verkleinern(b"%PDF-1.4 kaputt", 246608800, 178956970)


@pytest.mark.asyncio
async def test_zu_gross_verkleinern_senden_ersetzen(hass, paperless, webdav):
    senden_mit(paperless, MELDUNG, 1)
    kern = await einrichten(hass, paperless, webdav)
    gross = scan()
    erg = await kern.async_hochladen(gross, "Scan.pdf", von="Pia")
    await fertig(kern)
    d = kern.daten["dokumente"][erg["id"]]
    assert d["status"] == "wartet" and d["paperless_id"] and not d["fehler"] and len(paperless.gesendet) == 2
    klein = paperless.gesendet[1]["daten"]
    assert klein != gross and webdav.dateien[f"{IMPORT}/Scan.pdf"] == klein  # die große ist ersetzt
    v = d["verkleinert"]
    assert v["status"] == "ersetzt" and v["art"] == "seite" and v["pixel"] == 246608800
    assert v["sha256_vorher"] == hashlib.sha256(gross).hexdigest()
    await kern.post.pruefen()
    assert not kern.daten["beobachten"]["kandidaten"]  # die neue Fassung kommt nicht noch einmal


@pytest.mark.asyncio
async def test_zu_gross_gibt_auf_und_drive_bleibt(hass, paperless, webdav):
    senden_mit(paperless, MELDUNG, 99)
    kern = await einrichten(hass, paperless, webdav)
    gross = scan()
    erg = await kern.async_hochladen(gross, "Scan.pdf", von="Pia")
    await fertig(kern)
    d = kern.daten["dokumente"][erg["id"]]
    assert d["status"] == "fehler" and "247 Megapixel" in d["fehler"] and len(paperless.gesendet) == 3
    assert webdav.dateien[f"{IMPORT}/Scan.pdf"] == gross


@pytest.mark.asyncio
async def test_office_noch_einmal(hass, paperless, webdav):
    senden_mit(paperless, OFFICE, 2)
    kern = await einrichten(hass, paperless, webdav)
    erg = await kern.async_hochladen(b"PK Brief", "Brief.docx", von="Pia")
    await fertig(kern)
    d = kern.daten["dokumente"][erg["id"]]
    assert d["status"] == "wartet" and len(paperless.gesendet) == 3
    senden_mit(paperless, OFFICE, 99)
    erg = await kern.async_hochladen(b"PK Brief 2", "Brief 2.docx", von="Pia")
    await fertig(kern)
    d = kern.daten["dokumente"][erg["id"]]
    assert d["status"] == "fehler" and "LibreOffice" in d["fehler"] and len(paperless.gesendet) == 6


@pytest.mark.asyncio
async def test_zwischenkopie_fehlt_und_doch_importieren(hass, paperless, webdav):
    from custom_components.pebs_assistent import dateien

    kern = await einrichten(hass, paperless, webdav)
    webdav.ablegen(f"{IMPORT}/Alt.pdf", b"%PDF-1.4 alt", stunden_alt=48)
    await kern.post.pruefen()
    assert "Alt.pdf" in kern.daten["beobachten"]["bekannt"]
    assert [r["name"] for r in kern.ergebnis()["beobachten"]["duplikate"]["rest"]] == ["Alt.pdf"]
    antwort = await dienst(hass, "ordner_importieren", namen=["Alt.pdf", "Weg.pdf"])
    assert antwort["ok"] and antwort["namen"] == ["Alt.pdf"] and antwort["fehler"][0]["name"] == "Weg.pdf"
    assert not kern.ergebnis()["beobachten"]["duplikate"]["rest"]
    import ha_attrappe

    await kern.post.pruefen()
    ha_attrappe.UHR.vor(minutes=6)
    paperless.nicht_erreichbar = True
    await kern.post.pruefen()
    await fertig(kern)
    (d,) = kern.daten["dokumente"].values()
    assert d["status"] == "fehler" and d["drive_pfad"] == f"{IMPORT}/Alt.pdf"
    dateien.ordner_loeschen(d["lokal"].rsplit("/", 1)[0])  # Zwischenkopie fehlt
    paperless.nicht_erreichbar = False
    await dienst(hass, "wiederholen", id=d["id"])
    await fertig(kern)
    assert d["status"] == "wartet" and paperless.gesendet[-1]["daten"] == b"%PDF-1.4 alt"


# ---------------------------------------------------------------- nach der Dateigröße (ab 1.129.0)


def grosser_scan(seiten=2, breite=2400, hoehe=3200, modus="RGB"):
    """PDF mit schlecht gepackten Fotos in A4 (Rauschen lässt sich kaum packen)."""
    import os

    bilder = [Image.frombytes(modus, (breite, hoehe), os.urandom(breite * hoehe * len(modus))) for _ in range(seiten)]
    aus = io.BytesIO()
    bilder[0].save(aus, "PDF", resolution=breite / 8.27, save_all=True, append_images=bilder[1:], quality=100)
    return aus.getvalue()


def test_auf_groesse_in_stufen():
    from custom_components.pebs_assistent import zu_gross

    daten = grosser_scan()
    klein, wie = zu_gross.auf_groesse(daten, len(daten) // 2)
    assert len(klein) <= len(daten) // 2 and wie.endswith(" dpi")
    vorher, nachher = PdfReader(io.BytesIO(daten)), PdfReader(io.BytesIO(klein))
    assert len(nachher.pages) == 2 and [round(float(x)) for x in nachher.pages[0].mediabox] == [
        round(float(x)) for x in vorher.pages[0].mediabox]
    # unerreichbare Grenze: das kleinste Ergebnis (150 dpi)
    klein, wie = zu_gross.auf_groesse(daten, 10)
    assert wie == "150 dpi" and max(PdfReader(io.BytesIO(klein)).pages[0].images[0].image.size) <= 1760
    # nichts zu holen: nur Text
    from test_textebene import mit_text
    with pytest.raises(zu_gross.ZuGrossFehler):
        zu_gross.auf_groesse(mit_text(2), 10)
    with pytest.raises(zu_gross.ZuGrossFehler):
        zu_gross.auf_groesse(b"%PDF-1.4 kaputt", 10)


def test_auf_groesse_foto():
    import os

    from custom_components.pebs_assistent import zu_gross

    aus = io.BytesIO()
    Image.frombytes("RGB", (5000, 2500), os.urandom(5000 * 2500 * 3)).save(aus, "JPEG", quality=100)
    klein, wie = zu_gross.auf_groesse(aus.getvalue(), 10)
    with Image.open(io.BytesIO(klein)) as bild:
        assert bild.size == (3500, 1750) and "3500" in wie


@pytest.mark.asyncio
async def test_grosse_datei_hochladen_wird_verkleinert(hass, paperless, webdav, monkeypatch):
    from custom_components.pebs_assistent import kern as KERN

    daten = grosser_scan()
    monkeypatch.setattr(KERN, "MAX_DRIVE_BYTES", len(daten) // 2)
    kern = await einrichten(hass, paperless, webdav)
    erg = await kern.async_hochladen(daten, "Gross.pdf")
    await fertig(kern)
    dok = kern.daten["dokumente"][erg["id"]]
    v = dok["verkleinert"]
    assert v["status"] == "ersetzt" and v["art"] == "datei" and v["groesse"] < v["groesse_vorher"] == len(daten)
    assert paperless.gesendet[0]["daten"] == webdav.dateien[f"{IMPORT}/Gross.pdf"] and dok["groesse"] == v["groesse"]
    assert kern.post._schon_da(daten)  # das große Original gilt als schon importiert


@pytest.mark.asyncio
async def test_grosse_datei_ohne_bilder_kommt_trotzdem(hass, paperless, webdav, monkeypatch):
    from custom_components.pebs_assistent import kern as KERN
    from test_textebene import mit_text

    monkeypatch.setattr(KERN, "MAX_DRIVE_BYTES", 100)
    kern = await einrichten(hass, paperless, webdav)
    daten = mit_text(2)
    erg = await kern.async_hochladen(daten, "Text.pdf")
    await fertig(kern)
    dok = kern.daten["dokumente"][erg["id"]]
    assert dok["verkleinert"]["status"] == "fehler" and paperless.gesendet[0]["daten"] == daten


@pytest.mark.asyncio
async def test_import_ordner_grosse_datei_und_liegen_gebliebene(hass, paperless, webdav, monkeypatch):
    """Die Datei, die bis 1.128 „größer als 50 MB“ war, kommt von selbst dran; was liegen bleibt, steht in der Karte."""
    import ha_attrappe
    from custom_components.pebs_assistent import kern as KERN

    daten = grosser_scan()
    monkeypatch.setattr(KERN, "MAX_DRIVE_BYTES", len(daten) // 2)
    kern = await einrichten(hass, paperless, webdav)
    webdav.ordner.add(IMPORT)
    webdav.dateien[f"{IMPORT}/Alt.pdf"] = daten
    webdav.dateien[f"{IMPORT}/Notiz.xyz"] = b"abc"
    zeit = ha_attrappe.UHR.now().isoformat()
    kern.post.st.update(pfad=IMPORT, grundstand=zeit, bekannt={"Alt.pdf": zeit, "Notiz.xyz": zeit, "Weg.pdf": zeit},
                        kandidaten={}, uebersprungen=[
        {"name": "Alt.pdf", "grund": "größer als 50 MB", "zeit": zeit},
        {"name": "Weg.pdf", "grund": "größer als 50 MB", "zeit": zeit},
        {"name": "Notiz.xyz", "grund": "Dateityp „.xyz“ wird nicht unterstützt", "zeit": zeit}])
    await kern.post.pruefen()
    assert [x["name"] for x in kern.ergebnis()["beobachten"]["liegen"]] == ["Notiz.xyz"]
    ha_attrappe.UHR.vor(minutes=6)
    await kern.post.pruefen()
    await fertig(kern)
    dok = next(iter(kern.daten["dokumente"].values()))
    assert dok["name"] == "Alt.pdf" and dok["verkleinert"]["status"] == "ersetzt"
    assert webdav.dateien[dok["drive_pfad"]] == paperless.gesendet[0]["daten"] and len(paperless.gesendet[0]["daten"]) < len(daten)
    erg = kern.post.doch_importieren(["Notiz.xyz"], True)
    assert erg["ok"] and not kern.post.liegen() and f"{IMPORT}/Notiz.xyz" in webdav.dateien


@pytest.mark.asyncio
async def test_altbestand_zu_gross_kommt_noch_einmal(hass, paperless, webdav):
    kern = await einrichten(hass, paperless, webdav)
    kern.altbestand.st.update(status="fertig", liste=[], uebersprungen_anzahl=2, uebersprungen=[
        {"id": 82, "titel": "Gebäude", "grund": "Datei zu groß."}, {"id": 83, "titel": "Weg", "grund": "nicht mehr in Paperless"}])
    await kern.altbestand.async_laden()
    st = kern.altbestand.st
    assert st["status"] == "laeuft" and [x["id"] for x in st["liste"]] == [82] and st["uebersprungen_anzahl"] == 1
