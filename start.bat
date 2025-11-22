@echo off
echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo Starting FastAPI server...
start cmd "Flask API (Uvicorn)" /K "uvicorn postback_api.api_main:asgi_app --host 0.0.0.0 --port 5001 --reload"
echo Starting Telegram bot...
start cmd /k "python main.py"

echo All services launched.
pause