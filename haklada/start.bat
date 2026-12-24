@echo off
chcp 65001 >nul
title Haklada - do not close this window
cd /d "%~dp0"
if not exist models mkdir models
set MODEL=
for %%f in (models\*.bin) do set MODEL=%%f
if not "%MODEL%"=="" goto run
echo.
echo The speech model is not here yet. Downloading it now, one time only (about 1.6 GB).
echo This needs internet now. After that the program works without internet.
echo.
curl -L --fail --ssl-no-revoke -o models\model.part "https://huggingface.co/ivrit-ai/whisper-large-v3-turbo-ggml/resolve/main/ggml-model.bin"
if errorlevel 1 (
  del models\model.part 2>nul
  echo.
  echo The download failed. Check the internet connection and run start.bat again.
  echo.
  echo Or download the file in the browser from this address,
  echo and put it inside the "models" folder:
  echo https://huggingface.co/ivrit-ai/whisper-large-v3-turbo-ggml/resolve/main/ggml-model.bin
  pause
  exit /b 1
)
ren models\model.part model.bin
set MODEL=models\model.bin
:run
echo.
echo Starting the speech engine with %MODEL% ...
echo Keep this window open while you work. Close it when you finish.
start "" /b cmd /c "timeout /t 8 >nul & start http://127.0.0.1:8178/haklada.html"
engine\whisper-server.exe -m "%MODEL%" --host 127.0.0.1 --port 8178 --public public -l he -t 6 --no-timestamps
pause
