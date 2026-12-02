@echo off
title VISION LINK - RECEPTOR
cd /d "%~dp0"
echo ========================================
echo        VISION LINK - RECEPTOR
echo ========================================
where py >nul 2>nul
if errorlevel 1 (
  echo No se encontro Python. Instala Python 3.11 o superior desde python.org
  echo Durante la instalacion marca "Add Python to PATH".
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  echo Preparando el receptor por primera vez...
  py -3 -m venv .venv
  if errorlevel 1 goto error
)
call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 goto error
if not exist ".env" (
  copy ".env.example" ".env" >nul
  echo.
  echo IMPORTANTE: abre el archivo .env y cambia VISION_LINK_TOKEN
  echo por una clave larga de al menos 32 caracteres.
  notepad .env
  echo Cuando guardes y cierres el Bloc de notas, el receptor arrancara.
  pause
)
echo.
echo Receptor iniciando en el puerto 8765...
echo Deja esta ventana abierta. Para detenerlo: Ctrl+C
python -m receiver.main
pause
exit /b 0
:error
echo.
echo Hubo un error al preparar o iniciar el receptor.
pause
exit /b 1
