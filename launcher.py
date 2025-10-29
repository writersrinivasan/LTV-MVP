#!/usr/bin/env python3
import subprocess
import sys
import time
import requests

def start_app():
    print("🚀 Starting LTV Analytics Platform...")
    
    # Start the app in a subprocess
    process = subprocess.Popen([
        sys.executable, 'simple_app.py'
    ], cwd='/Users/srinivasanramanujam/Documents/Dotdash/LTV')
    
    print(f"📊 App started with PID: {process.pid}")
    
    # Wait a bit for startup
    time.sleep(3)
    
    # Test if it's running
    try:
        response = requests.get('http://localhost:8081')
        if response.status_code == 200:
            print("✅ App is running successfully!")
            print("🌐 Dashboard: http://localhost:8081")
            print("📊 Upload Page: http://localhost:8081/upload")
        else:
            print(f"❌ App responded with status: {response.status_code}")
    except Exception as e:
        print(f"❌ Error connecting to app: {e}")
    
    return process

if __name__ == '__main__':
    process = start_app()
    
    # Keep the script running
    try:
        process.wait()
    except KeyboardInterrupt:
        print("\n🛑 Stopping app...")
        process.terminate()
        process.wait()
        print("✅ App stopped.")
