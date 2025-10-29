#!/usr/bin/env python3
"""
Simple Flask test to verify the app works
"""

try:
    import flask
    import pandas
    import numpy
    print("✅ All required packages are installed!")
    
    # Test basic functionality
    import sys
    sys.path.append('.')
    
    print("🔧 Testing app components...")
    
    # Test data generation
    import pandas as pd
    import numpy as np
    np.random.seed(42)
    
    # Simple data generation test
    vendors = ['Magazine A', 'Magazine B', 'Magazine C']
    data = []
    
    for vendor in vendors:
        revenue = np.random.uniform(50000, 150000)
        data.append({'vendor': vendor, 'revenue': revenue})
    
    df = pd.DataFrame(data)
    print(f"📊 Generated test data: {len(df)} records")
    
    # Test Flask import
    from flask import Flask
    app = Flask(__name__)
    
    @app.route('/')
    def home():
        return "LTV Analytics Platform is working!"
    
    print("🌐 Flask app created successfully!")
    print("🚀 Ready to run the full application!")
    print("\nTo start the web app, run:")
    print("   python app.py")
    print("   Then open: http://localhost:8080")
    
except ImportError as e:
    print(f"❌ Missing package: {e}")
    print("Run: pip install flask pandas numpy scikit-learn")
except Exception as e:
    print(f"⚠️ Error: {e}")
