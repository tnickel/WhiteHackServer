"""
White Hack Server - Metasploit Runner

Wrapper für das Metasploit Framework.

╔══════════════════════════════════════════════════════════════╗
║  INTEGRATION: Siehe doc/Tool-Integration.md Abschnitt 4     ║
║  Die mit "# >>> MOCK >>>" markierten Bereiche müssen        ║
║  durch echte MSF-RPC-Aufrufe ersetzt werden.                ║
╚══════════════════════════════════════════════════════════════╝
"""

import asyncio
from datetime import datetime
from typing import AsyncGenerator

from core.scanner import BaseScanner
from core.models import ScanJob, TerminalMessage, VulnerabilityResult, ScanStatus
from mock.mock_data import MOCK_MSF_VULNS, MOCK_MSF_LOG_LINES
from config import TOOL_PATHS, USE_MOCK


class MsfRunner(BaseScanner):

    def __init__(self):
        super().__init__(
            tool_path=TOOL_PATHS["msfconsole"],
            use_mock=USE_MOCK,
        )

    async def run(self, job: ScanJob) -> AsyncGenerator[TerminalMessage, None]:
        job.status = ScanStatus.RUNNING

        if self.use_mock:
            # >>> MOCK >>> Simulierte Metasploit-Ausgabe
            yield self._emit(job.job_id, "metasploit", f"[MOCK] Starting Metasploit scan against {job.target}", "info")

            for i, line in enumerate(MOCK_MSF_LOG_LINES):
                formatted = line.format(
                    target=job.target,
                    time=datetime.now().strftime("%H:%M:%S"),
                )
                job.log_lines.append(formatted)

                level = "info"
                if "[+]" in formatted:
                    level = "success"

                yield self._emit(job.job_id, "metasploit", formatted, level)
                progress = int((i + 1) / len(MOCK_MSF_LOG_LINES) * 100)
                job.progress = progress
                await asyncio.sleep(0.4)

            for vuln_data in MOCK_MSF_VULNS:
                vuln = VulnerabilityResult(**vuln_data)
                job.vulnerabilities.append(vuln)

            job.status = ScanStatus.COMPLETED
            job.completed_at = datetime.now()
            yield self._emit(
                job.job_id, "metasploit",
                f"Exploit scan completed. {len(MOCK_MSF_VULNS)} vulnerabilities found.",
                "success"
            )
            # <<< MOCK <<<

        else:
            yield self._emit(job.job_id, "metasploit", "ERROR: Echter Metasploit-Modus ist noch nicht implementiert.", "error")
            job.status = ScanStatus.FAILED

    async def parse_results(self, job: ScanJob, raw_output: str) -> ScanJob:
        return job
