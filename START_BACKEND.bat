@echo off
REM SwaraAI Backend Startup Script

echo.
echo ===============================================
echo SwaraAI Backend - Starting
echo ===============================================
echo.

REM Kill any existing Python processes
echo [1] Cleaning up old processes...
taskkill /F /IM python.exe >nul 2>&1
timeout /t 2 /nobreak >nul

REM Navigate to backend directory
cd /d "%~dp0codebase\backend"

REM Start the backend
echo [2] Starting backend on http://localhost:17493
echo.
python -m uvicorn source.main:app --port 17493

echo.
echo Backend stopped.
pause
