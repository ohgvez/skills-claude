@echo off
setlocal
rem Doppio clic: aggiorna il repo, copia la skill in .claude\skills e installa Pillow.
cd /d "%~dp0"
git pull --ff-only
if errorlevel 1 echo ATTENZIONE: aggiornamento da GitHub non riuscito, uso i file gia' presenti.
set "DEST=%USERPROFILE%\.claude\skills\anyone3d"
robocopy "%~dp0." "%DEST%" /E /XF INSTALLA.bat >nul
if errorlevel 8 (
  echo Copia non riuscita.
  pause
  exit /b 1
)
echo Skill copiata in %DEST%
set "PY=python"
where py >nul 2>nul && set "PY=py"
%PY% -m pip install -r "%DEST%\requirements.txt"
if errorlevel 1 echo Pillow non installato: controlla che Python sia presente.
pause
