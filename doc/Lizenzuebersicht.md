# Lizenzübersicht – White Hack Server

Dieses Dokument dient als rechtliche Referenz für die Integration externer
Security-Tools in den White Hack Server. Es beschreibt, welche Lizenzen gelten
und wie die Tools eingebunden werden müssen, um eine spätere kommerzielle
Vermarktung (z. B. als PTaaS / SaaS) zu ermöglichen.

---

## Grundprinzip: Externe Prozessaufrufe

Alle Tools werden **ausschließlich als externe Prozesse** (via `subprocess`) aufgerufen.
Es wird kein Tool-Quellcode in den White Hack Server eingebettet oder modifiziert.
Dies ist entscheidend, um die Copyleft-Bestimmungen (GPL/AGPL) nicht auf unsere
eigene Software zu übertragen.

---

## Tool-Lizenz-Matrix

| Tool | Lizenz | Kommerziell nutzbar? | Einbindungsart | Besonderheiten |
|------|--------|---------------------|----------------|----------------|
| **Nmap** | GPLv2 (modifiziert, Nmap Public Source License) | ✅ Ja, als externer Prozess | `subprocess.run(["nmap", ...])` | Darf NICHT als Library eingebunden werden. Nur CLI-Aufruf. OEM-Lizenz nötig wenn Nmap gebündelt ausgeliefert wird. |
| **Nuclei** | MIT | ✅ Ja, uneingeschränkt | `subprocess.run(["nuclei", ...])` | Sehr freizügige Lizenz. Kann auch als Go-Library eingebunden werden. |
| **OWASP ZAP** | Apache 2.0 | ✅ Ja, uneingeschränkt | REST-API (`http://localhost:8080/JSON/...`) | Läuft als eigener Daemon. Steuerung über die eingebaute REST-API. |
| **Metasploit Framework** | BSD-3-Clause | ✅ Ja, als externer Prozess | MsfRPC API oder `subprocess.run(["msfconsole", ...])` | Nur das Framework (Open Source). Metasploit Pro ist kostenpflichtig und darf NICHT verwendet werden. |
| **Hydra** | AGPLv3 | ⚠️ Eingeschränkt | `subprocess.run(["hydra", ...])` | AGPL erfordert bei SaaS-Nutzung die Offenlegung des Quellcodes. Nur als externer Prozess aufrufen. Alternativen prüfen (z. B. eigene Implementierung). |
| **FastAPI** | MIT | ✅ Ja, uneingeschränkt | Python-Import | Eigener Code. Keine Einschränkungen. |
| **React / Vite** | MIT | ✅ Ja, uneingeschränkt | npm | Eigener Code. Keine Einschränkungen. |

---

## Detaillierte Lizenzhinweise

### Nmap (Nmap Public Source License / GPLv2)
- **Erlaubt:** Aufruf als externer Prozess, Parsen der XML/JSON-Ausgabe.
- **NICHT erlaubt:** Einbindung der Nmap-Bibliotheken (libnmap) in den eigenen Code,
  da dies die GPL-Copyleft-Klausel auslösen würde.
- **Bei Auslieferung (Bundling):** Wenn Nmap zusammen mit dem White Hack Server
  als Paket ausgeliefert wird, ist eine OEM-Lizenz von Nmap erforderlich.
  Alternativ: Nmap als separate Voraussetzung dokumentieren (der Kunde installiert es selbst).
- **Referenz:** https://nmap.org/book/man-legal.html

### Nuclei (MIT License)
- **Erlaubt:** Alles. Modifikation, Einbindung, kommerzielle Nutzung.
- **Einzige Pflicht:** Copyright-Hinweis und MIT-Lizenztext in der Dokumentation beibehalten.
- **Referenz:** https://github.com/projectdiscovery/nuclei/blob/main/LICENSE.md

### OWASP ZAP (Apache License 2.0)
- **Erlaubt:** Kommerzielle Nutzung, Modifikation, Verteilung.
- **Pflicht:** Lizenzhinweis beibehalten, Änderungen kennzeichnen.
- **Einbindung:** ZAP läuft als eigenständiger Daemon-Prozess. Die Steuerung
  erfolgt über die eingebaute REST-API. Kein Code von ZAP fließt in unseren Code.
- **Referenz:** https://www.zaproxy.org/docs/

### Metasploit Framework (BSD-3-Clause)
- **Erlaubt:** Kommerzielle Nutzung, Modifikation, Verteilung.
- **Pflicht:** Copyright-Hinweis beibehalten. Der Name "Rapid7" darf nicht für
  Werbezwecke des eigenen Produkts verwendet werden.
- **Einbindung:** Über die MsfRPC-API oder als externer Prozess.
- **Referenz:** https://github.com/rapid7/metasploit-framework/blob/master/LICENSE

### Hydra (AGPLv3)
- **ACHTUNG:** Die AGPL ist die restriktivste Lizenz in unserem Stack.
- **SaaS-Klausel:** Wenn Hydra über ein Netzwerk als Dienst angeboten wird
  (was bei einem PTaaS-Produkt der Fall wäre), muss der gesamte Quellcode
  des Dienstes offengelegt werden.
- **Empfehlung:** Hydra nur als externen Prozess aufrufen UND den eigenen
  Wrapper-Code als Open Source veröffentlichen, ODER eine Alternative ohne
  AGPL-Lizenz verwenden (z. B. Ncrack unter GPLv2 oder eine Eigenentwicklung).
- **Referenz:** https://github.com/vanhauser-thc/thc-hydra/blob/master/LICENSE

---

## Empfehlung für die Vermarktung

1. **Nmap, Nuclei, ZAP, Metasploit** als **Voraussetzungen** (Prerequisites)
   dokumentieren. Der Kunde installiert diese selbst.
2. Den White Hack Server als **eigenständige, proprietäre Software** vertreiben,
   die diese Tools orchestriert.
3. **Hydra** entweder durch eine Eigenentwicklung ersetzen oder den Hydra-Wrapper
   als separates Open-Source-Modul veröffentlichen.
4. Alle Lizenzhinweise in einer `THIRD_PARTY_LICENSES.txt` zusammenfassen.
