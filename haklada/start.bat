@echo off
chcp 65001 >nul
title Haklada - do not close this window
cd /d "%~dp0"
set MODEL=
for %%f in (models\*.bin) do set MODEL=%%f
if "%MODEL%"=="" (
  echo No model file was found in the "models" folder.
  pause
  exit /b 1
)
echo Starting the speech engine with %MODEL% ...
echo Keep this window open while you work. Close it when you finish.
start "" /b cmd /c "timeout /t 6 >nul & start http://127.0.0.1:8178/haklada.html"
engine\whisper-server.exe -m "%MODEL%" --host 127.0.0.1 --port 8178 --public public -l he -t 6 --no-timestamps
pause
