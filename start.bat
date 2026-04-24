@echo off
chcp 65001 >nul
title White Hack Server - Launcher

echo.
echo  ============================================================
echo   WHITE HACK SERVER - Launcher
echo  ============================================================
echo.
echo   Frontend:   http://localhost:5173
echo   Backend:    http://localhost:8000
echo   API Docs:   http://localhost:8000/docs
echo.
echo  ============================================================
echo.
echo  [1/2] Starte Backend (FastAPI auf Port 8000)...

start "WhiteHack Backend" cmd /k "cd /d %~dp0backend && python main.py"

echo  [2/2] Starte Frontend (Vite auf Port 5173)...

start "WhiteHack Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

echo.
echo  Warte 3 Sekunden bis die Server bereit sind...
timeout /t 3 /nobreak >nul

echo  Oeffne Browser...
start "" http://localhost:5173

echo.
echo  ============================================================
echo   Alles gestartet! Browser sollte sich oeffnen.
echo.
echo   Zum Beenden: Schliesse die zwei Konsolenfenster
echo   "WhiteHack Backend" und "WhiteHack Frontend".
echo  ============================================================
echo.
pause
