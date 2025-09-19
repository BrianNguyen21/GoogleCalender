@echo off
echo 🚀 Google Calendar Integration Setup
echo ====================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8+ first.
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed. Please install Node.js 16+ first.
    pause
    exit /b 1
)

REM Check if npm is installed
npm --version >nul 2>&1
if errorlevel 1 (
    echo ❌ npm is not installed. Please install npm first.
    pause
    exit /b 1
)

echo ✅ Prerequisites check passed

REM Backend setup
echo.
echo 📦 Setting up Backend (Python Flask)...
cd backend

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating Python virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install Python dependencies
echo Installing Python dependencies...
pip install -r requirements.txt

REM Check for credentials.json
if not exist "credentials.json" (
    echo ⚠️  WARNING: credentials.json not found!
    echo    Please download it from Google Cloud Console and place it in the backend\ directory.
    echo    See README.md for detailed instructions.
)

cd ..

REM Frontend setup
echo.
echo 🎨 Setting up Frontend (React Native for Web)...
cd frontend

REM Install Node.js dependencies
echo Installing Node.js dependencies...
npm install

cd ..

echo.
echo ✅ Setup complete!
echo.
echo 📋 Next steps:
echo 1. Place your credentials.json file in the backend\ directory
echo 2. Start the backend server:
echo    cd backend && venv\Scripts\activate && python app.py
echo 3. In a new terminal, start the frontend:
echo    cd frontend && npm start
echo 4. Open http://localhost:3000 in your browser
echo.
echo 📖 For detailed instructions, see README.md
pause
