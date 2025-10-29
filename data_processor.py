import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json

class DataProcessor:
    """
    Data processing utilities for vendor LTV analysis
    Handles data consolidation, validation, and cleaning tasks
    """
    
    def __init__(self):
        self.data_quality_report = {}
        
    def consolidate_vendor_files(self, file_paths):
        """
        Consolidate multiple Excel files into a unified dataset
        Implements Task 1.1 from the roadmap
        """
        consolidated_data = []
        
        for file_path in file_paths:
            try:
                # Read Excel file (placeholder for actual implementation)
                df = pd.read_excel(file_path)
                
                # Apply template normalization
                normalized_df = self.normalize_file_format(df)
                consolidated_data.append(normalized_df)
                
            except Exception as e:
                print(f"Error processing {file_path}: {e}")
                
        # Combine all data
        if consolidated_data:
            master_dataset = pd.concat(consolidated_data, ignore_index=True)
            return master_dataset
        else:
            return pd.DataFrame()
    
    def normalize_file_format(self, df):
        """
        Apply template normalization to ensure consistent format
        """
        # Expected columns mapping
        column_mapping = {
            'Vendor Name': 'vendor',
            'Month': 'month',
            'Revenue': 'revenue',
            'Cost': 'cost',
            'Units Sold': 'units_sold'
        }
        
        # Rename columns to standard format
        df = df.rename(columns=column_mapping)
        
        # Ensure required columns exist
        required_columns = ['vendor', 'month', 'revenue', 'cost', 'units_sold']
        for col in required_columns:
            if col not in df.columns:
                df[col] = 0
                
        # Calculate profit
        df['profit'] = df['revenue'] - df['cost']
        
        return df[required_columns + ['profit']]
    
    def validate_and_clean_data(self, df):
        """
        Validate and clean data - implements Task 1.2
        """
        validation_results = {
            'total_records': len(df),
            'missing_values': {},
            'duplicates_removed': 0,
            'outliers_detected': 0,
            'anomalies_corrected': 0
        }
        
        # Check for missing values
        for column in df.columns:
            missing_count = df[column].isnull().sum()
            missing_pct = (missing_count / len(df)) * 100
            validation_results['missing_values'][column] = {
                'count': missing_count,
                'percentage': missing_pct
            }
        
        # Remove duplicates
        initial_count = len(df)
        df = df.drop_duplicates()
        validation_results['duplicates_removed'] = initial_count - len(df)
        
        # Handle missing values
        df = self.handle_missing_values(df)
        
        # Detect and handle outliers
        df = self.handle_outliers(df, validation_results)
        
        # Calculate data quality score
        total_missing_pct = sum([v['percentage'] for v in validation_results['missing_values'].values()])
        avg_missing_pct = total_missing_pct / len(df.columns)
        validation_results['data_quality_score'] = max(0, 100 - avg_missing_pct)
        
        self.data_quality_report = validation_results
        return df
    
    def handle_missing_values(self, df):
        """
        Handle missing values with appropriate strategies
        """
        # For numeric columns, use median imputation
        numeric_columns = ['revenue', 'cost', 'units_sold', 'profit']
        for col in numeric_columns:
            if col in df.columns:
                df[col] = df[col].fillna(df[col].median())
        
        # For categorical columns, use mode
        categorical_columns = ['vendor']
        for col in categorical_columns:
            if col in df.columns:
                df[col] = df[col].fillna(df[col].mode()[0] if len(df[col].mode()) > 0 else 'Unknown')
        
        return df
    
    def handle_outliers(self, df, validation_results):
        """
        Detect and handle outliers using z-score method
        """
        numeric_columns = ['revenue', 'cost', 'units_sold', 'profit']
        outliers_detected = 0
        
        for col in numeric_columns:
            if col in df.columns:
                # Calculate z-scores
                z_scores = np.abs((df[col] - df[col].mean()) / df[col].std())
                
                # Identify outliers (z-score > 3)
                outliers = z_scores > 3
                outliers_detected += outliers.sum()
                
                # Apply winsorization (cap at 95th percentile)
                upper_limit = df[col].quantile(0.95)
                lower_limit = df[col].quantile(0.05)
                
                df[col] = df[col].clip(lower=lower_limit, upper=upper_limit)
        
        validation_results['outliers_detected'] = outliers_detected
        return df
    
    def create_data_dictionary(self, df):
        """
        Create data dictionary with variable definitions - Task 1.3
        """
        data_dictionary = {
            'dataset_info': {
                'total_records': len(df),
                'date_range': {
                    'start': df['month'].min() if 'month' in df.columns else None,
                    'end': df['month'].max() if 'month' in df.columns else None
                },
                'vendors_count': df['vendor'].nunique() if 'vendor' in df.columns else 0
            },
            'variables': {
                'vendor': {
                    'description': 'Unique identifier for digital magazine vendor',
                    'type': 'categorical',
                    'unique_values': df['vendor'].nunique() if 'vendor' in df.columns else 0
                },
                'month': {
                    'description': 'Month and year of the data record',
                    'type': 'datetime',
                    'format': 'YYYY-MM-DD'
                },
                'revenue': {
                    'description': 'Total revenue generated by vendor in USD',
                    'type': 'numeric',
                    'unit': 'USD',
                    'range': [df['revenue'].min(), df['revenue'].max()] if 'revenue' in df.columns else [0, 0]
                },
                'cost': {
                    'description': 'Total costs associated with vendor in USD',
                    'type': 'numeric',
                    'unit': 'USD',
                    'range': [df['cost'].min(), df['cost'].max()] if 'cost' in df.columns else [0, 0]
                },
                'units_sold': {
                    'description': 'Number of magazine units sold',
                    'type': 'numeric',
                    'unit': 'count',
                    'range': [df['units_sold'].min(), df['units_sold'].max()] if 'units_sold' in df.columns else [0, 0]
                },
                'profit': {
                    'description': 'Calculated profit (revenue - cost)',
                    'type': 'numeric',
                    'unit': 'USD',
                    'formula': 'revenue - cost'
                }
            },
            'data_quality': self.data_quality_report
        }
        
        return data_dictionary
    
    def generate_validation_report(self):
        """
        Generate comprehensive data validation report
        """
        if not self.data_quality_report:
            return "No validation performed yet."
        
        report = f"""
        DATA VALIDATION REPORT
        =====================
        
        Total Records: {self.data_quality_report['total_records']:,}
        Data Quality Score: {self.data_quality_report['data_quality_score']:.1f}%
        
        MISSING VALUES:
        """
        
        for column, stats in self.data_quality_report['missing_values'].items():
            report += f"\n  {column}: {stats['count']} ({stats['percentage']:.1f}%)"
        
        report += f"""
        
        DATA CLEANING ACTIONS:
        - Duplicates Removed: {self.data_quality_report['duplicates_removed']}
        - Outliers Detected: {self.data_quality_report['outliers_detected']}
        
        STATUS: {'✅ PASSED' if self.data_quality_report['data_quality_score'] >= 98 else '⚠️ REVIEW NEEDED'}
        """
        
        return report

# Example usage and testing
if __name__ == "__main__":
    processor = DataProcessor()
    
    # Generate sample data for testing
    np.random.seed(42)
    sample_data = []
    vendors = ['MagazineA', 'MagazineB', 'MagazineC']
    
    for vendor in vendors:
        for month in pd.date_range('2023-01-01', '2024-12-31', freq='M'):
            sample_data.append({
                'vendor': vendor,
                'month': month,
                'revenue': np.random.uniform(50000, 200000),
                'cost': np.random.uniform(30000, 150000),
                'units_sold': np.random.randint(1000, 5000)
            })
    
    df = pd.DataFrame(sample_data)
    
    # Test data processing pipeline
    cleaned_df = processor.validate_and_clean_data(df)
    data_dict = processor.create_data_dictionary(cleaned_df)
    validation_report = processor.generate_validation_report()
    
    print("Sample Data Processing Complete!")
    print(f"Processed {len(cleaned_df)} records")
    print(f"Data Quality Score: {processor.data_quality_report['data_quality_score']:.1f}%")
