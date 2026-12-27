@echo off
setlocal
rem Scarica o aggiorna Astra 3D Studio dalla fonte originale.
set "DEST=D:\PROGETTI AI\astra-3d-studio"
if not exist "D:\PROGETTI AI\" set "DEST=%USERPROFILE%\Desktop\PROGETTI AI\astra-3d-studio"
if exist "%DEST%\.git" (
  git -C "%DEST%" pull --ff-only
) else (
  git clone https://github.com/0xCodez/astra-3d-studio "%DEST%"
)
if errorlevel 1 (
  echo Download non riuscito.
) else (
  echo Fatto: %DEST%
)
pause
