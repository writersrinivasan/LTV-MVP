#!/usr/bin/env python3
"""
Quick start script for LTV MVP
This will install dependencies and launch the application
"""

import subprocess
import sys
import os

def install_dependencies():
    """Install required packages"""
    print("🔧 Installing dependencies...")
    
    packages = [
        'Flask==2.3.3',
        'pandas==2.0.3', 
        'numpy==1.24.3',
        'scikit-learn==1.3.0',
        'Werkzeug==2.3.7',
        'statsmodels==0.14.0',
        'openpyxl==3.1.2',
        'requests'
    ]
    
    for package in packages:
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package], 
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"✅ Installed {package.split('==')[0]}")
        except:
            print(f"⚠️  Could not install {package.split('==')[0]} - continuing...")

def run_demo():
    """Run the LTV demo to show features"""
    print("\n🚀 Running LTV Demo...")
    print("=" * 50)
    
    try:
        # Import after installing dependencies
        sys.path.append(os.path.dirname(os.path.abspath(__file__)))
        
        from data_processor import DataProcessor
        from forecaster import LTVForecaster  
        from ltv_calculator import AdvancedLTVCalculator
        import pandas as pd
        import numpy as np
        
        # Generate sample data
        print("📊 Generating sample vendor data...")
        np.random.seed(42)
        
        vendors = [
            'HealthyLiving Magazine',
            'TechTrends Quarterly', 
            'Home & Garden Weekly',
            'Business Insights Monthly',
            'Travel & Adventure'
        ]
        
        dates = pd.date_range('2023-01-01', '2024-12-31', freq='M')
        data = []
        
        for vendor in vendors:
            base_revenue = np.random.uniform(80000, 250000)
            base_margin = np.random.uniform(0.15, 0.35)
            growth_rate = np.random.uniform(-0.02, 0.04)
            
            for j, date in enumerate(dates):
                trend = (1 + growth_rate) ** j
                seasonality = 1 + 0.1 * np.sin(2 * np.pi * j / 12)
                noise = np.random.normal(1, 0.1)
                
                revenue = base_revenue * trend * seasonality * noise
                margin = base_margin * np.random.uniform(0.8, 1.2)
                profit = revenue * margin
                
                data.append({
                    'vendor': vendor,
                    'month': date,
                    'revenue': max(0, revenue),
                    'cost': max(0, revenue - profit),
                    'profit': max(0, profit),
                    'units_sold': np.random.randint(800, 4000)
                })
        
        df = pd.DataFrame(data)
        print(f"✅ Generated {len(df)} records for {df['vendor'].nunique()} vendors")
        
        # Quick analytics showcase
        print("\n📈 ANALYTICS SHOWCASE")
        print("-" * 30)
        
        total_revenue = df['revenue'].sum()
        total_profit = df['profit'].sum()
        avg_margin = (total_profit / total_revenue) * 100
        
        print(f"💰 Total Revenue: ${total_revenue:,.0f}")
        print(f"💵 Total Profit: ${total_profit:,.0f}")
        print(f"📊 Average Margin: {avg_margin:.1f}%")
        
        # Top vendors
        vendor_totals = df.groupby('vendor')['revenue'].sum().sort_values(ascending=False)
        print(f"\n🏆 Top Revenue Vendors:")
        for i, (vendor, revenue) in enumerate(vendor_totals.head(3).items(), 1):
            print(f"   {i}. {vendor}: ${revenue:,.0f}")
        
        print("\n✨ Advanced Features Available:")
        print("   • Multiple LTV Calculation Methods (Historical, DCF, Cohort, Predictive)")
        print("   • Machine Learning Forecasting with Confidence Intervals") 
        print("   • Portfolio Risk Analysis & Optimization")
        print("   • Executive Dashboard with Advanced Visualizations")
        print("   • Real-time Data Processing & Validation")
        
        return True
        
    except Exception as e:
        print(f"⚠️  Demo error: {str(e)}")
        return False

def start_web_app():
    """Start the Flask web application"""
    print("\n🌐 Starting Web Application...")
    
    try:
        # Check if app.py exists
        if not os.path.exists('app.py'):
            print("❌ app.py not found!")
            return False
            
        print("🚀 Launching Flask app on http://localhost:8080")
        print("   Press Ctrl+C to stop the server")
        print("   Open your browser to see the dashboard!")
        print("-" * 50)
        
        # Start the Flask app
        subprocess.run([sys.executable, 'app.py'], check=True)
        
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting app: {str(e)}")
        return False
    
    return True

if __name__ == "__main__":
    print("🎯 LTV MVP Quick Start")
    print("=" * 50)
    
    # Step 1: Install dependencies
    install_dependencies()
    
    # Step 2: Run demo to show capabilities
    demo_success = run_demo()
    
    if demo_success:
        print("\n" + "=" * 50)
        input("Press Enter to start the web dashboard...")
        
        # Step 3: Start web application
        start_web_app()
    else:
        print("❌ Demo failed - check your Python environment")
