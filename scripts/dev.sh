#!/bin/bash
set -e

echo "🚀 Starting AR AI Designer in development mode..."

# Check if Python venv exists
if [ ! -d "api/venv" ]; then
    echo "📦 Creating Python virtual environment..."
    cd api
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    cd ..
fi

# Check if Node modules exist
if [ ! -d "web/node_modules" ]; then
    echo "📦 Installing Node dependencies..."
    cd web
    npm install
    cd ..
fi

# Check for .env files
if [ ! -f "api/.env" ]; then
    echo "⚠️  Warning: api/.env not found. Copying from .env.example..."
    cp api/.env.example api/.env
fi

if [ ! -f "web/.env.local" ]; then
    echo "⚠️  Warning: web/.env.local not found. Copying from .env.example..."
    cp web/.env.example web/.env.local
fi

# Start services in background
echo "🔧 Starting FastAPI backend..."
cd api
source venv/bin/activate
PYTHONPATH=$PWD/.. uvicorn api.app.main:app --reload --host 0.0.0.0 --port 8000 &
API_PID=$!
cd ..

echo "⚛️  Starting Next.js frontend..."
cd web
npm run dev &
WEB_PID=$!
cd ..

echo ""
echo "✅ Services started!"
echo "   API:      http://localhost:8000"
echo "   API docs: http://localhost:8000/docs"
echo "   Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop all services"

# Trap SIGINT and kill both processes
trap "echo '🛑 Stopping services...'; kill $API_PID $WEB_PID 2>/dev/null; exit" INT

# Wait for both processes
wait
