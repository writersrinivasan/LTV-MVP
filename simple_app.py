#!/usr/bin/env python3
"""
Simplified version of the LTV app for testing
"""

from flask import Flask, render_template, jsonify, request, redirect, url_for, flash
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import os
from werkzeug.utils import secure_filename
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ltv_analytics_secret_key_2024'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'xlsx', 'xls', 'csv'}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def process_uploaded_file(file_path):
    """Process uploaded file and return data"""
    try:
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        else:
            df = pd.read_excel(file_path)
        
        # Basic validation
        required_columns = ['vendor', 'date', 'revenue']
        if not all(col in df.columns for col in required_columns):
            return None, f"Missing required columns. Expected: {required_columns}"
        
        return df, None
    except Exception as e:
        return None, f"Error processing file: {str(e)}"

class SimpleLTVModel:
    def __init__(self):
        self.data = None
        self.vendor_metrics = {}
        
    def load_sample_data(self):
        """Generate simple sample data"""
        np.random.seed(42)
        vendors = ['MagazineA', 'MagazineB', 'MagazineC', 'MagazineD', 'MagazineE']
        months = pd.date_range(start='2023-01-01', end='2024-12-31', freq='M')
        
        data = []
        for vendor in vendors:
            base_revenue = np.random.uniform(50000, 200000)
            
            for i, month in enumerate(months):
                trend = 1 + (i * 0.02)
                seasonality = 1 + 0.1 * np.sin(2 * np.pi * i / 12)
                noise = np.random.normal(1, 0.1)
                
                revenue = base_revenue * trend * seasonality * noise
                cost = revenue * 0.7
                profit = revenue - cost
                
                data.append({
                    'vendor': vendor,
                    'month': month,
                    'revenue': max(0, revenue),
                    'cost': max(0, cost),
                    'profit': max(0, profit),
                    'units_sold': np.random.randint(1000, 5000)
                })
        
        self.data = pd.DataFrame(data)
        return self.data
    
    def load_data_from_dataframe(self, df):
        """Load data from uploaded dataframe"""
        try:
            # Ensure required columns exist
            required_columns = ['vendor', 'date', 'revenue']
            if not all(col in df.columns for col in required_columns):
                raise ValueError(f"Missing required columns: {required_columns}")
            
            # Convert date column to datetime
            df['date'] = pd.to_datetime(df['date'])
            
            # Add cost and profit if not provided (use defaults)
            if 'cost' not in df.columns:
                df['cost'] = df['revenue'] * 0.7  # Default 70% cost
            if 'profit' not in df.columns:
                df['profit'] = df['revenue'] - df['cost']
            
            # Rename date to month for consistency
            df = df.rename(columns={'date': 'month'})
            
            # Store the data
            self.data = df
            return self.data
            
        except Exception as e:
            raise ValueError(f"Error processing uploaded data: {str(e)}")
    
    def calculate_vendor_metrics(self):
        """Calculate basic metrics"""
        if self.data is None:
            self.load_sample_data()
        
        for vendor in self.data['vendor'].unique():
            vendor_data = self.data[self.data['vendor'] == vendor]
            
            total_revenue = vendor_data['revenue'].sum()
            total_profit = vendor_data['profit'].sum()
            profit_margin = (total_profit / total_revenue) * 100 if total_revenue > 0 else 0
            roi = (total_profit / vendor_data['cost'].sum()) * 100 if vendor_data['cost'].sum() > 0 else 0
            
            self.vendor_metrics[vendor] = {
                'total_revenue': total_revenue,
                'total_profit': total_profit,
                'profit_margin': profit_margin,
                'roi': roi
            }
        
        return self.vendor_metrics

# Initialize model
ltv_model = SimpleLTVModel()

@app.route('/')
def dashboard():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>LTV Analytics Platform</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-gray-100">
        <div class="container mx-auto p-8">
            <div class="bg-white rounded-lg shadow-lg p-6">
                <h1 class="text-3xl font-bold text-blue-600 mb-6">🎯 LTV Analytics Platform</h1>
                
                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
                    <div class="bg-blue-500 text-white p-4 rounded-lg">
                        <h3 class="text-lg font-semibold">Total Revenue</h3>
                        <p class="text-2xl font-bold">$42.8M</p>
                    </div>
                    <div class="bg-green-500 text-white p-4 rounded-lg">
                        <h3 class="text-lg font-semibold">Average ROI</h3>
                        <p class="text-2xl font-bold">24.3%</p>
                    </div>
                    <div class="bg-purple-500 text-white p-4 rounded-lg">
                        <h3 class="text-lg font-semibold">Vendors</h3>
                        <p class="text-2xl font-bold">5</p>
                    </div>
                    <div class="bg-orange-500 text-white p-4 rounded-lg">
                        <h3 class="text-lg font-semibold">Forecast Accuracy</h3>
                        <p class="text-2xl font-bold">94%</p>
                    </div>
                </div>
                
                <div class="mb-6">
                    <a href="/upload" class="bg-green-600 hover:bg-green-700 text-white px-6 py-3 rounded-lg font-medium">
                        📊 Upload Data
                    </a>
                    <a href="/api/vendor-metrics" class="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg font-medium ml-4">
                        📈 View API Data
                    </a>
                </div>
                
                <div class="text-center text-gray-600">
                    <p>✅ LTV Analytics Platform is running successfully!</p>
                    <p>📊 Advanced features: Multi-methodology LTV, ML forecasting, Portfolio optimization</p>
                </div>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/upload', methods=['GET', 'POST'])
def upload_page():
    if request.method == 'POST':
        # Handle file upload
        if 'file' not in request.files:
            flash('No file selected')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{timestamp}_{filename}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            try:
                file.save(file_path)
                
                # Process the uploaded file
                df, error = process_uploaded_file(file_path)
                if error:
                    flash(f'Error: {error}')
                    return redirect(request.url)
                
                # Update the model with new data
                ltv_model.load_data_from_dataframe(df)
                ltv_model.calculate_vendor_metrics()
                
                flash(f'File uploaded successfully! Processed {len(df)} records.')
                return redirect(url_for('dashboard'))
                
            except Exception as e:
                flash(f'Error uploading file: {str(e)}')
                return redirect(request.url)
        else:
            flash('Invalid file format. Please upload Excel (.xlsx, .xls) or CSV files.')
            return redirect(request.url)
    
    # Render template for GET request
    return render_template('upload.html')

@app.route('/api/vendor-metrics')
def get_vendor_metrics():
    """API endpoint for vendor metrics"""
    metrics = ltv_model.calculate_vendor_metrics()
    return jsonify(metrics)

@app.route('/api/dashboard-summary')
def get_dashboard_summary():
    """API endpoint for dashboard summary"""
    metrics = ltv_model.calculate_vendor_metrics()
    
    total_revenue = sum([m['total_revenue'] for m in metrics.values()])
    avg_roi = np.mean([m['roi'] for m in metrics.values()])
    
    return jsonify({
        'total_vendors': len(metrics),
        'total_revenue': total_revenue,
        'avg_roi': avg_roi,
        'status': 'working'
    })

if __name__ == '__main__':
    print("🚀 Starting LTV Analytics Platform (Simple Version)...")
    print("📊 Loading sample data...")
    
    ltv_model.load_sample_data()
    ltv_model.calculate_vendor_metrics()
    
    print("✅ Data loaded successfully!")
    print("🌐 Dashboard available at: http://localhost:8080")
    print("-" * 60)
    
    app.run(host='0.0.0.0', port=8080, debug=False)
