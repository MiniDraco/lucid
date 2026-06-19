@echo off
REM Serve LUCID on a free port and open it (auto-avoids port-in-use conflicts).
cd /d "%~dp0"
python serve.py
pause
