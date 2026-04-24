"""
White Hack Server - Datenmodelle

Pydantic-Modelle für die API-Kommunikation zwischen Frontend und Backend.
"""

from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum
from datetime import datetime


class ScanType(str, Enum):
    NMAP = "nmap"
    NUCLEI = "nuclei"
    ZAP = "zap"
    METASPLOIT = "metasploit"
    BRUTE_FORCE = "brute_force"
    FULL_SCAN = "full_scan"


class ScanProfile(str, Enum):
    STEALTH = "stealth"
    NORMAL = "normal"
    AGGRESSIVE = "aggressive"


class ScanStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class Severity(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class ScanRequest(BaseModel):
    """Anfrage zum Starten eines Scans"""
    target: str = Field(..., description="Ziel-IP oder Domain")
    scan_type: ScanType = Field(..., description="Art des Scans")
    profile: ScanProfile = Field(default=ScanProfile.NORMAL, description="Scan-Profil")
    ports: Optional[str] = Field(default=None, description="Port-Range, z.B. '1-1000' oder '22,80,443'")
    wordlist: Optional[str] = Field(default=None, description="Wortliste für Brute-Force")
    username: Optional[str] = Field(default=None, description="Benutzername für Brute-Force")
    service: Optional[str] = Field(default=None, description="Dienst für Brute-Force (ssh, ftp, http)")


class PortResult(BaseModel):
    """Ergebnis eines Port-Scans"""
    port: int
    state: str
    service: str
    version: Optional[str] = None
    protocol: str = "tcp"


class VulnerabilityResult(BaseModel):
    """Eine gefundene Schwachstelle"""
    id: str
    name: str
    severity: Severity
    description: str
    cve: Optional[str] = None
    reference: Optional[str] = None
    tool: str
    exploitable: bool = False


class BruteForceResult(BaseModel):
    """Ergebnis eines Brute-Force-Angriffs"""
    service: str
    host: str
    port: int
    username: str
    password: str
    success: bool


class ScanJob(BaseModel):
    """Status eines laufenden oder abgeschlossenen Scan-Jobs"""
    job_id: str
    target: str
    scan_type: ScanType
    profile: ScanProfile
    status: ScanStatus
    progress: int = 0  # 0-100
    started_at: datetime
    completed_at: Optional[datetime] = None
    ports: list[PortResult] = []
    vulnerabilities: list[VulnerabilityResult] = []
    brute_force_results: list[BruteForceResult] = []
    log_lines: list[str] = []


class TerminalMessage(BaseModel):
    """Eine Nachricht für das Frontend-Terminal"""
    timestamp: str
    job_id: str
    tool: str
    message: str
    level: str = "info"  # info, success, warning, error
