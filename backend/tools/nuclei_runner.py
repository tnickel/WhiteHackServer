"""
White Hack Server - Nuclei Runner

Wrapper für den Nuclei Schwachstellen-Scanner.

╔══════════════════════════════════════════════════════════════╗
║  INTEGRATION: Siehe doc/Tool-Integration.md Abschnitt 2     ║
║  Die mit "# >>> MOCK >>>" markierten Bereiche müssen        ║
║  durch echte Nuclei-Aufrufe ersetzt werden.                 ║
╚══════════════════════════════════════════════════════════════╝
"""

import asyncio
from datetime import datetime
from typing import AsyncGenerator

from core.scanner import BaseScanner
from core.models import ScanJob, TerminalMessage, VulnerabilityResult, ScanStatus
from mock.mock_data import MOCK_NUCLEI_VULNS, MOCK_NUCLEI_LOG_LINES
from config import TOOL_PATHS, USE_MOCK


class NucleiRunner(BaseScanner):

    def __init__(self):
        super().__init__(
            tool_path=TOOL_PATHS["nuclei"],
            use_mock=USE_MOCK,
        )

    async def run(self, job: ScanJob) -> AsyncGenerator[TerminalMessage, None]:
        job.status = ScanStatus.RUNNING

        if self.use_mock:
            # >>> MOCK >>> Simulierte Nuclei-Ausgabe
            yield self._emit(job.job_id, "nuclei", f"[MOCK] Starting Nuclei vulnerability scan against {job.target}", "info")

            for i, line in enumerate(MOCK_NUCLEI_LOG_LINES):
                formatted = line.format(
                    target=job.target,
                    time=datetime.now().strftime("%H:%M:%S"),
                )
                job.log_lines.append(formatted)

                level = "info"
                if "[critical]" in formatted:
                    level = "error"
                elif "[high]" in formatted:
                    level = "warning"
                elif "[medium]" in formatted:
                    level = "warning"

                yield self._emit(job.job_id, "nuclei", formatted, level)
                progress = int((i + 1) / len(MOCK_NUCLEI_LOG_LINES) * 100)
                job.progress = progress
                await asyncio.sleep(0.4)

            for vuln_data in MOCK_NUCLEI_VULNS:
                vuln = VulnerabilityResult(**vuln_data)
                job.vulnerabilities.append(vuln)

            job.status = ScanStatus.COMPLETED
            job.completed_at = datetime.now()
            yield self._emit(
                job.job_id, "nuclei",
                f"Scan completed. {len(MOCK_NUCLEI_VULNS)} vulnerabilities found.",
                "success"
            )
            # <<< MOCK <<<

        else:
            yield self._emit(job.job_id, "nuclei", "ERROR: Echter Nuclei-Modus ist noch nicht implementiert.", "error")
            job.status = ScanStatus.FAILED

    async def parse_results(self, job: ScanJob, raw_output: str) -> ScanJob:
        return job
