# Tool-Installation – White Hack Server

Diese Anleitung beschreibt, welche Security-Tools du installieren musst,
wo du sie herunterladen kannst und in welches Verzeichnis sie gehören,
damit das Backend sie automatisch findet.

---

## Übersicht

| Tool | Version | Zielverzeichnis | Prüf-Befehl |
|------|---------|-----------------|-------------|
| Python | 3.11+ | System-PATH | `python --version` |
| Nmap | 7.94+ | `C:\Program Files (x86)\Nmap\` | `nmap --version` |
| Nuclei | 3.x (latest) | `C:\Tools\nuclei\` | `nuclei --version` |
| OWASP ZAP | 2.15+ | `C:\Program Files\ZAP\` | ZAP GUI starten oder `zap.bat -cmd -version` |
| Metasploit Framework | 6.x (latest) | `C:\metasploit-framework\` | `msfconsole --version` |
| Hydra | 9.x (latest) | `C:\Tools\hydra\` | `hydra -h` |

---

## 1. Python (Backend-Laufzeit)

- **Download:** https://www.python.org/downloads/
- **Version:** 3.11 oder neuer
- **Installation:**
  - Installer ausführen
  - ✅ "Add Python to PATH" aktivieren!
- **Prüfen:** `python --version` → sollte `Python 3.11.x` oder höher zeigen

---

## 2. Nmap (Port & Service Scanner)

- **Download:** https://nmap.org/download.html
  - Wähle: **"Latest stable release self-installer: nmap-7.94-setup.exe"**
  - (oder neuere Version wenn verfügbar)
- **Version:** 7.94 oder neuer
- **Zielverzeichnis:** Standard belassen: `C:\Program Files (x86)\Nmap\`
- **Installation:**
  - Installer ausführen, Standard-Optionen akzeptieren
  - Npcap wird mitinstalliert (für Paket-Sniffing benötigt)
- **Prüfen:** Neue Kommandozeile öffnen → `nmap --version`
- **Falls nmap nicht gefunden wird:**
  - `C:\Program Files (x86)\Nmap\` manuell zur System-PATH-Variable hinzufügen

---

## 3. Nuclei (Schwachstellen-Scanner)

- **Download:** https://github.com/projectdiscovery/nuclei/releases
  - Wähle: **`nuclei_x.x.x_windows_amd64.zip`**
- **Version:** Immer die neueste 3.x Version
- **Zielverzeichnis:** `C:\Tools\nuclei\`
- **Installation:**
  1. ZIP-Datei herunterladen
  2. Ordner `C:\Tools\nuclei\` erstellen
  3. `nuclei.exe` aus dem ZIP dorthin entpacken
  4. `C:\Tools\nuclei\` zur System-PATH-Variable hinzufügen:
     - Windows-Suche → "Umgebungsvariablen" → Path → Bearbeiten → Neu → `C:\Tools\nuclei\`
  5. Beim ersten Start: `nuclei -update-templates` ausführen (lädt Schwachstellen-Templates)
- **Prüfen:** Neue Kommandozeile öffnen → `nuclei --version`

---

## 4. OWASP ZAP (Web Application Scanner)

- **Download:** https://www.zaproxy.org/download/
  - Wähle: **"Windows (64) Installer"**
- **Version:** 2.15 oder neuer
- **Zielverzeichnis:** Standard: `C:\Program Files\ZAP\Zed Attack Proxy\`
- **Installation:**
  - Installer ausführen, Standard-Optionen
- **API-Modus aktivieren (wichtig!):**
  - ZAP starten → Menü: Tools → Options → API
  - API Key notieren oder eigenen setzen
  - Alternativ beim Start: `zap.bat -daemon -port 8090 -config api.key=DEIN_API_KEY`
- **Prüfen:** Im Browser öffnen: `http://localhost:8090/JSON/core/view/version/`
- **Hinweis:** ZAP muss als separater Prozess im Hintergrund laufen, bevor
  der White Hack Server Web-Scans starten kann.

---

## 5. Metasploit Framework (Exploitation)

- **Download:** https://www.metasploit.com/download
  - Wähle: **"Metasploit Framework Open Source"** (NICHT Metasploit Pro!)
  - Alternativ direkt: https://windows.metasploit.com/metasploitframework-latest.msi
- **Version:** 6.x (latest)
- **Zielverzeichnis:** Standard: `C:\metasploit-framework\`
- **Installation:**
  1. MSI-Installer ausführen
  2. Windows Defender / Antivirus wird anschlagen – das ist normal!
     Metasploit enthält bekannte Exploit-Signaturen. Du musst den
     Installationsordner als Ausnahme hinzufügen:
     - Windows Security → Viren- & Bedrohungsschutz → Einstellungen →
       Ausschlüsse → `C:\metasploit-framework\` hinzufügen
  3. Nach Installation: `msfdb init` ausführen (initialisiert die Datenbank)
- **Prüfen:** `msfconsole --version` oder `msfconsole` starten
- **RPC-API aktivieren (für die Fernsteuerung):**
  ```
  msfrpcd -P dein_passwort -S -a 127.0.0.1 -p 55553
  ```
  Dies startet den Metasploit RPC-Daemon auf Port 55553.

---

## 6. Hydra (Brute-Force / Login-Cracker)

- **Download:** Hydra hat keinen offiziellen Windows-Installer.
  - Option A: Vorkompilierte Windows-Version:
    https://github.com/maaaaz/thc-hydra-windows/releases
  - Option B (empfohlen): WSL (Windows Subsystem for Linux) installieren
    und Hydra dort nutzen: `sudo apt install hydra`
- **Version:** 9.x (latest)
- **Zielverzeichnis:** `C:\Tools\hydra\` (Option A) oder via WSL
- **Installation (Option A):**
  1. ZIP herunterladen und entpacken nach `C:\Tools\hydra\`
  2. `C:\Tools\hydra\` zur PATH-Variable hinzufügen
- **Prüfen:** `hydra -h` (sollte die Hilfe anzeigen)

---

## PATH-Variable bearbeiten (Windows)

Falls ein Tool nach der Installation nicht gefunden wird:

1. **Windows-Taste** drücken → "Umgebungsvariablen" eintippen
2. **"Umgebungsvariablen für dieses Konto bearbeiten"** klicken
3. Variable **"Path"** auswählen → **"Bearbeiten"**
4. **"Neu"** klicken → Pfad zum Tool-Ordner eintragen
5. **OK** → Alle Kommandozeilen-Fenster schließen und neu öffnen

---

## Konfigurationsdatei

Nach der Installation aller Tools, trage die Pfade in die Backend-Konfiguration ein:

**Datei:** `backend/config.py`

```python
# Pfade zu den Security-Tools
TOOL_PATHS = {
    "nmap": r"C:\Program Files (x86)\Nmap\nmap.exe",
    "nuclei": r"C:\Tools\nuclei\nuclei.exe",
    "zap_api": "http://localhost:8090",
    "zap_api_key": "DEIN_ZAP_API_KEY",
    "msfconsole": r"C:\metasploit-framework\bin\msfconsole.bat",
    "msfrpc_host": "127.0.0.1",
    "msfrpc_port": 55553,
    "msfrpc_password": "dein_passwort",
    "hydra": r"C:\Tools\hydra\hydra.exe",
}
```
