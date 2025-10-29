#!/bin/bash

echo "🚀 LTV Analytics Platform - Main App Launcher"
echo "=============================================="

# Kill any existing Python processes
pkill -f python3 2>/dev/null
sleep 2

echo "📊 Starting main application with full functionality..."
cd "/Users/srinivasanramanujam/Documents/Dotdash/LTV"

# Start the main app
nohup python3 app.py > main_app.log 2>&1 &
MAIN_PID=$!

echo "🔄 Waiting for app to start..."
sleep 5

# Test if it's running
if curl -s http://localhost:8080 > /dev/null; then
    echo "✅ Main LTV Analytics Platform is RUNNING!"
    echo "🌐 Dashboard: http://localhost:8080"
    echo "📊 Upload Page: http://localhost:8080/upload"
    echo ""
    echo "🚀 Advanced Features Available:"
    echo "   • Interactive dashboard with real-time data"
    echo "   • File upload with validation"
    echo "   • Vendor metrics and LTV analysis"
    echo "   • Machine learning forecasting"
    echo "   • Portfolio optimization"
    echo "   • Risk analysis"
    echo "   • Executive insights"
    echo ""
    echo "📈 Advanced API Endpoints:"
    echo "   • /api/vendor-metrics - Vendor performance data"
    echo "   • /api/forecasts - ML-based forecasting"
    echo "   • /api/ltv-analysis - Lifetime value analysis"
    echo "   • /api/portfolio-analysis - Portfolio optimization"
    echo "   • /api/risk-analysis - Risk assessment"
    echo "   • /api/executive-insights - Executive dashboard"
    echo ""
    echo "🎯 Main application with FULL FUNCTIONALITY is ready!"
else
    echo "❌ Failed to start main application"
    echo "📋 Checking logs..."
    tail -10 main_app.log 2>/dev/null || echo "No logs available"
fi

echo "=============================================="
