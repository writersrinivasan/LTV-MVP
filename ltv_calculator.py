#!/usr/bin/env python3
"""
Advanced LTV Calculator with multiple methodologies
Implements sophisticated LTV calculation approaches for vendor analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json

class AdvancedLTVCalculator:
    """
    Advanced Lifetime Value calculator with multiple methodologies
    """
    
    def __init__(self):
        self.ltv_results = {}
        self.methodology_comparison = {}
        
    def historical_average_ltv(self, df, vendor, projection_years=3):
        """
        Historical Average Method: Average historical profit × projected years
        Simple but effective for stable vendors
        """
        vendor_data = df[df['vendor'] == vendor]
        
        # Calculate historical averages
        avg_monthly_profit = vendor_data['profit'].mean()
        avg_monthly_revenue = vendor_data['revenue'].mean()
        std_profit = vendor_data['profit'].std()
        
        # Project forward
        annual_profit = avg_monthly_profit * 12
        projected_ltv = annual_profit * projection_years
        
        # Calculate confidence metrics
        coefficient_of_variation = (std_profit / avg_monthly_profit) if avg_monthly_profit > 0 else float('inf')
        stability_score = max(0, 100 - (coefficient_of_variation * 100))
        
        return {
            'ltv': projected_ltv,
            'method': 'historical_average',
            'annual_profit': annual_profit,
            'avg_monthly_profit': avg_monthly_profit,
            'stability_score': stability_score,
            'confidence': 'high' if stability_score > 70 else 'medium' if stability_score > 40 else 'low'
        }
    
    def dcf_ltv(self, forecasts, vendor, retention_rate=0.85, discount_rate=0.10, years=3):
        """
        Discounted Cash Flow Method: NPV of projected cash flows
        Most sophisticated approach considering time value of money
        """
        if vendor not in forecasts:
            return {'ltv': 0, 'method': 'dcf', 'error': 'No forecasts available'}
        
        profit_forecasts = forecasts[vendor]['profit']['forecasts']
        
        # Extend forecasts to desired years if needed
        months_needed = years * 12
        if len(profit_forecasts) < months_needed:
            # Simple trend extension
            avg_growth = np.mean(np.diff(profit_forecasts)) if len(profit_forecasts) > 1 else 0
            while len(profit_forecasts) < months_needed:
                next_value = profit_forecasts[-1] + avg_growth
                profit_forecasts.append(max(0, next_value))
        
        # Calculate DCF
        dcf_value = 0
        monthly_discount_rate = discount_rate / 12
        monthly_retention_rate = retention_rate ** (1/12)  # Convert annual to monthly
        
        for month in range(min(months_needed, len(profit_forecasts))):
            monthly_profit = profit_forecasts[month]
            
            # Apply retention and discounting
            retained_profit = monthly_profit * (monthly_retention_rate ** month)
            discounted_profit = retained_profit / ((1 + monthly_discount_rate) ** month)
            
            dcf_value += discounted_profit
        
        # Calculate terminal value (simplified)
        if len(profit_forecasts) >= 12:
            terminal_profit = np.mean(profit_forecasts[-12:])  # Average of last year
            terminal_value = (terminal_profit * monthly_retention_rate ** months_needed) / discount_rate
            terminal_pv = terminal_value / ((1 + discount_rate) ** years)
            dcf_value += terminal_pv
        
        return {
            'ltv': dcf_value,
            'method': 'dcf',
            'terminal_value': terminal_value if 'terminal_value' in locals() else 0,
            'retention_rate': retention_rate,
            'discount_rate': discount_rate,
            'projection_years': years
        }
    
    def cohort_ltv(self, df, vendor, cohort_period='quarterly'):
        """
        Cohort-based LTV: Analyze vendor performance by cohorts
        Useful for understanding seasonal patterns and lifecycle stages
        """
        vendor_data = df[df['vendor'] == vendor].copy()
        vendor_data['month'] = pd.to_datetime(vendor_data['month'])
        vendor_data = vendor_data.sort_values('month')
        
        # Create cohorts
        if cohort_period == 'quarterly':
            vendor_data['cohort'] = vendor_data['month'].dt.to_period('Q')
        elif cohort_period == 'yearly':
            vendor_data['cohort'] = vendor_data['month'].dt.to_period('Y')
        else:  # monthly
            vendor_data['cohort'] = vendor_data['month'].dt.to_period('M')
        
        # Calculate cohort metrics
        cohort_analysis = {}
        for cohort in vendor_data['cohort'].unique():
            cohort_data = vendor_data[vendor_data['cohort'] == cohort]
            
            cohort_analysis[str(cohort)] = {
                'total_profit': cohort_data['profit'].sum(),
                'avg_profit': cohort_data['profit'].mean(),
                'total_revenue': cohort_data['revenue'].sum(),
                'months_active': len(cohort_data),
                'profit_trend': 'increasing' if cohort_data['profit'].is_monotonic_increasing else 'mixed'
            }
        
        # Calculate weighted LTV based on cohort performance
        total_profit = sum([c['total_profit'] for c in cohort_analysis.values()])
        avg_cohort_months = np.mean([c['months_active'] for c in cohort_analysis.values()])
        
        # Project LTV based on best-performing cohorts
        cohort_profits = [c['total_profit'] for c in cohort_analysis.values()]
        if cohort_profits:
            top_quartile_profit = np.percentile(cohort_profits, 75)
            projected_ltv = top_quartile_profit * (36 / avg_cohort_months)  # Project to 3 years
        else:
            projected_ltv = 0
        
        return {
            'ltv': projected_ltv,
            'method': 'cohort',
            'cohort_analysis': cohort_analysis,
            'total_historical_profit': total_profit,
            'avg_cohort_duration': avg_cohort_months
        }
    
    def predictive_ltv(self, df, forecasts, vendor):
        """
        Predictive LTV: Machine learning enhanced approach
        Combines historical patterns with predictive modeling
        """
        vendor_data = df[df['vendor'] == vendor].copy()
        
        # Feature engineering
        vendor_data['month'] = pd.to_datetime(vendor_data['month'])
        vendor_data = vendor_data.sort_values('month')
        
        # Calculate trend metrics
        vendor_data['profit_ma3'] = vendor_data['profit'].rolling(3).mean()
        vendor_data['profit_growth'] = vendor_data['profit'].pct_change()
        vendor_data['revenue_efficiency'] = vendor_data['profit'] / vendor_data['revenue']
        
        # Seasonal patterns
        vendor_data['month_num'] = vendor_data['month'].dt.month
        vendor_data['quarter'] = vendor_data['month'].dt.quarter
        
        # Calculate predictive features
        recent_growth_trend = vendor_data['profit_growth'].tail(6).mean()
        avg_efficiency = vendor_data['revenue_efficiency'].mean()
        seasonal_volatility = vendor_data.groupby('quarter')['profit'].std().mean()
        
        # Use forecasts if available
        if vendor in forecasts:
            forecast_data = forecasts[vendor]
            forecast_accuracy = forecast_data['profit']['accuracy']['accuracy_score']
            predicted_profits = forecast_data['profit']['forecasts']
            
            # Weight predictions by accuracy
            confidence_weight = forecast_accuracy / 100
            base_ltv = sum(predicted_profits)
            
            # Adjust for trends and patterns
            trend_adjustment = 1 + (recent_growth_trend * 12)  # Annualized trend
            efficiency_adjustment = 1 + ((avg_efficiency - 0.2) * 2)  # Benchmark against 20% margin
            
            adjusted_ltv = base_ltv * trend_adjustment * efficiency_adjustment * confidence_weight
        else:
            # Fallback to historical method
            historical_result = self.historical_average_ltv(df, vendor)
            adjusted_ltv = historical_result['ltv']
        
        return {
            'ltv': adjusted_ltv,
            'method': 'predictive',
            'confidence_weight': confidence_weight if 'confidence_weight' in locals() else 0.5,
            'trend_adjustment': trend_adjustment if 'trend_adjustment' in locals() else 1.0,
            'efficiency_score': avg_efficiency,
            'seasonal_volatility': seasonal_volatility
        }
    
    def calculate_all_methodologies(self, df, forecasts=None):
        """
        Calculate LTV using all available methodologies for comparison
        """
        vendors = df['vendor'].unique()
        all_results = {}
        
        for vendor in vendors:
            vendor_results = {}
            
            # Historical Average
            vendor_results['historical'] = self.historical_average_ltv(df, vendor)
            
            # DCF (if forecasts available)
            if forecasts and vendor in forecasts:
                vendor_results['dcf'] = self.dcf_ltv(forecasts, vendor)
            
            # Cohort Analysis
            vendor_results['cohort'] = self.cohort_ltv(df, vendor)
            
            # Predictive
            vendor_results['predictive'] = self.predictive_ltv(df, forecasts, vendor)
            
            all_results[vendor] = vendor_results
        
        return all_results
    
    def recommend_best_methodology(self, vendor_results):
        """
        Recommend the best LTV methodology based on data characteristics
        """
        recommendations = {}
        
        for vendor, results in vendor_results.items():
            scores = {}
            
            # Score each methodology
            if 'historical' in results:
                hist = results['historical']
                scores['historical'] = hist.get('stability_score', 0)
            
            if 'dcf' in results:
                scores['dcf'] = 85 if 'error' not in results['dcf'] else 0
            
            if 'cohort' in results:
                cohort = results['cohort']
                # Score based on data richness
                num_cohorts = len(cohort.get('cohort_analysis', {}))
                scores['cohort'] = min(90, num_cohorts * 15)
            
            if 'predictive' in results:
                pred = results['predictive']
                confidence = pred.get('confidence_weight', 0.5)
                scores['predictive'] = confidence * 100
            
            # Select best methodology
            if scores:
                best_method = max(scores, key=scores.get)
                best_score = scores[best_method]
                
                recommendations[vendor] = {
                    'recommended_method': best_method,
                    'confidence_score': best_score,
                    'ltv_value': results[best_method]['ltv'],
                    'all_scores': scores
                }
        
        return recommendations
    
    def generate_ltv_comparison_report(self, vendor_results, recommendations):
        """
        Generate comprehensive LTV methodology comparison report
        """
        report = "LTV METHODOLOGY COMPARISON REPORT\n=================================\n\n"
        
        for vendor, results in vendor_results.items():
            rec = recommendations.get(vendor, {})
            
            report += f"\n{vendor.upper()}:\n"
            report += f"Recommended Method: {rec.get('recommended_method', 'N/A').title()}\n"
            report += f"Confidence Score: {rec.get('confidence_score', 0):.1f}%\n"
            report += f"Recommended LTV: ${rec.get('ltv_value', 0):,.0f}\n\n"
            
            report += "Method Comparison:\n"
            for method, data in results.items():
                ltv_value = data.get('ltv', 0)
                report += f"  {method.title()}: ${ltv_value:,.0f}"
                
                if method == 'historical':
                    stability = data.get('stability_score', 0)
                    report += f" (Stability: {stability:.1f}%)"
                elif method == 'dcf':
                    retention = data.get('retention_rate', 0)
                    report += f" (Retention: {retention:.1%})"
                elif method == 'predictive':
                    efficiency = data.get('efficiency_score', 0)
                    report += f" (Efficiency: {efficiency:.1%})"
                
                report += "\n"
            
            report += "\n" + "-" * 50 + "\n"
        
        return report

# Example usage
if __name__ == "__main__":
    # Generate sample data
    np.random.seed(42)
    vendors = ['MagazineA', 'MagazineB', 'MagazineC']
    dates = pd.date_range('2022-01-01', '2024-12-31', freq='M')
    
    data = []
    for vendor in vendors:
        base_profit = np.random.uniform(20000, 80000)
        for i, date in enumerate(dates):
            trend = 1 + (i * 0.01)
            seasonality = 1 + 0.1 * np.sin(2 * np.pi * i / 12)
            noise = np.random.normal(1, 0.15)
            
            profit = base_profit * trend * seasonality * noise
            revenue = profit / np.random.uniform(0.15, 0.35)  # 15-35% margin
            
            data.append({
                'vendor': vendor,
                'month': date,
                'revenue': max(0, revenue),
                'profit': max(0, profit),
                'cost': max(0, revenue - profit)
            })
    
    df = pd.DataFrame(data)
    
    # Test LTV calculations
    calculator = AdvancedLTVCalculator()
    all_results = calculator.calculate_all_methodologies(df)
    recommendations = calculator.recommend_best_methodology(all_results)
    report = calculator.generate_ltv_comparison_report(all_results, recommendations)
    
    print("Advanced LTV Analysis Complete!")
    print(f"Analyzed {len(vendors)} vendors using multiple methodologies")
    print("\n" + report)
