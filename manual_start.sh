#!/bin/bash

echo "🚀 Manual Main App Startup"
echo "=========================="

# Kill any existing processes
pkill -f python3 2>/dev/null
sleep 2

echo "📊 Starting main LTV Analytics Platform..."

# Try to start the main app
python3 app.py > startup.log 2>&1 &
MAIN_PID=$!

echo "⏱️  Waiting for startup (PID: $MAIN_PID)..."
sleep 5

# Check if it's running
if curl -s http://localhost:8080 >/dev/null 2>&1; then
    echo "✅ MAIN APP IS RUNNING!"
    echo "🌐 Dashboard: http://localhost:8080"
    echo "📊 Upload: http://localhost:8080/upload"
    echo ""
    echo "🚀 Full functionality available:"
    echo "   • Interactive dashboard"
    echo "   • File upload (fixed)"
    echo "   • ML forecasting"
    echo "   • LTV analysis"
    echo "   • Portfolio optimization"
    echo "   • Risk analysis"
    echo "   • Executive insights"
    echo ""
    echo "📈 Advanced API endpoints:"
    echo "   • /api/forecasts"
    echo "   • /api/ltv-analysis"
    echo "   • /api/portfolio-analysis"
    echo "   • /api/risk-analysis"
    echo "   • /api/executive-insights"
else
    echo "❌ Main app failed to start"
    echo "📋 Checking startup log..."
    cat startup.log 2>/dev/null || echo "No log available"
    
    echo ""
    echo "🔄 Trying fixed app as fallback..."
    python3 fixed_app.py > fixed_startup.log 2>&1 &
    sleep 3
    
    if curl -s http://localhost:8080 >/dev/null 2>&1; then
        echo "✅ FIXED APP IS RUNNING!"
        echo "🌐 Dashboard: http://localhost:8080"
        echo "📊 Upload: http://localhost:8080/upload (with fixes)"
    else
        echo "❌ Both apps failed to start"
    fi
fi

echo "=========================="
