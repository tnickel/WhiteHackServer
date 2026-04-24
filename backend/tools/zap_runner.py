"""
White Hack Server - OWASP ZAP Runner

Wrapper für den OWASP ZAP Web Application Scanner.

╔══════════════════════════════════════════════════════════════╗
║  INTEGRATION: Siehe doc/Tool-Integration.md Abschnitt 3     ║
║  Die mit "# >>> MOCK >>>" markierten Bereiche müssen        ║
║  durch echte ZAP-API-Aufrufe ersetzt werden.                ║
╚══════════════════════════════════════════════════════════════╝
"""

import asyncio
from datetime import datetime
from typing import AsyncGenerator

from core.scanner import BaseScanner
from core.models import ScanJob, TerminalMessage, VulnerabilityResult, ScanStatus
from mock.mock_data import MOCK_ZAP_VULNS, MOCK_ZAP_LOG_LINES
from config import TOOL_PATHS, USE_MOCK


class ZapRunner(BaseScanner):

    def __init__(self):
        super().__init__(
            tool_path=TOOL_PATHS["zap_api"],
            use_mock=USE_MOCK,
        )

    async def run(self, job: ScanJob) -> AsyncGenerator[TerminalMessage, None]:
        job.status = ScanStatus.RUNNING

        if self.use_mock:
            # >>> MOCK >>> Simulierte ZAP-Ausgabe
            yield self._emit(job.job_id, "zap", f"[MOCK] Starting OWASP ZAP web scan against {job.target}", "info")

            for i, line in enumerate(MOCK_ZAP_LOG_LINES):
                formatted = line.format(
                    target=job.target,
                    time=datetime.now().strftime("%H:%M:%S"),
                )
                job.log_lines.append(formatted)

                level = "info"
                if "ALERT" in formatted:
                    level = "warning"

                yield self._emit(job.job_id, "zap", formatted, level)
                progress = int((i + 1) / len(MOCK_ZAP_LOG_LINES) * 100)
                job.progress = progress
                await asyncio.sleep(0.5)

            for vuln_data in MOCK_ZAP_VULNS:
                vuln = VulnerabilityResult(**vuln_data)
                job.vulnerabilities.append(vuln)

            job.status = ScanStatus.COMPLETED
            job.completed_at = datetime.now()
            yield self._emit(
                job.job_id, "zap",
                f"Web scan completed. {len(MOCK_ZAP_VULNS)} alerts found.",
                "success"
            )
            # <<< MOCK <<<

        else:
            yield self._emit(job.job_id, "zap", "ERROR: Echter ZAP-Modus ist noch nicht implementiert.", "error")
            job.status = ScanStatus.FAILED

    async def parse_results(self, job: ScanJob, raw_output: str) -> ScanJob:
        return job
