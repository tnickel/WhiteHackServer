# WhiteHack Server - Chatbot-Wissensbasis

Dieses Dokument dient als Datenquelle fuer den KI-Chatbot auf ki-software-schmiede.de.
Es enthaelt alle relevanten Informationen ueber das WhiteHack Server Projekt.

---

## Projektuebersicht

**WhiteHack Server** ist eine professionelle **Penetration Testing Orchestration Platform** (PTaaS), entwickelt von Thomas Nickel / KI-Software-Schmiede. Das System buendelt fuehrende Open-Source-Security-Tools unter einer einzigen, modernen grafischen Benutzeroberflaeche und ermoeglicht es IT-Sicherheitsexperten, automatisierte Sicherheitstests gegen Zielsysteme durchzufuehren.

Das Projekt demonstriert fortgeschrittene Full-Stack-Architektur-Faehigkeiten: Ein Python/FastAPI-Backend orchestriert Security-Tools ueber WebSocket-Echtzeit-Kommunikation und stellt die Ergebnisse in einem React-Frontend mit Premium Dark-Theme dar.

---

## Kernfunktionen

### 1. Port & Service Scanning (Nmap)
- Automatische Erkennung offener Ports und laufender Dienste auf einem Zielsystem
- Unterstuetzte Profile: Stealth (unauffaellig), Normal, Aggressive (schnell)
- Erkennung von Betriebssystem, Service-Version und Netzwerktopologie

### 2. Schwachstellen-Scanning (Nuclei)
- Automatisierte Pruefung gegen tausende bekannte Schwachstellen (CVEs)
- YAML-basierte Templates fuer schnelle Erweiterbarkeit
- Severity-Klassifizierung: Critical, High, Medium, Low, Info

### 3. Web Application Scanning (OWASP ZAP)
- Automatische Pruefung von Webanwendungen auf:
  - SQL Injection
  - Cross-Site Scripting (XSS)
  - Cross-Site Request Forgery (CSRF)
  - Directory Traversal
  - und viele weitere OWASP Top 10 Schwachstellen
- Spider/Crawler fuer automatische URL-Entdeckung

### 4. Exploitation Framework (Metasploit)
- Integration des Metasploit Frameworks fuer gezielte Exploit-Tests
- Automatische Zuordnung von Exploits zu gefundenen Schwachstellen
- Unterstuetzung von Auxiliary Scannern (z.B. EternalBlue MS17-010)

### 5. Brute-Force Angriffe (Hydra)
- Login-Credential-Tests gegen verschiedene Dienste:
  - SSH, FTP, HTTP, MySQL, PostgreSQL, RDP, SMB
- Konfigurierbare Wortlisten und Benutzernamen
- Echtzeit-Anzeige gefundener Credentials

### 6. Full Scan (Auto-Pwn)
- Kombination aller Tools in einem automatisierten Durchlauf
- Sequenzielle Ausfuehrung: Nmap -> Nuclei -> ZAP -> Metasploit
- Konsolidierte Ergebnis-Darstellung

---

## Technologie-Stack

### Backend
- **Sprache:** Python 3.11+
- **Framework:** FastAPI (MIT-Lizenz)
- **Echtzeit:** WebSockets fuer Live-Updates
- **Architektur:** Modulare Tool-Runner mit abstrakter Basisklasse
- **API:** RESTful mit automatischer OpenAPI/Swagger-Dokumentation

### Frontend
- **Framework:** React 19 mit Vite
- **Design:** Premium Dark-Theme mit Glassmorphism-Effekten
- **Typografie:** Inter (UI) + JetBrains Mono (Terminal)
- **Features:** Echtzeit-Terminal, Vulnerability Matrix, Dashboard mit Statistiken

### Integrierte Security-Tools
| Tool | Zweck | Lizenz |
|------|-------|--------|
| Nmap | Port & Service Scanning | GPLv2 (externer Aufruf) |
| Nuclei | Schwachstellen-Scanning | MIT |
| OWASP ZAP | Web Application Scanning | Apache 2.0 |
| Metasploit Framework | Exploitation | BSD-3-Clause |
| Hydra | Brute-Force | AGPLv3 (externer Aufruf) |

---

## UI-Bereiche

### Dashboard
- Hero-Banner mit animierter Scan-Line
- Statistik-Karten: Scans gesamt, offene Ports, Schwachstellen, laufende Scans, gefundene Credentials
- Scan-Verlauf mit Fortschrittsbalken und Status-Pills

### Neuer Scan
- Ziel-Eingabe (IP-Adresse, Domain oder CIDR-Block)
- 5 Scan-Typen als anklickbare Kacheln: Port Scan, Vulnerability Scan, Web App Scan, Exploit Scan, Full Scan
- 3 Scan-Profile: Stealth, Normal, Aggressive

### Terminal
- Live-Ausgabe aller laufenden Tools in Echtzeit
- Farbcodierte Log-Zeilen (Info, Success, Warning, Error)
- Mac-OS-Terminal-Aesthetik mit blinkender Cursor-Animation

### Schwachstellen-Matrix
- Sortierbare Tabelle aller gefundenen Schwachstellen
- Severity-Badges (Critical rot, High orange, Medium gelb, Low cyan)
- Direkte CVE-Links zu NVD-Datenbank
- Exploit-Buttons fuer ausnutzbare Schwachstellen

### Brute Force
- Dedizierte Eingabemaske fuer Brute-Force-Angriffe
- Service-Auswahl (SSH, FTP, HTTP, MySQL, PostgreSQL, RDP, SMB)
- Credentials-Liste mit farblich hervorgehobenen Ergebnissen

---

## Architektur

```
Browser (React)  <-- WebSocket -->  FastAPI Server  <-- subprocess -->  Security-Tools
     |                                    |                                    |
  Dashboard                          Job Manager                          Nmap, Nuclei,
  Terminal                           WebSocket Hub                        ZAP, MSF, Hydra
  Vuln Matrix                        REST API
  Brute Force
```

### Kommunikationsfluss
1. Benutzer startet Scan ueber die UI
2. Frontend sendet POST-Request an `/api/scan`
3. Backend erstellt einen Scan-Job und startet den entsprechenden Tool-Runner
4. Tool-Runner fuehrt das Tool als externen Prozess aus
5. Ergebnisse werden ueber WebSocket in Echtzeit an alle verbundenen Clients gestreamt
6. Frontend aktualisiert Dashboard, Terminal und Vulnerability Matrix live

---

## Lizenzmodell fuer Vermarktung

Das Projekt ist so konzipiert, dass es kommerziell als **PTaaS (Penetration Testing as a Service)** vermarktet werden kann:

- Alle Security-Tools werden nur als **externe Prozesse** aufgerufen (kein Copyleft-Risiko)
- Frontend und Backend stehen unter **MIT-freundlichen Lizenzen**
- Tools wie Nmap und Hydra werden als **Voraussetzungen** dokumentiert (der Kunde installiert sie selbst)
- Detaillierte Lizenzdokumentation in `doc/Lizenzuebersicht.md`

---

## Deployment & Konfiguration

Das System nutzt eine zentrale Konfigurationsdatei im Root-Verzeichnis (`.env`), ueber die gesteuert wird, ob das System im Demo-Modus oder im Echt-Betrieb laeuft. 

### Architektur-Sicherheit (Demo vs. Real)
- **Demo-Modus (Homepage):** `WHS_USE_MOCK=true`. Die Plattform simuliert Scans und Ladezeiten, fuehrt aber **keine** echten Angriffe oder Scans aus. Dies schuetzt den Server vor Missbrauch und Ueberlastung, waehrend Website-Besucher die UI testen koennen.
- **Realer Modus (Lokal/Intern):** `WHS_USE_MOCK=false`. Die Plattform fuehrt echte Subprocess-Aufrufe der installierten Security-Tools durch (Nmap, Nuclei, ZAP, MSF). Dieser Modus sollte nur in geschuetzten internen Netzen betrieben werden.
- In der `.env`-Datei koennen dynamisch die Linux/Windows-Pfade zu den Security-Tools (`WHS_NMAP_PATH`, etc.) hinterlegt werden, sodass das System plattformunabhaengig auf Servern installiert werden kann.

---

## Relevante Dateien

| Datei | Beschreibung |
|-------|-------------|
| `doc/Lizenzuebersicht.md` | Rechtliche Grundlage fuer kommerzielle Nutzung |
| `doc/Tool-Installation.md` | Download-Links, Versionen, Installationsanleitung |
| `doc/Tool-Integration.md` | Schritt-fuer-Schritt Anleitung Mock zu Echt |
| `backend/main.py` | FastAPI Server mit WebSockets |
| `backend/config.py` | Tool-Pfade und Konfiguration |
| `backend/tools/*.py` | Tool-Runner (Nmap, Nuclei, ZAP, MSF, Hydra) |
| `frontend/src/App.jsx` | React Haupt-App |
| `frontend/src/components/` | UI-Komponenten (Dashboard, Terminal, etc.) |
| `start.bat` | Ein-Klick-Startskript fuer Windows |

---

## Zielgruppe und Einsatzgebiete

- **IT-Sicherheitsberater:** Automatisierte Penetration Tests fuer Kunden
- **Unternehmen:** Interne Sicherheitsaudits der eigenen Infrastruktur
- **Managed Security Service Provider (MSSP):** PTaaS-Angebot fuer KMU
- **Bug-Bounty-Jaeger:** Schnelle Erstanalyse von Zielsystemen
- **Schulungen:** Demo-Umgebung fuer Cybersecurity-Ausbildungen

---

## Kontakt und Entwickler

- **Entwickler:** Thomas Nickel / KI-Software-Schmiede
- **Website:** https://ki-software-schmiede.de
- **Technologische Expertise:** 25+ Jahre IT-Erfahrung, Senior IT-Architekt, Full-Stack-Entwickler
- **Besonderheit:** KI-gestuetzte Entwicklung – das gesamte Projekt wurde mit AI-Pair-Programming realisiert
