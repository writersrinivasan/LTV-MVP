#!/usr/bin/env python3
"""
LTV Application Launcher
Simple script to start the Vendor LTV application with proper error handling
"""

import os
import sys
import subprocess
import time

def start_ltv_app():
    """Start the LTV Flask application"""
    print("🚀 LTV Application Launcher")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not os.path.exists('app.py'):
        print("❌ app.py not found. Please run this from the LTV directory.")
        return False
    
    # Check if virtual environment exists
    if not os.path.exists('.venv/bin/python'):
        print("❌ Virtual environment not found. Please run: python -m venv .venv")
        return False
    
    print("✅ Environment check passed")
    print("🌐 Starting Flask application...")
    print("📊 Dashboard will be available at: http://localhost:8080")
    print("⏹️  Press Ctrl+C to stop the server")
    print("=" * 40)
    
    try:
        # Start the Flask application
        process = subprocess.Popen([
            './.venv/bin/python', 'app.py'
        ], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        
        # Give it a moment to start
        time.sleep(2)
        
        # Check if process is still running
        if process.poll() is None:
            print("✅ Application started successfully!")
            print("🌐 Open http://localhost:8080 in your browser")
            
            # Wait for the process to complete or be interrupted
            try:
                process.wait()
            except KeyboardInterrupt:
                print("\n⏹️  Shutting down application...")
                process.terminate()
                process.wait()
                print("✅ Application stopped.")
        else:
            print("❌ Application failed to start.")
            output, _ = process.communicate()
            print("Error output:")
            print(output)
            return False
            
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = start_ltv_app()
    sys.exit(0 if success else 1)
