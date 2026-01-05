#!/bin/bash

echo "🚀 Starting AI Investment Platform Setup..."

# Backend Setup
echo "🔧 Setting up Backend..."
cd backend
# Check if venv exists, else create
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi
source venv/bin/activate
pip install -r requirements.txt &> /dev/null
echo "✅ Backend Dependencies Installed"

# Run Backend in background
echo "☕ Starting Backend Server..."
python run.py &
BACKEND_PID=$!
cd ..

# Frontend Setup
echo "🎨 Setting up Frontend..."
cd frontend
npm install &> /dev/null
echo "✅ Frontend Dependencies Installed"

# Run Frontend
echo "✨ Starting Frontend..."
echo "👉 Open http://localhost:5173 in your browser"
npm run dev

# Cleanup on exit
trap "kill $BACKEND_PID" EXIT
