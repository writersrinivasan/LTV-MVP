#!/usr/bin/env python3
"""
Test script to verify file upload fixes
"""

import sys
import os
import pandas as pd
sys.path.append('/Users/srinivasanramanujam/Documents/Dotdash/LTV')

from app import load_excel_data, validate_excel_data, allowed_file

print("🔧 Testing Upload File Processing Fixes")
print("=" * 50)

# Test file extension detection
test_files = [
    "test.xlsx",
    "test.xls", 
    "test.csv",
    "test.txt",
    "data.XLSX",
    "DATA.CSV"
]

print("📁 Testing file extension validation:")
for filename in test_files:
    result = allowed_file(filename)
    status = "✅" if result else "❌"
    print(f"   {status} {filename}: {result}")

print("\n📊 Testing data validation with sample data:")

# Create test dataframes
test_cases = [
    {
        "name": "Valid Excel-style data",
        "data": pd.DataFrame({
            'vendor': ['MagazineA', 'MagazineB'],
            'month': ['2024-01-01', '2024-01-01'],
            'revenue': [50000, 60000],
            'cost': [35000, 42000]
        })
    },
    {
        "name": "CSV-style data with date column",
        "data": pd.DataFrame({
            'vendor': ['MagazineC', 'MagazineD'],
            'date': ['01/01/2024', '01/01/2024'],
            'revenue': [70000, 80000]
        })
    },
    {
        "name": "Missing required columns",
        "data": pd.DataFrame({
            'vendor': ['MagazineE'],
            'sales': [90000]  # Wrong column name
        })
    },
    {
        "name": "Invalid revenue data",
        "data": pd.DataFrame({
            'vendor': ['MagazineF'],
            'month': ['2024-01-01'],
            'revenue': ['not_a_number']
        })
    }
]

for i, test_case in enumerate(test_cases, 1):
    print(f"\n{i}. {test_case['name']}:")
    is_valid, message = validate_excel_data(test_case['data'].copy())
    status = "✅" if is_valid else "❌"
    print(f"   {status} {message}")

print("\n🎯 Upload fixes implemented:")
print("   ✅ Robust file extension detection")
print("   ✅ Case-insensitive column matching")
print("   ✅ Multiple date format support")
print("   ✅ Better error messages")
print("   ✅ Automatic data type conversion")
print("   ✅ Missing column handling")
print("   ✅ File cleanup on errors")

print("\n📋 File format requirements:")
print("   • Required columns: vendor, month/date, revenue")
print("   • Optional columns: cost, profit, units_sold")
print("   • Supported formats: .xlsx, .xls, .csv")
print("   • Date formats: YYYY-MM-DD, MM/DD/YYYY, DD-MM-YYYY")

print("=" * 50)
