#!/usr/bin/env python3
"""
Simple test to run Flask app
"""

try:
    print("🔧 Testing Flask app startup...")
    
    # Test imports
    from flask import Flask
    import pandas as pd
    import numpy as np
    print("✅ All imports successful")
    
    # Create simple app
    app = Flask(__name__)
    
    @app.route('/')
    def home():
        return '''
        <h1>🎯 LTV Analytics Platform</h1>
        <p>✅ Flask app is working!</p>
        <p><a href="/upload">Upload Data</a></p>
        <p><a href="/api/dashboard-summary">API Test</a></p>
        '''
    
    @app.route('/api/dashboard-summary')
    def api_test():
        return {"status": "working", "message": "API is functional"}
    
    print("🚀 Starting simple Flask app on port 8080...")
    app.run(host='0.0.0.0', port=8080, debug=True)
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
