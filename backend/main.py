"""
White Hack Server - FastAPI Backend

Haupt-API-Server mit REST-Endpunkten und WebSocket-Support
für Echtzeit-Kommunikation mit dem Frontend.
"""

import uuid
import asyncio
import json
from datetime import datetime
from typing import Dict

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from core.models import (
    ScanRequest, ScanJob, ScanType, ScanStatus,
    ScanProfile, TerminalMessage,
)
from tools.nmap_runner import NmapRunner
from tools.nuclei_runner import NucleiRunner
from tools.zap_runner import ZapRunner
from tools.msf_runner import MsfRunner
from tools.hydra_runner import HydraRunner
from config import SERVER_HOST, SERVER_PORT, USE_MOCK

# ============================================================
# App Setup
# ============================================================

app = FastAPI(
    title="White Hack Server",
    description="Penetration Testing Orchestration Platform",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# State Management
# ============================================================

# Alle laufenden und abgeschlossenen Scan-Jobs
scan_jobs: Dict[str, ScanJob] = {}

# Aktive WebSocket-Verbindungen
active_connections: list[WebSocket] = []

# Tool-Runner Instanzen
runners = {
    ScanType.NMAP: NmapRunner(),
    ScanType.NUCLEI: NucleiRunner(),
    ScanType.ZAP: ZapRunner(),
    ScanType.METASPLOIT: MsfRunner(),
    ScanType.BRUTE_FORCE: HydraRunner(),
}


# ============================================================
# WebSocket Management
# ============================================================

async def broadcast(message: dict):
    """Sendet eine Nachricht an alle verbundenen WebSocket-Clients."""
    disconnected = []
    for ws in active_connections:
        try:
            await ws.send_json(message)
        except Exception:
            disconnected.append(ws)
    for ws in disconnected:
        active_connections.remove(ws)


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    active_connections.append(websocket)
    try:
        # Sende initiale Daten
        await websocket.send_json({
            "type": "init",
            "jobs": {jid: job.model_dump(mode="json") for jid, job in scan_jobs.items()},
            "mock_mode": USE_MOCK,
        })
        # Halte Verbindung offen
        while True:
            data = await websocket.receive_text()
            # Client kann Befehle senden (z.B. Job abbrechen)
            msg = json.loads(data)
            if msg.get("action") == "cancel" and msg.get("job_id") in scan_jobs:
                scan_jobs[msg["job_id"]].status = ScanStatus.CANCELLED
    except WebSocketDisconnect:
        if websocket in active_connections:
            active_connections.remove(websocket)


# ============================================================
# REST API Endpoints
# ============================================================

@app.get("/")
async def root():
    return {
        "name": "White Hack Server",
        "version": "1.0.0",
        "mock_mode": USE_MOCK,
        "active_jobs": len([j for j in scan_jobs.values() if j.status == ScanStatus.RUNNING]),
        "total_jobs": len(scan_jobs),
    }


@app.get("/api/status")
async def get_status():
    """Gibt den Server-Status und eine Übersicht aller Jobs zurück."""
    return {
        "mock_mode": USE_MOCK,
        "jobs": {jid: job.model_dump(mode="json") for jid, job in scan_jobs.items()},
        "stats": {
            "total_scans": len(scan_jobs),
            "running": len([j for j in scan_jobs.values() if j.status == ScanStatus.RUNNING]),
            "completed": len([j for j in scan_jobs.values() if j.status == ScanStatus.COMPLETED]),
            "failed": len([j for j in scan_jobs.values() if j.status == ScanStatus.FAILED]),
            "total_vulns": sum(len(j.vulnerabilities) for j in scan_jobs.values()),
            "total_ports": sum(len(j.ports) for j in scan_jobs.values()),
            "total_credentials": sum(len(j.brute_force_results) for j in scan_jobs.values()),
        }
    }


@app.post("/api/scan")
async def start_scan(request: ScanRequest):
    """Startet einen neuen Scan-Job."""
    job_id = str(uuid.uuid4())[:8]

    job = ScanJob(
        job_id=job_id,
        target=request.target,
        scan_type=request.scan_type,
        profile=request.profile,
        status=ScanStatus.PENDING,
        started_at=datetime.now(),
    )

    scan_jobs[job_id] = job

    # Broadcast: Neuer Job gestartet
    await broadcast({
        "type": "job_created",
        "job": job.model_dump(mode="json"),
    })

    if request.scan_type == ScanType.FULL_SCAN:
        # Full Scan: Alle Tools nacheinander
        asyncio.create_task(_run_full_scan(job))
    else:
        # Einzelnes Tool
        asyncio.create_task(_run_single_scan(job))

    return {"job_id": job_id, "status": "started"}


@app.get("/api/jobs")
async def get_jobs():
    """Gibt alle Jobs zurück."""
    return {jid: job.model_dump(mode="json") for jid, job in scan_jobs.items()}


@app.get("/api/jobs/{job_id}")
async def get_job(job_id: str):
    """Gibt einen spezifischen Job zurück."""
    if job_id not in scan_jobs:
        return {"error": "Job not found"}, 404
    return scan_jobs[job_id].model_dump(mode="json")


@app.delete("/api/jobs/{job_id}")
async def cancel_job(job_id: str):
    """Bricht einen laufenden Job ab."""
    if job_id in scan_jobs:
        scan_jobs[job_id].status = ScanStatus.CANCELLED
        await broadcast({
            "type": "job_update",
            "job": scan_jobs[job_id].model_dump(mode="json"),
        })
        return {"status": "cancelled"}
    return {"error": "Job not found"}


@app.delete("/api/jobs")
async def clear_jobs():
    """Löscht alle abgeschlossenen Jobs."""
    to_remove = [
        jid for jid, job in scan_jobs.items()
        if job.status in (ScanStatus.COMPLETED, ScanStatus.FAILED, ScanStatus.CANCELLED)
    ]
    for jid in to_remove:
        del scan_jobs[jid]
    return {"removed": len(to_remove)}


# ============================================================
# Scan Execution
# ============================================================

async def _run_single_scan(job: ScanJob):
    """Führt einen einzelnen Scan-Typ aus."""
    runner = runners.get(job.scan_type)
    if not runner:
        job.status = ScanStatus.FAILED
        return

    try:
        async for msg in runner.run(job):
            await broadcast({
                "type": "terminal",
                "message": msg.model_dump(mode="json"),
            })
            # Auch Job-Update senden
            await broadcast({
                "type": "job_update",
                "job": job.model_dump(mode="json"),
            })
    except Exception as e:
        job.status = ScanStatus.FAILED
        job.log_lines.append(f"ERROR: {str(e)}")
        await broadcast({
            "type": "terminal",
            "message": TerminalMessage(
                timestamp=datetime.now().strftime("%H:%M:%S"),
                job_id=job.job_id,
                tool=job.scan_type.value,
                message=f"FATAL ERROR: {str(e)}",
                level="error",
            ).model_dump(mode="json"),
        })


async def _run_full_scan(job: ScanJob):
    """Führt alle Scan-Tools nacheinander aus (Full Scan)."""
    scan_sequence = [
        ScanType.NMAP,
        ScanType.NUCLEI,
        ScanType.ZAP,
        ScanType.METASPLOIT,
    ]

    for scan_type in scan_sequence:
        if job.status == ScanStatus.CANCELLED:
            break

        runner = runners.get(scan_type)
        if not runner:
            continue

        # Temporär den Scan-Typ des Jobs ändern für den Runner
        original_type = job.scan_type
        job.scan_type = scan_type

        try:
            async for msg in runner.run(job):
                await broadcast({
                    "type": "terminal",
                    "message": msg.model_dump(mode="json"),
                })
                await broadcast({
                    "type": "job_update",
                    "job": job.model_dump(mode="json"),
                })
        except Exception as e:
            job.log_lines.append(f"ERROR in {scan_type.value}: {str(e)}")

        job.scan_type = original_type

    if job.status != ScanStatus.CANCELLED:
        job.status = ScanStatus.COMPLETED
        job.completed_at = datetime.now()
        await broadcast({
            "type": "job_update",
            "job": job.model_dump(mode="json"),
        })


# ============================================================
# Startup
# ============================================================

if __name__ == "__main__":
    import uvicorn
    mock_label = "ON (Demo-Daten)" if USE_MOCK else "OFF (Echte Tools)"
    print("")
    print("=" * 60)
    print("  WHITE HACK SERVER v1.0")
    print("=" * 60)
    print(f"  Mock Mode:  {mock_label}")
    print(f"  API:        http://{SERVER_HOST}:{SERVER_PORT}")
    print(f"  WebSocket:  ws://{SERVER_HOST}:{SERVER_PORT}/ws")
    print("=" * 60)
    print("")
    uvicorn.run(app, host=SERVER_HOST, port=SERVER_PORT)
