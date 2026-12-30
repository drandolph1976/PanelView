@echo off
cd /d "%~dp0"
set "PY=C:\Espressif\python_env\idf5.5_py3.11_env\Scripts\python.exe"
if not exist "%PY%" set "PY=python"
"%PY%" install.py
pause
