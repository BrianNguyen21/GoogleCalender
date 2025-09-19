@echo off
echo Starting Google Calendar Backend Server (Refactored)...
cd /d "C:\Users\TobinH\Desktop\GoogleCalender\backend"
call venv\Scripts\activate
echo ✅ Virtual environment activated
echo 🚀 Starting Flask server...
python app.py
pause
