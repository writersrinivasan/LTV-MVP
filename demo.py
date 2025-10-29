#!/usr/bin/env python3
"""
Demo script to showcase the LTV MVP functionality
Run this script to see all components working together
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_processor import DataProcessor
from forecaster import LTVForecaster
from ltv_calculator import AdvancedLTVCalculator
import pandas as pd
import numpy as np
from datetime import datetime

def generate_demo_data():
    """Generate realistic demo data for 5 vendors over 24 months"""
    print("🔄 Generating demo data...")
    
    np.random.seed(42)
    vendors = [
        'HealthyLiving Magazine',
        'TechTrends Quarterly', 
        'Home & Garden Weekly',
        'Business Insights Monthly',
        'Travel & Adventure'
    ]
    
    # Generate 24 months of data
    dates = pd.date_range('2023-01-01', '2024-12-31', freq='M')
    
    data = []
    for i, vendor in enumerate(vendors):
        # Each vendor has different characteristics
        base_revenue = np.random.uniform(80000, 250000)
        base_margin = np.random.uniform(0.15, 0.35)
        growth_rate = np.random.uniform(-0.02, 0.04)  # Monthly growth
        seasonality_strength = np.random.uniform(0.05, 0.20)
        
        for j, date in enumerate(dates):
            # Add realistic patterns
            trend = (1 + growth_rate) ** j
            seasonality = 1 + seasonality_strength * np.sin(2 * np.pi * j / 12)
            noise = np.random.normal(1, 0.1)
            
            # Special events (holiday boosts, etc.)
            event_boost = 1.0
            if date.month in [11, 12]:  # Holiday season
                event_boost = 1.2
            elif date.month in [6, 7, 8]:  # Summer
                event_boost = 1.1 if 'Travel' in vendor else 0.9
            
            revenue = base_revenue * trend * seasonality * noise * event_boost
            margin = base_margin * np.random.uniform(0.8, 1.2)
            profit = revenue * margin
            cost = revenue - profit
            units = np.random.randint(800, 4000)
            
            data.append({
                'vendor': vendor,
                'month': date,
                'revenue': max(0, revenue),
                'cost': max(0, cost),
                'profit': max(0, profit),
                'units_sold': units
            })
    
    return pd.DataFrame(data)

def run_complete_demo():
    """Run complete LTV analysis pipeline"""
    print("🚀 Starting LTV MVP Demo")
    print("=" * 50)
    
    # Step 1: Generate and process data
    df = generate_demo_data()
    print(f"✅ Generated {len(df)} records for {df['vendor'].nunique()} vendors")
    
    # Step 2: Data validation and cleaning
    print("\n📊 Running data validation...")
    processor = DataProcessor()
    cleaned_df = processor.validate_and_clean_data(df)
    validation_report = processor.generate_validation_report()
    print(validation_report)
    
    # Step 3: Generate data dictionary
    data_dict = processor.create_data_dictionary(cleaned_df)
    print(f"✅ Created data dictionary with {len(data_dict['variables'])} variables")
    
    # Step 4: Advanced forecasting
    print("\n🔮 Generating forecasts...")
    forecaster = LTVForecaster()
    forecasts = forecaster.forecast_all_vendors(cleaned_df, method='ensemble', periods=12)
    forecasts_with_ci = forecaster.calculate_forecast_confidence_intervals(forecasts)
    forecast_report = forecaster.generate_forecast_report(forecasts)
    print(forecast_report)
    
    # Step 5: Advanced LTV calculations
    print("\n💰 Calculating LTV using multiple methodologies...")
    ltv_calculator = AdvancedLTVCalculator()
    vendor_results = ltv_calculator.calculate_all_methodologies(cleaned_df, forecasts)
    recommendations = ltv_calculator.recommend_best_methodology(vendor_results)
    ltv_report = ltv_calculator.generate_ltv_comparison_report(vendor_results, recommendations)
    print(ltv_report)
    
    # Step 6: Summary insights
    print("\n📈 EXECUTIVE SUMMARY")
    print("=" * 30)
    
    total_current_revenue = cleaned_df['revenue'].sum()
    total_vendors = cleaned_df['vendor'].nunique()
    avg_forecast_accuracy = np.mean([
        v['revenue']['accuracy']['accuracy_score'] for v in forecasts.values()
    ])
    
    # Top LTV vendors
    top_vendors = sorted(
        [(vendor, rec['ltv_value']) for vendor, rec in recommendations.items()],
        key=lambda x: x[1], reverse=True
    )
    
    print(f"📊 Total Historical Revenue: ${total_current_revenue:,.0f}")
    print(f"👥 Vendors Analyzed: {total_vendors}")
    print(f"🎯 Average Forecast Accuracy: {avg_forecast_accuracy:.1f}%")
    print(f"🏆 Top LTV Vendor: {top_vendors[0][0]} (${top_vendors[0][1]:,.0f})")
    
    print("\n🎉 MVP Demo Complete!")
    print("Ready for web dashboard at http://localhost:5000")
    
    return {
        'data': cleaned_df,
        'forecasts': forecasts_with_ci,
        'ltv_results': vendor_results,
        'recommendations': recommendations,
        'summary': {
            'total_revenue': total_current_revenue,
            'vendor_count': total_vendors,
            'forecast_accuracy': avg_forecast_accuracy,
            'top_vendor': top_vendors[0]
        }
    }

if __name__ == "__main__":
    # Run the complete demo
    results = run_complete_demo()
    
    print("\n" + "=" * 50)
    print("🌐 To see the web dashboard:")
    print("1. Run: python app.py")
    print("2. Open: http://localhost:5000")
    print("3. Explore the interactive LTV analytics!")
    print("=" * 50)
