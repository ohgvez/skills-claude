@echo off
setlocal
rem Doppio clic: scarica le novita' da GitHub e installa i plugin in Blender.
cd /d "%~dp0"

tasklist /fi "imagename eq blender.exe" | find /i "blender.exe" >nul
if not errorlevel 1 (
  echo Chiudi Blender e rilancia questo file.
  pause
  exit /b 1
)

git pull --ff-only
if errorlevel 1 echo ATTENZIONE: aggiornamento da GitHub non riuscito, uso i file gia' presenti.

set "BL="
for /d %%D in ("%ProgramFiles%\Blender Foundation\Blender *") do if exist "%%D\blender.exe" set "BL=%%D\blender.exe"
if defined BLENDER_EXE set "BL=%BLENDER_EXE%"
if not defined BL (
  echo Blender non trovato. Imposta la variabile BLENDER_EXE con il percorso di blender.exe
  pause
  exit /b 1
)

"%BL%" --background --python-exit-code 1 --python "%~dp0installa.py"
if errorlevel 1 echo Qualche plugin non e' stato installato: leggi le righe con X qui sopra.
pause
