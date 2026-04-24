"""
White Hack Server - Hydra / Brute-Force Runner

Wrapper für Brute-Force-Angriffe (Hydra).

╔══════════════════════════════════════════════════════════════╗
║  INTEGRATION: Siehe doc/Tool-Integration.md Abschnitt 5     ║
║  Die mit "# >>> MOCK >>>" markierten Bereiche müssen        ║
║  durch echte Hydra-Aufrufe ersetzt werden.                  ║
╚══════════════════════════════════════════════════════════════╝
"""

import asyncio
from datetime import datetime
from typing import AsyncGenerator

from core.scanner import BaseScanner
from core.models import ScanJob, TerminalMessage, BruteForceResult, ScanStatus
from mock.mock_data import MOCK_BRUTE_FORCE_RESULTS, MOCK_BRUTE_FORCE_LOG_LINES
from config import TOOL_PATHS, USE_MOCK


class HydraRunner(BaseScanner):

    def __init__(self):
        super().__init__(
            tool_path=TOOL_PATHS["hydra"],
            use_mock=USE_MOCK,
        )

    async def run(self, job: ScanJob) -> AsyncGenerator[TerminalMessage, None]:
        job.status = ScanStatus.RUNNING

        if self.use_mock:
            # >>> MOCK >>> Simulierte Hydra-Ausgabe
            yield self._emit(job.job_id, "hydra", f"[MOCK] Starting brute-force attack against {job.target}", "info")

            for i, line in enumerate(MOCK_BRUTE_FORCE_LOG_LINES):
                formatted = line.format(
                    target=job.target,
                    time=datetime.now().strftime("%H:%M:%S"),
                )
                job.log_lines.append(formatted)

                level = "info"
                if "login:" in formatted:
                    level = "success"
                elif "[STATUS]" in formatted:
                    level = "warning"

                yield self._emit(job.job_id, "hydra", formatted, level)
                progress = int((i + 1) / len(MOCK_BRUTE_FORCE_LOG_LINES) * 100)
                job.progress = progress
                await asyncio.sleep(0.5)

            for bf_data in MOCK_BRUTE_FORCE_RESULTS:
                filled = {k: v.format(target=job.target) if isinstance(v, str) else v for k, v in bf_data.items()}
                bf = BruteForceResult(**filled)
                job.brute_force_results.append(bf)

            job.status = ScanStatus.COMPLETED
            job.completed_at = datetime.now()
            yield self._emit(
                job.job_id, "hydra",
                f"Brute-force completed. {len(MOCK_BRUTE_FORCE_RESULTS)} credentials found.",
                "success"
            )
            # <<< MOCK <<<

        else:
            yield self._emit(job.job_id, "hydra", "ERROR: Echter Hydra-Modus ist noch nicht implementiert.", "error")
            job.status = ScanStatus.FAILED

    async def parse_results(self, job: ScanJob, raw_output: str) -> ScanJob:
        return job
