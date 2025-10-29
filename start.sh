#!/bin/bash

# LTV MVP Quick Start Script
# Automates the setup and launch of the Vendor LTV Analysis MVP

echo "🚀 Vendor LTV MVP Quick Start"
echo "=============================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed. Please install Python 3.8+ first."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Check if pip is available
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is required but not found. Please install pip."
    exit 1
fi

echo "✅ pip3 found"

# Install requirements
echo ""
echo "📦 Installing required packages..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install requirements. Please check error messages above."
    exit 1
fi

echo "✅ All packages installed successfully"

# Run demo to validate setup
echo ""
echo "🧪 Running system validation..."
python3 demo.py > demo_output.log 2>&1

if [ $? -eq 0 ]; then
    echo "✅ System validation passed"
else
    echo "⚠️  System validation had issues. Check demo_output.log for details."
fi

# Start the Flask application
echo ""
echo "🌐 Starting LTV Dashboard..."
echo "📊 Dashboard will be available at: http://localhost:5000"
echo "⏹️  Press Ctrl+C to stop the server"
echo ""
echo "🎯 Loading sample data and starting web server..."

# Run Flask app
python3 app.py
