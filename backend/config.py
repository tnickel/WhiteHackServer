"""
White Hack Server - Konfiguration

Hier werden die Pfade zu allen Security-Tools definiert.
Nach der Installation der Tools (siehe doc/Tool-Installation.md)
müssen die Pfade hier angepasst werden.
"""

import os

# ============================================================
# .ENV LADEN
# Lade die zentrale .env Datei aus dem Hauptverzeichnis
# ============================================================
env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
if os.path.exists(env_path):
    with open(env_path, 'r') as f:
        for line in f:
            if '=' in line and not line.strip().startswith('#'):
                key, value = line.strip().split('=', 1)
                os.environ[key.strip()] = value.strip()

# ============================================================
# TOOL-PFADE KONFIGURATION

TOOL_PATHS = {
    "nmap": os.environ.get(
        "WHS_NMAP_PATH",
        r"C:\Program Files (x86)\Nmap\nmap.exe"
    ),
    "nuclei": os.environ.get(
        "WHS_NUCLEI_PATH",
        r"C:\Tools\nuclei\nuclei.exe"
    ),
    "zap_api": os.environ.get(
        "WHS_ZAP_API",
        "http://localhost:8090"
    ),
    "zap_api_key": os.environ.get(
        "WHS_ZAP_API_KEY",
        "changeme"
    ),
    "msfconsole": os.environ.get(
        "WHS_MSF_PATH",
        r"C:\metasploit-framework\bin\msfconsole.bat"
    ),
    "msfrpc_host": os.environ.get("WHS_MSFRPC_HOST", "127.0.0.1"),
    "msfrpc_port": int(os.environ.get("WHS_MSFRPC_PORT", "55553")),
    "msfrpc_password": os.environ.get("WHS_MSFRPC_PASSWORD", "changeme"),
    "hydra": os.environ.get(
        "WHS_HYDRA_PATH",
        r"C:\Tools\hydra\hydra.exe"
    ),
}

# Server-Konfiguration
SERVER_HOST = "0.0.0.0"
SERVER_PORT = 8000

# Mock-Modus: Wenn True, werden keine echten Tools aufgerufen,
# sondern simulierte Daten zurückgegeben.
USE_MOCK = os.environ.get("WHS_USE_MOCK", "true").lower() == "true"
