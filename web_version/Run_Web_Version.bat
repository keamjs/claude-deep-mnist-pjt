@echo off
REM Double-click this file in Windows Explorer to launch the web version.
REM It starts the Flask server in the background (no console window) and
REM opens your default browser once the server is ready to accept requests.
cd /d "%~dp0"

start "" pyw app.py

:wait_loop
curl -s -o nul http://127.0.0.1:5000/
if errorlevel 1 (
    timeout /t 1 /nobreak >nul
    goto wait_loop
)

start "" http://127.0.0.1:5000
