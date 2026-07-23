@echo off
REM Double-click this file in Windows Explorer to launch the digit recognizer app.
REM It runs with pythonw, so no console window stays open.
cd /d "%~dp0"
start "" pyw recognize_app.py
