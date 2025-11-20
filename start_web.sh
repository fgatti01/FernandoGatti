#!/bin/bash

# Startup script for VectorBT Pro Agent System Web Interface

echo "================================================"
echo "VectorBT Pro Agent System - Web Interface"
echo "================================================"
echo ""

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "❌ Error: .env file not found"
    echo "   Please create .env file with your ANTHROPIC_API_KEY"
    echo "   You can copy from .env.example: cp .env.example .env"
    exit 1
fi

# Check if ANTHROPIC_API_KEY is set
if ! grep -q "ANTHROPIC_API_KEY=" .env || grep -q "your_api_key_here" .env; then
    echo "❌ Error: ANTHROPIC_API_KEY not set in .env file"
    echo "   Please add your Anthropic API key to the .env file"
    exit 1
fi

echo "✓ Environment configured"
echo ""

# Start backend
echo "Starting FastAPI backend on port 8000..."
cd backend
python main.py &
BACKEND_PID=$!
cd ..

# Wait for backend to start
echo "Waiting for backend to initialize..."
sleep 3

# Check if backend is running
if ! curl -s http://localhost:8000/ > /dev/null 2>&1; then
    echo "❌ Error: Backend failed to start"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

echo "✓ Backend running on http://localhost:8000"
echo ""

# Start frontend
echo "Starting Next.js frontend on port 3000..."
cd frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "Installing frontend dependencies..."
    npm install
fi

# Check if .env.local exists
if [ ! -f ".env.local" ]; then
    echo "Creating .env.local..."
    cp .env.local.example .env.local
fi

npm run dev &
FRONTEND_PID=$!
cd ..

echo ""
echo "================================================"
echo "✓ Services started successfully!"
echo "================================================"
echo ""
echo "Backend:  http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo "Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Handle shutdown
trap "echo ''; echo 'Shutting down services...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit 0" INT TERM

# Wait for processes
wait
