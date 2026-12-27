@echo off
setlocal
rem Doppio clic: copia la skill in .claude\skills e installa SkillSpector.
cd /d "%~dp0"
git pull --ff-only
if errorlevel 1 echo ATTENZIONE: aggiornamento da GitHub non riuscito, uso i file gia' presenti.
set "DEST=%USERPROFILE%\.claude\skills\skill-inspector"
robocopy "%~dp0." "%DEST%" /E /XF INSTALLA.bat .gitattributes >nul
if errorlevel 8 (
  echo Copia non riuscita.
  pause
  exit /b 1
)
where uv >nul 2>nul
if not errorlevel 1 (
  uv tool install --python 3.13 skillspector==2.14.0
) else (
  py -3.13 -m pip install skillspector==2.14.0 || py -3.12 -m pip install skillspector==2.14.0
)
if errorlevel 1 (
  echo Installazione non riuscita: serve Python 3.12 o 3.13.
) else (
  echo Fatto.
)
pause
