import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def create_sample_excel():
    """Create a sample Excel file for upload demonstration"""
    np.random.seed(42)
    
    vendors = [
        'HealthyLiving Magazine',
        'TechTrends Quarterly', 
        'Home & Garden Weekly',
        'Business Insights Monthly',
        'Travel & Adventure',
        'Fitness Focus Weekly'
    ]
    
    # Generate 18 months of data
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=30*i) for i in range(18)]
    
    data = []
    for vendor in vendors:
        base_revenue = np.random.uniform(75000, 220000)
        base_margin = np.random.uniform(0.18, 0.32)
        growth_rate = np.random.uniform(-0.015, 0.025)  # Monthly growth
        seasonality_strength = np.random.uniform(0.08, 0.15)
        
        for j, date in enumerate(dates):
            # Add realistic patterns
            trend = (1 + growth_rate) ** j
            seasonality = 1 + seasonality_strength * np.sin(2 * np.pi * j / 12)
            noise = np.random.normal(1, 0.08)
            
            # Special seasonal events
            event_boost = 1.0
            if date.month in [11, 12]:  # Holiday season
                event_boost = 1.25
            elif date.month in [6, 7]:  # Summer
                event_boost = 1.15 if 'Travel' in vendor else 0.92
            elif date.month == 1:  # New Year
                event_boost = 1.1
            
            revenue = base_revenue * trend * seasonality * noise * event_boost
            margin = base_margin * np.random.uniform(0.85, 1.15)
            cost = revenue * (1 - margin)
            profit = revenue - cost
            units = int(revenue / np.random.uniform(45, 85))  # Variable price per unit
            
            data.append({
                'vendor': vendor,
                'month': date.strftime('%Y-%m-%d'),
                'revenue': round(max(0, revenue), 2),
                'cost': round(max(0, cost), 2),
                'profit': round(max(0, profit), 2),
                'units_sold': max(0, units),
                'category': 'Digital Magazine',
                'region': np.random.choice(['North America', 'Europe', 'Asia-Pacific'])
            })
    
    df = pd.DataFrame(data)
    
    # Save to Excel with formatting
    with pd.ExcelWriter('sample_vendor_data.xlsx', engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Vendor Data', index=False)
        
        # Get the workbook and worksheet
        workbook = writer.book
        worksheet = writer.sheets['Vendor Data']
        
        # Format headers
        for cell in worksheet[1]:
            cell.font = cell.font.copy(bold=True)
            cell.fill = cell.fill.copy(fgColor='D9E2F3')
    
    print("✅ Sample Excel file created: sample_vendor_data.xlsx")
    print(f"📊 Generated {len(data)} records for {len(vendors)} vendors")
    print(f"📅 Date range: {dates[0].strftime('%Y-%m-%d')} to {dates[-1].strftime('%Y-%m-%d')}")
    
    # Display summary
    summary = df.groupby('vendor').agg({
        'revenue': 'sum',
        'profit': 'sum'
    }).round(0)
    
    print("\n💰 VENDOR SUMMARY:")
    print(summary)
    
    return df

if __name__ == "__main__":
    create_sample_excel()
