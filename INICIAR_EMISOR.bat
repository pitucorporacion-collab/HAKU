@echo off
title VISION LINK - EMISOR
cd /d "%~dp0"
echo ========================================
echo          VISION LINK - EMISOR
echo ========================================
where py >nul 2>nul
if errorlevel 1 (
  echo No se encontro Python. Instala Python 3.11 o superior desde python.org
  echo Durante la instalacion marca "Add Python to PATH".
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  echo Preparando el emisor por primera vez...
  py -3 -m venv .venv
  if errorlevel 1 goto error
)
call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 goto error
if not exist ".env" (
  copy ".env.example" ".env" >nul
)
if not exist "config\emitter.json" (
  copy "config\emitter.example.json" "config\emitter.json" >nul
)
echo.
echo Primero configura la IP y el token del receptor.
notepad config\emitter.json
notepad .env
echo.
echo Emisor activo: mantene apretado el clic izquierdo y pulsa la ruedita.
echo Deja esta ventana abierta. Para detenerlo: Ctrl+C
python -m emitter.main
pause
exit /b 0
:error
echo.
echo Hubo un error al preparar o iniciar el emisor.
pause
exit /b 1
