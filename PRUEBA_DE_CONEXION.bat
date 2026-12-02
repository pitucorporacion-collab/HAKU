@echo off
title VISION LINK - PRUEBA DE CONEXION
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Primero ejecuta INICIAR_EMISOR.bat para instalar las dependencias.
  pause
  exit /b 1
)
call ".venv\Scripts\activate.bat"
python -m emitter.send_test
pause
