import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_percentage_error, mean_squared_error
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.seasonal import seasonal_decompose
import warnings
warnings.filterwarnings('ignore')

class LTVForecaster:
    """
    Advanced forecasting module for LTV model
    Implements multiple forecasting approaches including ARIMA and seasonal decomposition
    """
    
    def __init__(self):
        self.models = {}
        self.forecasts = {}
        self.accuracy_metrics = {}
        
    def prepare_time_series_data(self, df, vendor, target_column='revenue'):
        """
        Prepare time series data for a specific vendor
        """
        vendor_data = df[df['vendor'] == vendor].copy()
        vendor_data = vendor_data.sort_values('month')
        vendor_data.set_index('month', inplace=True)
        
        # Ensure monthly frequency
        vendor_data = vendor_data.asfreq('M')
        
        return vendor_data[target_column].fillna(method='interpolate')
    
    def linear_trend_forecast(self, df, vendor, target_column='revenue', periods=12):
        """
        Simple linear trend forecasting
        """
        vendor_data = df[df['vendor'] == vendor].copy()
        vendor_data = vendor_data.sort_values('month')
        
        # Prepare features
        vendor_data['month_num'] = range(len(vendor_data))
        X = vendor_data[['month_num']]
        y = vendor_data[target_column]
        
        # Train model
        model = LinearRegression()
        model.fit(X, y)
        
        # Generate forecasts
        future_months = range(len(vendor_data), len(vendor_data) + periods)
        future_X = pd.DataFrame({'month_num': future_months})
        forecasts = model.predict(future_X)
        
        # Calculate accuracy on historical data
        historical_pred = model.predict(X)
        mape = mean_absolute_percentage_error(y, historical_pred) * 100
        rmse = np.sqrt(mean_squared_error(y, historical_pred))
        
        return {
            'forecasts': forecasts.tolist(),
            'model_type': 'linear_trend',
            'accuracy': {
                'mape': mape,
                'rmse': rmse,
                'accuracy_score': max(0, 100 - mape)
            }
        }
    
    def seasonal_arima_forecast(self, df, vendor, target_column='revenue', periods=12):
        """
        ARIMA forecasting with seasonal decomposition
        """
        try:
            ts_data = self.prepare_time_series_data(df, vendor, target_column)
            
            if len(ts_data) < 24:  # Need at least 2 years for seasonal analysis
                return self.linear_trend_forecast(df, vendor, target_column, periods)
            
            # Seasonal decomposition
            decomposition = seasonal_decompose(ts_data, model='additive', period=12)
            
            # Fit ARIMA model on trend component
            trend_data = decomposition.trend.dropna()
            
            # Auto ARIMA (simplified approach)
            model = ARIMA(trend_data, order=(1, 1, 1))
            fitted_model = model.fit()
            
            # Forecast trend
            trend_forecast = fitted_model.forecast(steps=periods)
            
            # Add seasonal component
            seasonal_pattern = decomposition.seasonal[-12:].values  # Last year's pattern
            seasonal_forecast = np.tile(seasonal_pattern, (periods // 12) + 1)[:periods]
            
            # Combined forecast
            final_forecast = trend_forecast + seasonal_forecast
            
            # Calculate accuracy
            fitted_values = fitted_model.fittedvalues
            actual_values = trend_data[fitted_values.index]
            mape = mean_absolute_percentage_error(actual_values, fitted_values) * 100
            
            return {
                'forecasts': final_forecast.tolist(),
                'model_type': 'seasonal_arima',
                'accuracy': {
                    'mape': mape,
                    'accuracy_score': max(0, 100 - mape)
                },
                'decomposition': {
                    'trend': decomposition.trend.tolist(),
                    'seasonal': decomposition.seasonal.tolist(),
                    'residual': decomposition.resid.tolist()
                }
            }
            
        except Exception as e:
            print(f"ARIMA forecast failed for {vendor}: {e}")
            return self.linear_trend_forecast(df, vendor, target_column, periods)
    
    def ensemble_forecast(self, df, vendor, target_column='revenue', periods=12):
        """
        Ensemble forecasting combining multiple methods
        """
        # Get forecasts from different methods
        linear_result = self.linear_trend_forecast(df, vendor, target_column, periods)
        arima_result = self.seasonal_arima_forecast(df, vendor, target_column, periods)
        
        # Weight by accuracy (inverse of MAPE)
        linear_weight = 1 / (linear_result['accuracy']['mape'] + 1)
        arima_weight = 1 / (arima_result['accuracy']['mape'] + 1)
        
        total_weight = linear_weight + arima_weight
        linear_weight = linear_weight / total_weight
        arima_weight = arima_weight / total_weight
        
        # Weighted ensemble
        ensemble_forecast = (
            np.array(linear_result['forecasts']) * linear_weight +
            np.array(arima_result['forecasts']) * arima_weight
        )
        
        # Combined accuracy
        combined_mape = (
            linear_result['accuracy']['mape'] * linear_weight +
            arima_result['accuracy']['mape'] * arima_weight
        )
        
        return {
            'forecasts': ensemble_forecast.tolist(),
            'model_type': 'ensemble',
            'accuracy': {
                'mape': combined_mape,
                'accuracy_score': max(0, 100 - combined_mape)
            },
            'components': {
                'linear': linear_result,
                'arima': arima_result,
                'weights': {'linear': linear_weight, 'arima': arima_weight}
            }
        }
    
    def forecast_all_vendors(self, df, method='ensemble', periods=12):
        """
        Generate forecasts for all vendors using specified method
        """
        vendors = df['vendor'].unique()
        all_forecasts = {}
        
        for vendor in vendors:
            print(f"Forecasting for {vendor}...")
            
            if method == 'linear':
                revenue_forecast = self.linear_trend_forecast(df, vendor, 'revenue', periods)
                profit_forecast = self.linear_trend_forecast(df, vendor, 'profit', periods)
            elif method == 'arima':
                revenue_forecast = self.seasonal_arima_forecast(df, vendor, 'revenue', periods)
                profit_forecast = self.seasonal_arima_forecast(df, vendor, 'profit', periods)
            else:  # ensemble
                revenue_forecast = self.ensemble_forecast(df, vendor, 'revenue', periods)
                profit_forecast = self.ensemble_forecast(df, vendor, 'profit', periods)
            
            all_forecasts[vendor] = {
                'revenue': revenue_forecast,
                'profit': profit_forecast
            }
        
        return all_forecasts
    
    def calculate_forecast_confidence_intervals(self, forecasts, confidence_level=0.95):
        """
        Calculate confidence intervals for forecasts
        """
        z_score = 1.96  # 95% confidence interval
        
        for vendor, vendor_forecasts in forecasts.items():
            for metric in ['revenue', 'profit']:
                forecast_values = vendor_forecasts[metric]['forecasts']
                mape = vendor_forecasts[metric]['accuracy']['mape']
                
                # Estimate standard error based on MAPE
                std_error = np.mean(forecast_values) * (mape / 100)
                
                # Calculate confidence intervals
                lower_bound = np.array(forecast_values) - (z_score * std_error)
                upper_bound = np.array(forecast_values) + (z_score * std_error)
                
                vendor_forecasts[metric]['confidence_intervals'] = {
                    'lower': lower_bound.tolist(),
                    'upper': upper_bound.tolist(),
                    'confidence_level': confidence_level
                }
        
        return forecasts
    
    def generate_forecast_report(self, forecasts):
        """
        Generate comprehensive forecast report
        """
        report = "FORECASTING REPORT\n==================\n\n"
        
        total_vendors = len(forecasts)
        avg_revenue_accuracy = np.mean([v['revenue']['accuracy']['accuracy_score'] for v in forecasts.values()])
        avg_profit_accuracy = np.mean([v['profit']['accuracy']['accuracy_score'] for v in forecasts.values()])
        
        report += f"Total Vendors Analyzed: {total_vendors}\n"
        report += f"Average Revenue Forecast Accuracy: {avg_revenue_accuracy:.1f}%\n"
        report += f"Average Profit Forecast Accuracy: {avg_profit_accuracy:.1f}%\n\n"
        
        report += "VENDOR DETAILS:\n"
        for vendor, data in forecasts.items():
            revenue_acc = data['revenue']['accuracy']['accuracy_score']
            profit_acc = data['profit']['accuracy']['accuracy_score']
            revenue_method = data['revenue']['model_type']
            
            report += f"\n{vendor}:\n"
            report += f"  Revenue Accuracy: {revenue_acc:.1f}% ({revenue_method})\n"
            report += f"  Profit Accuracy: {profit_acc:.1f}%\n"
            
            # Next 3 months forecast
            revenue_next_3 = data['revenue']['forecasts'][:3]
            report += f"  Next 3 Months Revenue: ${np.mean(revenue_next_3):,.0f} avg\n"
        
        return report

# Example usage
if __name__ == "__main__":
    # Generate sample data
    np.random.seed(42)
    vendors = ['MagazineA', 'MagazineB', 'MagazineC']
    dates = pd.date_range('2022-01-01', '2024-12-31', freq='M')
    
    data = []
    for vendor in vendors:
        base_revenue = np.random.uniform(100000, 300000)
        for i, date in enumerate(dates):
            # Add trend and seasonality
            trend = 1 + (i * 0.01)
            seasonality = 1 + 0.15 * np.sin(2 * np.pi * i / 12)
            noise = np.random.normal(1, 0.1)
            
            revenue = base_revenue * trend * seasonality * noise
            cost = revenue * np.random.uniform(0.6, 0.8)
            
            data.append({
                'vendor': vendor,
                'month': date,
                'revenue': max(0, revenue),
                'cost': max(0, cost),
                'profit': max(0, revenue - cost)
            })
    
    df = pd.DataFrame(data)
    
    # Test forecasting
    forecaster = LTVForecaster()
    forecasts = forecaster.forecast_all_vendors(df, method='ensemble', periods=12)
    forecasts_with_ci = forecaster.calculate_forecast_confidence_intervals(forecasts)
    report = forecaster.generate_forecast_report(forecasts)
    
    print("Forecasting Complete!")
    print(f"Generated forecasts for {len(forecasts)} vendors")
    print("\n" + report)
