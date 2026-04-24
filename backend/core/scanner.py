"""
White Hack Server - Basis-Scanner-Klasse

Abstrakte Basisklasse, von der alle Tool-Runner erben.
Stellt die gemeinsame Schnittstelle bereit.
"""

from abc import ABC, abstractmethod
from typing import AsyncGenerator
from core.models import ScanJob, TerminalMessage


class BaseScanner(ABC):
    """
    Abstrakte Basisklasse für alle Security-Tool-Wrapper.

    Jeder Runner (Nmap, Nuclei, ZAP, MSF, Hydra) erbt von dieser Klasse
    und implementiert die run()-Methode.
    """

    def __init__(self, tool_path: str, use_mock: bool = True):
        self.tool_path = tool_path
        self.use_mock = use_mock

    @abstractmethod
    async def run(self, job: ScanJob) -> AsyncGenerator[TerminalMessage, None]:
        """
        Führt den Scan aus und liefert Echtzeit-Nachrichten via AsyncGenerator.

        Args:
            job: Der ScanJob mit allen Parametern (Ziel-IP, Ports etc.)

        Yields:
            TerminalMessage: Statusnachrichten für das Frontend-Terminal.
        """
        pass

    @abstractmethod
    async def parse_results(self, job: ScanJob, raw_output: str) -> ScanJob:
        """
        Parst die rohe Ausgabe des Tools und aktualisiert den ScanJob.

        Args:
            job: Der aktuelle ScanJob.
            raw_output: Die rohe Text-Ausgabe des Tools.

        Returns:
            ScanJob: Der aktualisierte Job mit geparsten Ergebnissen.
        """
        pass

    def _emit(self, job_id: str, tool: str, message: str,
              level: str = "info") -> TerminalMessage:
        """Hilfsfunktion zum Erstellen von Terminal-Nachrichten."""
        from datetime import datetime
        return TerminalMessage(
            timestamp=datetime.now().strftime("%H:%M:%S"),
            job_id=job_id,
            tool=tool,
            message=message,
            level=level,
        )
