#!/bin/bash

# Google Calendar Integration Setup Script
# This script helps set up both backend and frontend components

echo "🚀 Google Calendar Integration Setup"
echo "===================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 16+ first."
    exit 1
fi

# Check if npm is installed
if ! command -v npm &> /dev/null; then
    echo "❌ npm is not installed. Please install npm first."
    exit 1
fi

echo "✅ Prerequisites check passed"

# Backend setup
echo ""
echo "📦 Setting up Backend (Python Flask)..."
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Check for credentials.json
if [ ! -f "credentials.json" ]; then
    echo "⚠️  WARNING: credentials.json not found!"
    echo "   Please download it from Google Cloud Console and place it in the backend/ directory."
    echo "   See README.md for detailed instructions."
fi

cd ..

# Frontend setup
echo ""
echo "🎨 Setting up Frontend (React Native for Web)..."
cd frontend

# Install Node.js dependencies
echo "Installing Node.js dependencies..."
npm install

cd ..

echo ""
echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Place your credentials.json file in the backend/ directory"
echo "2. Start the backend server:"
echo "   cd backend && source venv/bin/activate && python app.py"
echo "3. In a new terminal, start the frontend:"
echo "   cd frontend && npm start"
echo "4. Open http://localhost:3000 in your browser"
echo ""
echo "📖 For detailed instructions, see README.md"
