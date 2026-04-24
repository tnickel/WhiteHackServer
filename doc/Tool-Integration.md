# Tool-Integration – Schritt-für-Schritt Anleitung

Diese Anleitung zeigt dir genau, welche Stellen im Code du ändern musst,
um von den simulierten Mock-Daten auf echte Tool-Aufrufe umzuschalten.

---

## Grundprinzip

1. Setze in `backend/config.py` die Variable `USE_MOCK` auf `false`:
   ```
   Entweder: Setze die Umgebungsvariable WHS_USE_MOCK=false
   Oder: Ändere den Default-Wert in config.py direkt
   ```

2. Ersetze in jedem Tool-Runner den `# >>> MOCK >>>` Block durch den
   echten subprocess-Aufruf.

---

## Abschnitt 1: Nmap (Port Scanner)

**Datei:** `backend/tools/nmap_runner.py`
**Zeile:** ca. 38-65 (der Block zwischen `# >>> MOCK >>>` und `# <<< MOCK <<<`)

**Aktuell (Mock):**
```python
# >>> MOCK >>> Simulierte Nmap-Ausgabe
yield self._emit(...)
for i, line in enumerate(MOCK_NMAP_LOG_LINES):
    ...
# <<< MOCK <<<
```

**Ersetzen durch (Echt):**
```python
import subprocess
cmd = [self.tool_path, "-sV", "-oX", "-", job.target]
if job.ports:
    cmd.insert(2, f"-p{job.ports}")
process = await asyncio.create_subprocess_exec(
    *cmd,
    stdout=asyncio.subprocess.PIPE,
    stderr=asyncio.subprocess.PIPE,
)
async for line in process.stdout:
    text = line.decode().strip()
    job.log_lines.append(text)
    yield self._emit(job.job_id, "nmap", text, "info")
await process.wait()
# Dann: XML-Output parsen mit parse_results()
```

---

## Abschnitt 2: Nuclei (Vulnerability Scanner)

**Datei:** `backend/tools/nuclei_runner.py`
**Zeile:** ca. 35-60 (der Block zwischen `# >>> MOCK >>>` und `# <<< MOCK <<<`)

**Ersetzen durch (Echt):**
```python
import subprocess
cmd = [self.tool_path, "-target", job.target, "-json"]
process = await asyncio.create_subprocess_exec(
    *cmd,
    stdout=asyncio.subprocess.PIPE,
    stderr=asyncio.subprocess.PIPE,
)
async for line in process.stdout:
    text = line.decode().strip()
    job.log_lines.append(text)
    # Nuclei gibt JSON pro Zeile aus
    try:
        import json
        finding = json.loads(text)
        vuln = VulnerabilityResult(
            id=finding.get("template-id", ""),
            name=finding.get("info", {}).get("name", "Unknown"),
            severity=finding.get("info", {}).get("severity", "info"),
            description=finding.get("info", {}).get("description", ""),
            cve=finding.get("info", {}).get("classification", {}).get("cve-id", [None])[0] if finding.get("info", {}).get("classification") else None,
            tool="nuclei",
        )
        job.vulnerabilities.append(vuln)
    except json.JSONDecodeError:
        pass
    yield self._emit(job.job_id, "nuclei", text, "info")
await process.wait()
```

---

## Abschnitt 3: OWASP ZAP (Web Scanner)

**Datei:** `backend/tools/zap_runner.py`
**Zeile:** ca. 35-58 (der Block zwischen `# >>> MOCK >>>` und `# <<< MOCK <<<`)

**Ersetzen durch (Echt):**
```python
import aiohttp
base_url = self.tool_path  # z.B. http://localhost:8090
api_key = TOOL_PATHS["zap_api_key"]
async with aiohttp.ClientSession() as session:
    # Spider starten
    yield self._emit(job.job_id, "zap", f"Starting ZAP spider on {job.target}", "info")
    resp = await session.get(f"{base_url}/JSON/spider/action/scan/",
        params={"url": f"http://{job.target}", "apikey": api_key})
    scan_id = (await resp.json())["scan"]
    # Warten bis Spider fertig
    while True:
        resp = await session.get(f"{base_url}/JSON/spider/view/status/",
            params={"scanId": scan_id, "apikey": api_key})
        status = (await resp.json())["status"]
        if int(status) >= 100:
            break
        await asyncio.sleep(2)
    # Active Scan starten
    resp = await session.get(f"{base_url}/JSON/ascan/action/scan/",
        params={"url": f"http://{job.target}", "apikey": api_key})
    # ... analog Status abfragen und Alerts abrufen
```
**Hinweis:** ZAP muss als Daemon laufen: `zap.bat -daemon -port 8090 -config api.key=DEIN_KEY`

---

## Abschnitt 4: Metasploit (Exploitation Framework)

**Datei:** `backend/tools/msf_runner.py`
**Zeile:** ca. 35-58 (der Block zwischen `# >>> MOCK >>>` und `# <<< MOCK <<<`)

**Option A – Über MsfRPC (empfohlen):**
```python
# pip install pymetasploit3
from pymetasploit3.msfrpc import MsfRpcClient
client = MsfRpcClient(
    TOOL_PATHS["msfrpc_password"],
    server=TOOL_PATHS["msfrpc_host"],
    port=TOOL_PATHS["msfrpc_port"],
    ssl=True,
)
# Exploit-Module laden und ausführen...
```

**Option B – Über subprocess:**
```python
resource_file = f"use auxiliary/scanner/smb/smb_ms17_010\nset RHOSTS {job.target}\nrun\nexit\n"
# Resource-File speichern und msfconsole damit starten
```

---

## Abschnitt 5: Hydra (Brute Force)

**Datei:** `backend/tools/hydra_runner.py`
**Zeile:** ca. 35-62 (der Block zwischen `# >>> MOCK >>>` und `# <<< MOCK <<<`)

**Ersetzen durch (Echt):**
```python
import subprocess
cmd = [
    self.tool_path,
    "-l", job.username or "admin",
    "-P", job.wordlist or "/usr/share/wordlists/rockyou.txt",
    f"{job.service}://{job.target}",
]
process = await asyncio.create_subprocess_exec(
    *cmd,
    stdout=asyncio.subprocess.PIPE,
    stderr=asyncio.subprocess.PIPE,
)
async for line in process.stdout:
    text = line.decode().strip()
    job.log_lines.append(text)
    # Hydra-Output parsen: [22][ssh] host: x.x.x.x   login: admin   password: test
    if "login:" in text and "password:" in text:
        # Credentials extrahieren...
        pass
    yield self._emit(job.job_id, "hydra", text, "info")
await process.wait()
```

---

## Zusammenfassung: Checkliste

| # | Datei | Was ändern |
|---|-------|-----------|
| 1 | `config.py` | `USE_MOCK` auf `false` setzen |
| 2 | `tools/nmap_runner.py` | Mock-Block durch `subprocess` ersetzen |
| 3 | `tools/nuclei_runner.py` | Mock-Block durch `subprocess` ersetzen |
| 4 | `tools/zap_runner.py` | Mock-Block durch REST-API-Aufrufe ersetzen |
| 5 | `tools/msf_runner.py` | Mock-Block durch MsfRPC oder subprocess ersetzen |
| 6 | `tools/hydra_runner.py` | Mock-Block durch `subprocess` ersetzen |
