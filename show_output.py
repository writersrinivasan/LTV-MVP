#!/usr/bin/env python3
"""
Simple test to show LTV analytics output
"""

import pandas as pd
import numpy as np
from datetime import datetime

def simple_ltv_demo():
    print("🚀 LTV Analytics Platform - Live Demo Output")
    print("=" * 60)
    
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
    
    # Generate performance data
    data = []
    for vendor in vendors:
        monthly_revenue = np.random.uniform(80000, 250000)
        profit_margin = np.random.uniform(0.15, 0.35)
        growth_rate = np.random.uniform(-2, 8)  # Annual %
        
        data.append({
            'vendor': vendor,
            'monthly_revenue': monthly_revenue,
            'annual_revenue': monthly_revenue * 12,
            'profit_margin': profit_margin * 100,
            'annual_profit': monthly_revenue * 12 * profit_margin,
            'growth_rate': growth_rate
        })
    
    df = pd.DataFrame(data)
    
    print("✅ Data Generated Successfully!")
    print(f"📈 Analyzing {len(vendors)} vendors")
    print()
    
    # Display results
    print("💰 VENDOR PERFORMANCE ANALYSIS")
    print("-" * 40)
    
    for _, vendor_data in df.iterrows():
        vendor = vendor_data['vendor']
        revenue = vendor_data['annual_revenue']
        profit = vendor_data['annual_profit']
        margin = vendor_data['profit_margin']
        growth = vendor_data['growth_rate']
        
        print(f"🏢 {vendor}")
        print(f"   Revenue: ${revenue:,.0f}")
        print(f"   Profit:  ${profit:,.0f} ({margin:.1f}% margin)")
        print(f"   Growth:  {growth:+.1f}% annually")
        print()
    
    # Calculate LTV using simple method
    print("🎯 LIFETIME VALUE CALCULATIONS")
    print("-" * 40)
    
    total_portfolio_revenue = df['annual_revenue'].sum()
    avg_margin = df['profit_margin'].mean()
    
    # Simple LTV calculation (3 year projection)
    ltv_results = []
    for _, vendor_data in df.iterrows():
        vendor = vendor_data['vendor']
        annual_profit = vendor_data['annual_profit']
        growth_rate = vendor_data['growth_rate'] / 100
        
        # 3-year LTV projection
        year1 = annual_profit
        year2 = annual_profit * (1 + growth_rate)
        year3 = annual_profit * (1 + growth_rate) ** 2
        
        ltv_3year = year1 + year2 + year3
        ltv_results.append({'vendor': vendor, 'ltv': ltv_3year})
        
        print(f"💎 {vendor}")
        print(f"   3-Year LTV: ${ltv_3year:,.0f}")
        print(f"   Year 1: ${year1:,.0f}")
        print(f"   Year 2: ${year2:,.0f}")
        print(f"   Year 3: ${year3:,.0f}")
        print()
    
    # Portfolio summary
    print("📊 PORTFOLIO SUMMARY")
    print("-" * 40)
    
    total_ltv = sum(result['ltv'] for result in ltv_results)
    top_vendor = max(ltv_results, key=lambda x: x['ltv'])
    
    print(f"🏆 Total Portfolio LTV: ${total_ltv:,.0f}")
    print(f"📈 Total Annual Revenue: ${total_portfolio_revenue:,.0f}")
    print(f"💰 Average Profit Margin: {avg_margin:.1f}%")
    print(f"🥇 Top LTV Vendor: {top_vendor['vendor']} (${top_vendor['ltv']:,.0f})")
    print()
    
    # Advanced insights
    print("🔍 STRATEGIC INSIGHTS")
    print("-" * 40)
    
    high_growth = [v for _, v in df.iterrows() if v['growth_rate'] > 5]
    high_margin = [v for _, v in df.iterrows() if v['profit_margin'] > 25]
    
    print(f"🚀 High Growth Vendors ({len(high_growth)}): ")
    for vendor in high_growth:
        print(f"   • {vendor['vendor']} (+{vendor['growth_rate']:.1f}%)")
    
    print(f"\n💎 High Margin Vendors ({len(high_margin)}):")
    for vendor in high_margin:
        print(f"   • {vendor['vendor']} ({vendor['profit_margin']:.1f}% margin)")
    
    print("\n🎯 RECOMMENDATIONS:")
    print("   ✅ Focus investment on high-growth, high-margin vendors")
    print("   ✅ Monitor vendors with declining growth rates")
    print("   ✅ Optimize portfolio allocation for maximum LTV")
    print("   ✅ Consider seasonal adjustments for Q4 performance")
    
    print("\n" + "=" * 60)
    print("🎉 LTV Analysis Complete!")
    print("🌐 Full interactive dashboard available at: http://localhost:8080")
    print("📊 Advanced features: ML forecasting, risk analysis, portfolio optimization")
    print("=" * 60)

if __name__ == "__main__":
    simple_ltv_demo()
