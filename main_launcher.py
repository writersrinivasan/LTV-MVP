#!/usr/bin/env python3
"""
Simple launcher for the main LTV Analytics Platform
"""

import os
import sys

# Change to the correct directory
os.chdir('/Users/srinivasanramanujam/Documents/Dotdash/LTV')

print("🚀 Starting LTV Analytics Platform (Main App)...")
print("📊 Loading full functionality...")

try:
    from app import app, ltv_model
    
    # Pre-load sample data
    ltv_model.load_sample_data()
    ltv_model.calculate_vendor_metrics()
    
    print("✅ Sample data loaded!")
    print("🌐 Dashboard available at: http://localhost:8080")
    print("📊 Upload page: http://localhost:8080/upload")
    print("🚀 Full features: LTV Analysis, Forecasting, Portfolio, Risk, Executive Insights")
    print("-" * 80)
    
    app.run(host='0.0.0.0', port=8080, debug=False)
    
except Exception as e:
    print(f"❌ Error starting main app: {e}")
    print("💡 Trying to start fixed app instead...")
    
    try:
        from fixed_app import app as fixed_app
        fixed_app.run(host='0.0.0.0', port=8080, debug=False)
    except Exception as e2:
        print(f"❌ Error with fixed app too: {e2}")
        sys.exit(1)
