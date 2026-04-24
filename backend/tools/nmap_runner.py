"""
White Hack Server - Nmap Runner

Wrapper für den Nmap Port- und Service-Scanner.
Im Mock-Modus werden simulierte Daten zurückgegeben.

╔══════════════════════════════════════════════════════════════╗
║  INTEGRATION: Siehe doc/Tool-Integration.md Abschnitt 1     ║
║  Die mit "# >>> MOCK >>>" markierten Bereiche müssen        ║
║  durch echte Nmap-Aufrufe ersetzt werden.                   ║
╚══════════════════════════════════════════════════════════════╝
"""

import asyncio
from datetime import datetime
from typing import AsyncGenerator

from core.scanner import BaseScanner
from core.models import ScanJob, TerminalMessage, PortResult, ScanStatus
from mock.mock_data import MOCK_NMAP_PORTS, MOCK_NMAP_LOG_LINES, get_random_ports
from config import TOOL_PATHS, USE_MOCK


class NmapRunner(BaseScanner):

    def __init__(self):
        super().__init__(
            tool_path=TOOL_PATHS["nmap"],
            use_mock=USE_MOCK,
        )

    async def run(self, job: ScanJob) -> AsyncGenerator[TerminalMessage, None]:
        job.status = ScanStatus.RUNNING

        if self.use_mock:
            # >>> MOCK >>> Simulierte Nmap-Ausgabe
            # Ersetze diesen Block durch den echten Nmap-Aufruf.
            # Siehe doc/Tool-Integration.md Abschnitt 1 für die genaue Anleitung.
            yield self._emit(job.job_id, "nmap", f"[MOCK] Starting Nmap scan against {job.target}", "info")

            for i, line in enumerate(MOCK_NMAP_LOG_LINES):
                formatted = line.format(
                    target=job.target,
                    time=datetime.now().strftime("%H:%M:%S"),
                )
                job.log_lines.append(formatted)
                yield self._emit(job.job_id, "nmap", formatted, "info")

                progress = int((i + 1) / len(MOCK_NMAP_LOG_LINES) * 100)
                job.progress = progress
                await asyncio.sleep(0.3)

            # Simulierte Ports hinzufügen
            mock_ports = get_random_ports(6)
            for p in mock_ports:
                port_result = PortResult(**p)
                job.ports.append(port_result)
                yield self._emit(
                    job.job_id, "nmap",
                    f"  [+] Port {p['port']}/{p['protocol']} OPEN - {p['service']} ({p.get('version', 'unknown')})",
                    "success"
                )
                await asyncio.sleep(0.15)

            job.status = ScanStatus.COMPLETED
            job.completed_at = datetime.now()
            yield self._emit(job.job_id, "nmap", f"Scan completed. {len(mock_ports)} open ports found.", "success")
            # <<< MOCK <<<

        else:
            # ============================================================
            # ECHTER NMAP-AUFRUF
            # Dieser Block wird ausgeführt wenn USE_MOCK=false
            # Du musst hier den subprocess-Aufruf einsetzen.
            # Siehe doc/Tool-Integration.md
            # ============================================================
            yield self._emit(job.job_id, "nmap", "ERROR: Echter Nmap-Modus ist noch nicht implementiert.", "error")
            yield self._emit(job.job_id, "nmap", "Setze WHS_USE_MOCK=true oder implementiere den echten Aufruf.", "error")
            job.status = ScanStatus.FAILED

    async def parse_results(self, job: ScanJob, raw_output: str) -> ScanJob:
        """Parst die XML-Ausgabe von Nmap (wird im echten Modus genutzt)."""
        # Im echten Modus würdest du hier die XML-Ausgabe von nmap -oX parsen
        return job
