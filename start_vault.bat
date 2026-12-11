@echo off
cd /d "%~dp0"

echo Starting Juice Shop...
docker rm -f vault-juice >nul 2>&1
docker run -d --rm --name vault-juice -p 3000:3000 bkimminich/juice-shop

if errorlevel 1 (
    echo Docker start nahi hua. Docker Desktop open karein.
    pause
    exit /b 1
)

echo Juice Shop ready hone ka wait...
timeout /t 8 /nobreak >nul

start "" cmd /c "timeout /t 4 >nul & start http://127.0.0.1:5000"

echo Starting VAULT...
call uv run python app.py

echo Stopping Juice Shop...
docker stop vault-juice >nul 2>&1

pause