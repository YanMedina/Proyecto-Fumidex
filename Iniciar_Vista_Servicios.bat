@echo off
cd /d "%~dp0"
set "PYTHON=%~dp0venv\Scripts\python.exe"
if not exist "%PYTHON%" set "PYTHON=%~dp0.venv\Scripts\python.exe"
if not exist "%PYTHON%" (
    echo No se encontro Python dentro de venv o .venv.
    echo Crea el entorno con: py -3 -m venv .venv
    echo Luego instala las dependencias con: .venv\Scripts\python.exe -m pip install -r requirements.txt
    pause
    exit /b 1
)
"%PYTHON%" -m src.gui_main
if errorlevel 1 pause
