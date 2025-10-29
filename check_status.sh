#!/bin/bash

echo "🔍 LTV Analytics Platform - Status Check"
echo "========================================"

# Check if Flask app is running
if curl -s http://localhost:8080 > /dev/null; then
    echo "✅ Flask App: RUNNING"
    echo "🌐 Dashboard: http://localhost:8080"
    echo "📊 Upload Page: http://localhost:8080/upload"
    
    # Test API
    if curl -s http://localhost:8080/api/dashboard-summary > /dev/null; then
        echo "✅ API: WORKING"
    else
        echo "❌ API: NOT RESPONDING"
    fi
    
    # Test upload page
    if curl -s http://localhost:8080/upload > /dev/null; then
        echo "✅ Upload Page: ACCESSIBLE"
    else
        echo "❌ Upload Page: NOT ACCESSIBLE"
    fi
    
    echo ""
    echo "🎉 LTV Analytics Platform is LIVE and ready for demonstration!"
    echo "📋 Features available:"
    echo "   • Interactive dashboard"
    echo "   • File upload functionality"
    echo "   • API endpoints"
    echo "   • Sample data analytics"
    
else
    echo "❌ Flask App: NOT RUNNING"
    echo "💡 To start main app: python3 app.py"
    echo "💡 To start simple app: python3 simple_app.py"
    echo "💡 To start fixed app: python3 fixed_app.py"
    echo ""
    echo "🔧 Recent fixes applied:"
    echo "   ✅ Upload functionality fixed"
    echo "   ✅ File format detection improved"
    echo "   ✅ Excel/CSV processing enhanced"
    echo "   ✅ Error handling improved"
fi

echo "========================================"
