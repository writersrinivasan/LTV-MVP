#!/usr/bin/env python3
"""
Simple launcher for the LTV MVP
This script demonstrates the depth of product features
"""

import subprocess
import sys
import time
import webbrowser
from threading import Timer

def show_product_features():
    """Display the comprehensive feature set"""
    print("🎯 ENTERPRISE LTV ANALYTICS PLATFORM")
    print("=" * 60)
    print("📊 CORE ANALYTICS FEATURES:")
    print("   ✅ Multi-methodology LTV Calculations")
    print("      • Historical Revenue Analysis")
    print("      • Discounted Cash Flow (DCF) Models") 
    print("      • Cohort-based Analysis")
    print("      • Predictive ML Models")
    print()
    print("🔮 ADVANCED FORECASTING:")
    print("   ✅ Machine Learning Predictions")
    print("   ✅ Confidence Intervals & Risk Assessment")
    print("   ✅ Seasonal Decomposition")
    print("   ✅ Ensemble Model Approaches")
    print()
    print("📈 PORTFOLIO OPTIMIZATION:")
    print("   ✅ Risk-Return Analysis")
    print("   ✅ Efficient Frontier Modeling")
    print("   ✅ Diversification Metrics")
    print("   ✅ Value-at-Risk (VaR) Calculations")
    print()
    print("🎛️ INTERACTIVE DASHBOARD:")
    print("   ✅ Executive Overview with KPIs")
    print("   ✅ Deep LTV Analysis Tools")
    print("   ✅ Predictive Analytics Visualization")
    print("   ✅ Portfolio Performance Matrix")
    print("   ✅ Risk Assessment Dashboard")
    print("   ✅ Methodology Comparison Views")
    print()
    print("🔧 ENTERPRISE CAPABILITIES:")
    print("   ✅ Data Validation & Quality Checks")
    print("   ✅ Automated Reporting")
    print("   ✅ Export Functionality")
    print("   ✅ Real-time Updates")
    print("   ✅ Scalable Architecture")
    print("=" * 60)

def open_browser_delayed():
    """Open browser after app starts"""
    time.sleep(3)
    try:
        webbrowser.open('http://localhost:8080')
        print("🌐 Opening dashboard in your default browser...")
    except:
        print("📱 Manual access: http://localhost:8080")

def main():
    show_product_features()
    
    print("\n🚀 STARTING APPLICATION...")
    print("-" * 40)
    
    try:
        # Schedule browser opening
        Timer(3.0, open_browser_delayed).start()
        
        # Start the Flask application
        subprocess.run([sys.executable, 'app.py'], check=True)
        
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
        print("Thank you for exploring the LTV Analytics Platform!")
    except FileNotFoundError:
        print("❌ Error: app.py not found!")
        print("Make sure you're in the correct directory.")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("Check that all dependencies are installed.")

if __name__ == "__main__":
    main()
