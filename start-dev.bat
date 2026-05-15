@echo off

title AI Research Platform Launcher

echo ==========================================
echo Starting AI Research Platform
echo ==========================================
echo.

REM ==========================================
REM ROOT
REM ==========================================

set ROOT=%~dp0
set ROOT=%ROOT:~0,-1%

set BACKEND=%ROOT%\backend
set FRONTEND=%ROOT%\frontend

echo Backend:
echo %BACKEND%

echo.
echo Frontend:
echo %FRONTEND%
echo.

REM ==========================================
REM BACKEND
REM ==========================================

start "Backend Server" cmd /k "cd /d %BACKEND% && python run.py"

timeout /t 3 /nobreak >nul

REM ==========================================
REM FRONTEND
REM ==========================================

start "Frontend Server" cmd /k "cd /d %FRONTEND% && npm run dev"

echo.
echo ==========================================
echo Backend:  http://127.0.0.1:8000
echo Frontend: http://localhost:3000
echo ==========================================
echo.

pause