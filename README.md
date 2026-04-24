# WhiteHack Server – Command Center für Security Professionals

**WhiteHack Server** ist eine hochmoderne, asynchrone Plattform (PTaaS - Penetration Testing as a Service) zur Orchestrierung der weltweit führenden Open-Source-Sicherheitstools. Entwickelt für Cybersecurity-Experten, vereint das System mächtige Kommandozeilen-Tools unter einer zentralen, flüssigen "Dark Cyber" Benutzeroberfläche.

Dieses Projekt wurde **in nur 3-4 Stunden** iterativ mithilfe fortschrittlicher KI-Technologien (*ClaudeOpus4.6* und *Antigravity*) von der Konzeption bis zur fertigen Architektur entwickelt.

> ⚠️ **Hinweis zur aktuellen Version (Mock-System):**  
> Die aktuell auf dem Server laufende Instanz ist im **Mock-Modus** vorkonfiguriert. Sie demonstriert die Echtzeit-Fähigkeiten der WebSockets und das UI-Verhalten, ohne schädliche Payload-Scans im Netzwerk auszuführen.  
> **Einsatzbereitschaft:** Um das System scharfzuschalten, müssen lediglich 3 Basis-Tools (z.B. Nmap, Nuclei) lokal installiert und der `Mock-Modus` in der `.env`-Datei deaktiviert werden. Die Architektur ist bereits für den Produktionseinsatz vorbereitet!

---

## 🌟 Highlights der Architektur

- **Zentrale Orchestrierung:** Startet parallel Scans mit Nmap, Nuclei, ZAP und mehr mit nur einem Klick.
- **Echtzeit-Streaming (WebSockets):** Alle Terminal-Ausgaben, Log-Dateien und Metriken der Scans werden asynchron und flackerfrei (React 19 Virtual DOM) in das Dashboard gestreamt. Keine Wartezeiten mehr für fertige PDFs.
- **PTaaS Ready:** Das asynchrone Python/FastAPI Backend ist skalierbar und mandantenfähig (Job-basiertes Design) konzipiert.
- **Premium "Dark Cyber" UI:** Gebürsteter Stahl, Neon-Akzente, Glassmorphism und intelligente Risiko-Score Berechnungen bieten das bestmögliche Nutzererlebnis im Security-Sektor.
- **Technologie-Stack:**
  - **Backend:** Python, FastAPI, Subprocess-Orchestrierung.
  - **Frontend:** React 19, Vite, TailwindCSS (Dark Mode), Custom WebSocket Hooks.

---

## 🚀 Installation & Betrieb

### 1. Repository klonen
```bash
git clone https://github.com/tnickel/WhiteHackServer.git
cd WhiteHackServer
```

### 2. Backend starten (Python / FastAPI)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # (Windows: venv\Scripts\activate)
pip install -r requirements.txt

# Startet den Uvicorn Server auf Port 8000
python main.py
```

### 3. Frontend starten (React / Vite)
```bash
cd frontend
npm install
npm run dev
```

### 4. Konfiguration (.env)
Wechseln Sie in der Hauptdatei (bzw. `.env`) den `MOCK_MODE=False`, sobald Sie die zugrunde liegenden Tools auf Ihrem System in `/usr/bin/` (Linux) oder per PATH installiert haben.

---

## 🛠 Integrierte Tools (für den Real-Mode)

Das System orchestriert u.a.:
1. **Nmap:** Network Discovery & Port Scanning.
2. **ProjectDiscovery Nuclei:** Extrem schneller CVE & Vulnerability Scanner.
3. **OWASP ZAP:** Web-Applikations Analyse (XSS, SQLi).
4. **THC Hydra:** Parallel-Login Brute-Forcer.
5. **Metasploit Framework:** Exploit & Payload Delivery.

## 🤖 KI-Gestützte Entwicklung

Dieses Projekt ist ein Showcase für die extreme Beschleunigung von Software-Architektur und Entwicklung durch Künstliche Intelligenz. Durch den Einsatz von AI Software Architecture (*ClaudeOpus4.6* + *Antigravity*) konnte dieses komplexe System inklusive Echtzeit-Kommunikation in einem Bruchteil der normalerweise benötigten Zeit erstellt werden.

---

**Autor:** Thomas Nickel – AI Software Architect  
**Portfolio & Kontakt:** [tnickel-ki.de](https://tnickel-ki.de/)
