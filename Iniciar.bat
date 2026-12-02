@echo off
cd /d "%~dp0"
python -m sistemarural
if errorlevel 1 pause
