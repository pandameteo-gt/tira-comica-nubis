@echo off
chcp 65001 >nul
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "PY=G:\Nubis_Voz\venv_cb\Scripts\python.exe"
if not exist "%PY%" set "PY=G:\Nubis_Voz\venv\Scripts\python.exe"
if not exist "%PY%" (echo No encuentro Python en G:\Nubis_Voz & pause & exit /b 1)
"%PY%" generar_voces_local.py
if errorlevel 1 (echo. & echo Hubo un error. Revisa registro_local.txt)
timeout /t 20
