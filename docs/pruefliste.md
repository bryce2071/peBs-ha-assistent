# Prüfliste vor jeder Änderung an einer peBs-Karte oder -Integration

Regel des Nutzers vom 2.1.2027 – der **erste Schritt** jeder Änderung: alle festen Regeln mitprüfen. Sind sie in der Karte
enthalten, die gerade geändert wird, und stimmen sie? Was fehlt oder falsch ist, gleich mit ändern und ihm danach sagen, was
es war. Nicht nur die Stelle ansehen, um die es geht.

Schnellprüfung: `python werkzeuge/karten_pruefen.py <Repo-Ordner> …` (hier im Repo; zeigt nur Abweichungen). Sie findet, was sich
am Text erkennen lässt. Ob ein Hilfetext **stimmt**, sieht man nur beim Lesen.

Kommt eine Regel dazu, hier eine Zeile ergänzen (und, wenn es geht, im Werkzeug).

## 0. Drei Checklisten (Regel des Nutzers vom 2.1.2027)

Gearbeitet wird wie ein Programm mit Haken, nicht aus dem Kopf:

1. **Globale Checkliste („Claude global 1, 2, …“)** – kommt in jedem Chat wieder und ist zuerst dran: diese Prüfliste und die Punkte hier darunter.
2. **Chat-Checkliste („Claude aktuell 1, 2, …“)** – für jeden Chat neu: alles, was er in diesem Chat haben will. Ist sie abgearbeitet und das Fenster zu,
   ist sie weg.
3. **Seine To-Dos („… To-Do 1, 2, …“, mit seinem Kurznamen davor)** – alles, was er selbst prüfen, tun oder beantworten soll, über alle Chats hinweg. Sie liegt im
   Gedächtnis (`offene-punkte`), nicht hier im öffentlichen Repo.

- [ ] Die ersten beiden Listen zu Beginn sichtbar als Aufgabenliste anlegen, in der Reihenfolge, in der sie dran sind.
- [ ] Jeden Punkt mit ausgeschriebenem Namen und Nummer nennen, damit er mit der Nummer antworten kann. Eine Nummer bleibt fest und
      wird nach dem Erledigen nicht neu vergeben.
- [ ] Neue Aufträge und neue Dinge zum Prüfen sofort als neuen Punkt anhängen.
- [ ] Haken erst, wenn der Punkt wirklich erledigt ist; nach einem Umweg zurück zum offenen Punkt.
- [ ] In den anderen Chats nachsehen, ob etwas davon wichtig ist (Neustart-Zentrale, `aktion: stand`), und es ihm sagen.
- [ ] Bevor ein offener Punkt von Claude angefangen wird: nachsehen, ob ihn schon ein anderer Chat macht oder erledigt hat (Repo,
      Neustart-Zentrale), und ihn im Gedächtnis mit Uhrzeit und Chat als „in Arbeit“ kennzeichnen. Anlass: Am 2.1.2027 haben zwei
      Chats gleichzeitig denselben Punkt bearbeitet.
- [ ] Repo, CLAUDE.md und Hilfetexte nachziehen und auf GitHub hochladen.
- [ ] Jede Anweisung und jede Frage an ihn in die dritte Liste eintragen, Erledigtes dort löschen. Fragt er „Was ist offen?“, kurz
      antworten: bei dir das, bei mir das.
- [ ] Die globale Checkliste am Ende **jeder** Antwort mit Arbeit noch einmal ganz durchgehen, nicht nur einmal je Chat: Redet er weiter,
      kommt Neues dazu, das sonst nirgends eingetragen wird. Wann er das Fenster schließt, weiß man vorher nicht.
- [ ] Am Schluss nur eine Frage: Fehlt noch ein Haken? Erst wenn keiner fehlt, „fertig“ sagen, sonst das Offene nennen.

## 1. Erklärungen und Neuigkeiten

- [ ] Die Hilfetexte hinter dem Fragezeichen **ganz lesen**, nicht nur einen Punkt ergänzen: Widerspricht ein alter Punkt dem neuen
      (etwa „öffnet in einem neuen Tab“, obwohl es jetzt gleich hier aufgeht)? Alte Punkte berichtigen.
- [ ] Neues steht als eigener Punkt mit „(neu in x.y)“ da – auf **jeder** beteiligten Karte, auch im Assistenten.
- [ ] Standardpunkte vorhanden: Fragezeichen und Zahnrad, Auf- und Zuklappen, Markieren und kopieren, ✕ zum Leeren, Ansicht
      bleibt stehen, Volle Breite, Auswahllisten von A bis Z, Zuletzt aktualisiert – jeweils, wo es das in der Karte gibt.
- [ ] Erklärungen nur hinter dem Fragezeichen (grün), Einstellungen nur hinter dem Zahnrad (blau), zu einem einzelnen Kasten das
      kleine Fragezeichen an dessen Überschrift.
- [ ] Kleine Kacheln und Diagramme ohne Fragezeichen (Info-Kachel, Tacho, Kreisdiagramm, Statistik-Grenzlinie, Geräteenergie) brauchen
      keine Erklärung in der Karte; im Werkzeug stehen sie unter `OHNE_ERKLAERUNG`.
- [ ] README und CLAUDE.md sagen dasselbe wie die Karte.

## 2. Bedienung

- [ ] Ganze Zeile antippbar, Doppelpfeil rechts, unten eine Zeile „Zuklappen“ (`PebsKlappen`).
- [ ] Angetipptes öffnet sich an Ort und Stelle, nichts springt nach oben (`PebsPosition`, `PebsEinblenden`, `data-pebs-weiter`).
- [ ] Auch die Reiterleiste bleibt beim Antippen, wo sie hingeschoben wurde, und der gewählte Reiter ist ganz zu sehen (`PebsReiter`).
- [ ] ✕ in jedem Feld (`PebsLeeren`), Texte und Zahlen markierbar (`PebsMarkieren`), Rückmeldung beim Speichern (`PebsSpeichern`).
- [ ] Jeder Knopf, der Daten holt, dreht sich; daneben „Zuletzt aktualisiert: TT.MM.JJJJ, HH:MM Uhr“ (`PebsAktualisieren`, `pebsStand`).
- [ ] Auswahllisten mit Namen von A bis Z (`data-pebs-az`); Listen mit eigener Reihenfolge (Zeiträume, Zustand …) nicht.
- [ ] Volle Breite: kein `max-width` in Pixeln und kein `margin: 0 auto` am äußeren Rahmen.
- [ ] Orange Zahlen führen durch: Menü → Tab → Reiter → Bereich → Eintrag, auf jeder Stufe dieselbe Summe; auch Fragen an Claude.
- [ ] Knöpfe, die etwas als bezahlt markieren, heißen „Als bezahlt markieren“.
- [ ] Alles lässt sich im gewohnten Editor von Home Assistant in Feldern ändern (`getConfigForm`), nicht nur im Code.

## 3. Dokumente, Bilder, Videos, Listen

- [ ] Jede Datei öffnet in der gemeinsamen Ansicht mit Zoom und „Drucken“ (`data-pebs-ansehen`), nie mit `window.open` – auch Treffer
      einer Suche. Ausdrückliche Knöpfe „Öffnen“ und „In Paperless“ bleiben.
- [ ] Listen druckt `window.pebsAssistent.liste`, eigene Vorschauen laden mit `PebsLaden`.
- [ ] Signierte Links gelten mindestens eine Stunde (`expires: 3600`).

## 4. Entscheiden und Automatik

- [ ] Fragen und Entscheidungen stehen im peBs Assistenten, in der Karte nur der Sprung genau zum Eintrag – und zurück: gleicher
      Reiter, gleiche Stelle, ist der Eintrag erledigt, der nächste. Das steht auch in der Hilfe der Karte („Sprung in den Berater –
      und genau dorthin zurück“).
- [ ] Jede Frage bringt alles mit, was man zum Beantworten braucht: Dokumente, Buchungen, Werte.
- [ ] Sicheres selbst erledigen und nur melden, bei Unsicherheit fragen; alles lässt sich rückgängig machen oder umhängen.
- [ ] Vor dem Anlegen auf Doppeltes prüfen; sicher Doppeltes löschen und melden, sonst fragen und beide zeigen.
- [ ] Beim Einlesen nie etwas Unlesbares still weglassen: zählen, zeigen und fragen (Grundregel, gilt für alles).
- [ ] Eine zu große Datei wird verkleinert (peBs Assistent, `zu_gross.auf_groesse`) oder trotzdem gelesen, nie abgelehnt oder still
      übergangen. Die 16 MB von Home Assistant gelten nur je Anfrage beim Hochladen, nicht beim Lesen aus Drive oder Paperless.
- [ ] Ein Scan ohne Text bekommt ihn aus Paperless (Prüfsumme: SHA-256 ab Paperless 3, MD5 davor).
- [ ] Was an einer Stelle erledigt ist, ist überall erledigt (`docs/verbund.md`).
- [ ] Bereiche mit Zahlen oder Listen sagen, woher sie kommen und was zu tun ist („Für dich: …“).
- [ ] Ein gefundener Fehler wird gleich in allen Integrationen behoben, nicht nur an der einen Stelle.
- [ ] „Überall“ heißt auch: die Karten in `www/` ohne eigenes Repo, die Textkarten und das Dashboard der Ladeautomatik.

## 5. Technik und Veröffentlichung

- [ ] Gemeinsame Bausteine unverändert und überall in derselben Fassung.
- [ ] Bei „alle Karten“ auch die Karten in `www/` mitprüfen, die in den privaten Sicherungs-Repos liegen (wasserfilter, intelligente-startseitenhinweise,
      mg-ladeautomatik, tab-logos, legionellen, zugangs-alarm, einzelteile-sicherung) – vorher mit `add_repo` freischalten. Anlass: Am 2.1.2027 hieß es „keine
      Abweichung“, sechs dieser Repos waren aber nicht dabei.
- [ ] Zeitgeber über `nach_start.py`; lange Schleifen in Stücken.
- [ ] Keine echten Namen, Adressen, Beträge oder Nummern in öffentlichen Repos; Lizenz und Haftungsausschluss vorhanden.
- [ ] In Übersetzungen und `services.yaml` keine spitzen und keine geschweiften Klammern in Texten.
- [ ] Versionsnummer an allen Stellen gleich, vor dem Hochladen neu abholen (andere Sitzungen arbeiten mit).

## 6. Vor der Antwort „fertig“

- [ ] Release und Prüfung auf GitHub grün, über den Marketplace genau diese Nummer installiert.
- [ ] Nur Notizen geändert (CLAUDE.md, README) und keine neue Nummer: `[skip ci]` in den Betreff, sonst meldet „Release“ einen Fehler.
- [ ] Neustart nur in der Neustart-Zentrale eintragen (`pebs_logs_auswertung.neustart`), nie selbst auslösen. Den Nutzer nicht zum
      Neustart auffordern und den Neustart nicht in seine To-Dos schreiben – er startet nach Gefühl neu (2.1.2027).
- [ ] Dashboard „Sonstiges“, Tab „peBs HA GitHub-Repos“: Zeile des Repos prüfen; Sicherungs-Repo nachziehen.
- [ ] Ihm sagen, was beim Mitprüfen gefehlt hat und was nicht geprüft ist.
