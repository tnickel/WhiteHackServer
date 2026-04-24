"""
White Hack Server - Mock-Daten

Simulierte Ausgaben aller Security-Tools für den Demo-Modus.
Diese Daten werden verwendet, wenn USE_MOCK=true in der config.py steht.
"""

import random

# ============================================================
# NMAP MOCK-DATEN
# ============================================================

MOCK_NMAP_PORTS = [
    {"port": 22, "state": "open", "service": "ssh", "version": "OpenSSH 8.9p1 Ubuntu 3ubuntu0.6", "protocol": "tcp"},
    {"port": 53, "state": "open", "service": "domain", "version": "ISC BIND 9.18.18", "protocol": "tcp"},
    {"port": 80, "state": "open", "service": "http", "version": "nginx 1.24.0", "protocol": "tcp"},
    {"port": 443, "state": "open", "service": "https", "version": "nginx 1.24.0", "protocol": "tcp"},
    {"port": 3306, "state": "open", "service": "mysql", "version": "MySQL 8.0.36", "protocol": "tcp"},
    {"port": 5432, "state": "open", "service": "postgresql", "version": "PostgreSQL 16.2", "protocol": "tcp"},
    {"port": 8080, "state": "open", "service": "http-proxy", "version": "Apache Tomcat 9.0.85", "protocol": "tcp"},
    {"port": 8443, "state": "open", "service": "https-alt", "version": "Apache Tomcat 9.0.85", "protocol": "tcp"},
    {"port": 6379, "state": "open", "service": "redis", "version": "Redis 7.2.4", "protocol": "tcp"},
    {"port": 27017, "state": "open", "service": "mongodb", "version": "MongoDB 7.0.5", "protocol": "tcp"},
    {"port": 21, "state": "open", "service": "ftp", "version": "vsftpd 3.0.5", "protocol": "tcp"},
    {"port": 25, "state": "open", "service": "smtp", "version": "Postfix smtpd", "protocol": "tcp"},
    {"port": 110, "state": "open", "service": "pop3", "version": "Dovecot pop3d", "protocol": "tcp"},
    {"port": 139, "state": "open", "service": "netbios-ssn", "version": "Samba smbd 4.18.6", "protocol": "tcp"},
    {"port": 445, "state": "open", "service": "microsoft-ds", "version": "Samba smbd 4.18.6", "protocol": "tcp"},
]

MOCK_NMAP_LOG_LINES = [
    "Starting Nmap 7.94 ( https://nmap.org )",
    "Initiating Ping Scan at {time}",
    "Scanning {target} [4 ports]",
    "Completed Ping Scan at {time}, 0.04s elapsed (1 total hosts)",
    "Initiating Parallel DNS resolution of 1 host. at {time}",
    "Completed Parallel DNS resolution at {time}, 0.02s elapsed",
    "Initiating SYN Stealth Scan at {time}",
    "Scanning {target} [1000 ports]",
    "Discovered open port 22/tcp on {target}",
    "Discovered open port 80/tcp on {target}",
    "Discovered open port 443/tcp on {target}",
    "Discovered open port 3306/tcp on {target}",
    "Discovered open port 8080/tcp on {target}",
    "Completed SYN Stealth Scan at {time}, 1.21s elapsed (1000 total ports)",
    "Initiating Service scan at {time}",
    "Scanning 5 services on {target}",
    "Completed Service scan at {time}, 6.17s elapsed (5 services on 1 host)",
    "Nmap scan report for {target}",
    "Host is up (0.023s latency).",
    "Not shown: 995 closed tcp ports (reset)",
    "PORT     STATE SERVICE     VERSION",
    "22/tcp   open  ssh         OpenSSH 8.9p1 Ubuntu 3ubuntu0.6",
    "80/tcp   open  http        nginx 1.24.0",
    "443/tcp  open  ssl/http    nginx 1.24.0",
    "3306/tcp open  mysql       MySQL 8.0.36",
    "8080/tcp open  http-proxy  Apache Tomcat 9.0.85",
    "Service detection performed. Please report any incorrect results.",
    "Nmap done: 1 IP address (1 host up) scanned in 8.42 seconds",
]

# ============================================================
# NUCLEI MOCK-DATEN
# ============================================================

MOCK_NUCLEI_VULNS = [
    {
        "id": "CVE-2024-1234",
        "name": "nginx Information Disclosure",
        "severity": "medium",
        "description": "nginx 1.24.0 leaks server version in HTTP headers, aiding reconnaissance.",
        "cve": "CVE-2024-1234",
        "reference": "https://nvd.nist.gov/vuln/detail/CVE-2024-1234",
        "tool": "nuclei",
        "exploitable": False,
    },
    {
        "id": "CVE-2023-44487",
        "name": "HTTP/2 Rapid Reset Attack (DoS)",
        "severity": "high",
        "description": "The HTTP/2 protocol allows a denial of service (server resource consumption) because request cancellation can reset many streams quickly.",
        "cve": "CVE-2023-44487",
        "reference": "https://nvd.nist.gov/vuln/detail/CVE-2023-44487",
        "tool": "nuclei",
        "exploitable": False,
    },
    {
        "id": "CVE-2023-46604",
        "name": "Apache ActiveMQ Remote Code Execution",
        "severity": "critical",
        "description": "Apache ActiveMQ is vulnerable to Remote Code Execution. An attacker can execute arbitrary shell commands through the OpenWire protocol.",
        "cve": "CVE-2023-46604",
        "reference": "https://nvd.nist.gov/vuln/detail/CVE-2023-46604",
        "tool": "nuclei",
        "exploitable": True,
    },
    {
        "id": "CVE-2024-21626",
        "name": "runc Container Breakout",
        "severity": "high",
        "description": "runc before 1.1.12 has a file descriptor leak vulnerability that allows container breakout.",
        "cve": "CVE-2024-21626",
        "reference": "https://nvd.nist.gov/vuln/detail/CVE-2024-21626",
        "tool": "nuclei",
        "exploitable": True,
    },
    {
        "id": "VULN-MYSQL-NOAUTH",
        "name": "MySQL No Authentication Required",
        "severity": "critical",
        "description": "MySQL 8.0.36 on port 3306 accepts connections without authentication from trusted hosts.",
        "cve": None,
        "reference": "https://dev.mysql.com/doc/refman/8.0/en/security.html",
        "tool": "nuclei",
        "exploitable": True,
    },
    {
        "id": "VULN-REDIS-NOAUTH",
        "name": "Redis Instance Without Password",
        "severity": "critical",
        "description": "Redis 7.2.4 on port 6379 has no password set, allowing unrestricted access.",
        "cve": None,
        "reference": "https://redis.io/docs/management/security/",
        "tool": "nuclei",
        "exploitable": True,
    },
    {
        "id": "CVE-2024-23897",
        "name": "Jenkins CLI Arbitrary File Read",
        "severity": "critical",
        "description": "Jenkins 2.441 and earlier allows attackers to read arbitrary files through the CLI.",
        "cve": "CVE-2024-23897",
        "reference": "https://nvd.nist.gov/vuln/detail/CVE-2024-23897",
        "tool": "nuclei",
        "exploitable": True,
    },
    {
        "id": "VULN-SSL-WEAK",
        "name": "Weak SSL/TLS Cipher Suites",
        "severity": "low",
        "description": "Server supports weak cipher suites (TLS 1.0, RC4) that are considered insecure.",
        "cve": None,
        "reference": "https://wiki.mozilla.org/Security/Server_Side_TLS",
        "tool": "nuclei",
        "exploitable": False,
    },
]

MOCK_NUCLEI_LOG_LINES = [
    "                     __     _",
    "   ____  __  _______/ /__  (_)",
    "  / __ \\/ / / / ___/ / _ \\/ /",
    " / / / / /_/ / /__/ /  __/ /",
    "/_/ /_/\\__,_/\\___/_/\\___/_/   v3.2.0",
    "",
    "[INF] Current nuclei version: v3.2.0",
    "[INF] Current nuclei-templates version: v9.8.6",
    "[INF] New templates added in latest release: 73",
    "[INF] Templates loaded for scan: 7243",
    "[INF] Targets loaded for scan: 1",
    "[INF] Running httpx on input host",
    "[INF] Found 3 URL(s) from httpx",
    "[{time}] [CVE-2024-1234] [http] [medium] {target}:80",
    "[{time}] [CVE-2023-44487] [http] [high] {target}:443",
    "[{time}] [CVE-2023-46604] [tcp] [critical] {target}:61616",
    "[{time}] [VULN-REDIS-NOAUTH] [tcp] [critical] {target}:6379",
    "[{time}] [VULN-MYSQL-NOAUTH] [tcp] [critical] {target}:3306",
    "[{time}] [VULN-SSL-WEAK] [ssl] [low] {target}:443",
    "[INF] Scan completed. 6 vulnerabilities found.",
]


# ============================================================
# ZAP MOCK-DATEN
# ============================================================

MOCK_ZAP_VULNS = [
    {
        "id": "ZAP-SQL-INJECTION",
        "name": "SQL Injection (Time-Based Blind)",
        "severity": "critical",
        "description": "Parameter 'id' on /api/users?id=1 is vulnerable to time-based blind SQL injection.",
        "cve": None,
        "reference": "https://owasp.org/www-community/attacks/SQL_Injection",
        "tool": "zap",
        "exploitable": True,
    },
    {
        "id": "ZAP-XSS-REFLECTED",
        "name": "Cross-Site Scripting (Reflected)",
        "severity": "high",
        "description": "Parameter 'search' on /search is vulnerable to reflected XSS.",
        "cve": None,
        "reference": "https://owasp.org/www-community/attacks/xss/",
        "tool": "zap",
        "exploitable": True,
    },
    {
        "id": "ZAP-CSRF-MISSING",
        "name": "Anti-CSRF Token Missing",
        "severity": "medium",
        "description": "Form on /login does not contain an anti-CSRF token.",
        "cve": None,
        "reference": "https://owasp.org/www-community/attacks/csrf",
        "tool": "zap",
        "exploitable": False,
    },
]

MOCK_ZAP_LOG_LINES = [
    "ZAP is now listening on 0.0.0.0:8090",
    "[{time}] Starting Active Scan against {target}",
    "[{time}] Spidering {target}...",
    "[{time}] Found 24 URLs",
    "[{time}] Active scanning URL: {target}/",
    "[{time}] Active scanning URL: {target}/login",
    "[{time}] Active scanning URL: {target}/api/users",
    "[{time}] Active scanning URL: {target}/search",
    "[{time}] ALERT: SQL Injection found on /api/users?id=1",
    "[{time}] ALERT: XSS Reflected found on /search?q=test",
    "[{time}] ALERT: CSRF Token Missing on /login",
    "[{time}] Active scan completed. 3 alerts found.",
]


# ============================================================
# METASPLOIT MOCK-DATEN
# ============================================================

MOCK_MSF_VULNS = [
    {
        "id": "MSF-ETERNALBLUE",
        "name": "MS17-010 EternalBlue SMB RCE",
        "severity": "critical",
        "description": "Target is vulnerable to MS17-010 (EternalBlue). Remote code execution possible via SMBv1.",
        "cve": "CVE-2017-0144",
        "reference": "https://nvd.nist.gov/vuln/detail/CVE-2017-0144",
        "tool": "metasploit",
        "exploitable": True,
    },
]

MOCK_MSF_LOG_LINES = [
    "       =[ metasploit v6.4.1-dev                          ]",
    "+ -- --=[ 2397 exploits - 1239 auxiliary - 422 post       ]",
    "+ -- --=[ 1468 payloads - 47 encoders - 11 nops           ]",
    "+ -- --=[ 9 evasion                                       ]",
    "",
    "msf6 > use auxiliary/scanner/smb/smb_ms17_010",
    "msf6 auxiliary(scanner/smb/smb_ms17_010) > set RHOSTS {target}",
    "RHOSTS => {target}",
    "msf6 auxiliary(scanner/smb/smb_ms17_010) > run",
    "",
    "[+] {target}:445 - Host is likely VULNERABLE to MS17-010!",
    "[*] {target}:445 - Scanned 1 of 1 hosts (100% complete)",
    "[*] Auxiliary module execution completed",
]


# ============================================================
# HYDRA / BRUTE FORCE MOCK-DATEN
# ============================================================

MOCK_BRUTE_FORCE_RESULTS = [
    {"service": "ssh", "host": "{target}", "port": 22, "username": "admin", "password": "admin123", "success": True},
    {"service": "ssh", "host": "{target}", "port": 22, "username": "root", "password": "toor", "success": True},
    {"service": "ftp", "host": "{target}", "port": 21, "username": "anonymous", "password": "", "success": True},
    {"service": "mysql", "host": "{target}", "port": 3306, "username": "root", "password": "root", "success": True},
]

MOCK_BRUTE_FORCE_LOG_LINES = [
    "Hydra v9.5 (c) 2023 by van Hauser/THC & David Maciejak",
    "Hydra starting at {time}",
    "[DATA] max 16 tasks per 1 server, overall 16 tasks, 14344 login tries (l:1/p:14344), ~897 tries per task",
    "[DATA] attacking ssh://{target}:22/",
    "[STATUS] 128 tries/min, 128 tries done in 00:01h, 14216 to do in 01:52h",
    "[STATUS] 256 tries/min, 384 tries done in 00:02h, 13960 to do in 00:55h",
    "[22][ssh] host: {target}   login: admin   password: admin123",
    "[22][ssh] host: {target}   login: root   password: toor",
    "[STATUS] attack finished for {target} (valid pair found)",
    "2 of 1 target successfully completed, 2 valid passwords found",
    "Hydra finished at {time}",
]


def get_random_ports(count=None):
    """Gibt eine zufällige Auswahl von Mock-Ports zurück."""
    if count is None:
        count = random.randint(3, 8)
    return random.sample(MOCK_NMAP_PORTS, min(count, len(MOCK_NMAP_PORTS)))
