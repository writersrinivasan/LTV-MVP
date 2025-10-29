#!/bin/bash

# Quick Launch Script for LTV Application
# This script starts the Vendor LTV application on the correct port

echo "🚀 LTV Application Quick Launch"
echo "==============================="

# Check if we're in the right directory
if [ ! -f "app.py" ]; then
    echo "❌ Error: app.py not found. Please run this script from the LTV directory."
    exit 1
fi

# Check if virtual environment exists
if [ ! -f ".venv/bin/python" ]; then
    echo "❌ Error: Virtual environment not found."
    echo "Please run: python3 -m venv .venv && ./.venv/bin/pip install -r requirements.txt"
    exit 1
fi

echo "✅ Environment check passed"
echo "🌐 Starting application on port 8080..."
echo "📊 Dashboard URL: http://localhost:8080"
echo "⏹️  Press Ctrl+C to stop"
echo "==============================="
echo ""

# Start the application
./.venv/bin/python app.py
