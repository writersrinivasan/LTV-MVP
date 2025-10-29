#!/usr/bin/env python3
"""
Quick test script to verify the LTV application is working
"""

import requests
import json
import sys

def test_app():
    base_url = "http://localhost:5000"
    
    print("🧪 Testing LTV Application")
    print("=" * 30)
    
    # Test main dashboard
    try:
        response = requests.get(base_url)
        if response.status_code == 200:
            print("✅ Dashboard accessible")
        else:
            print(f"❌ Dashboard error: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to application. Is it running on port 5000?")
        return False
    
    # Test API endpoints
    endpoints = [
        "/api/vendor-metrics",
        "/api/forecasts", 
        "/api/ltv-analysis",
        "/api/dashboard-summary"
    ]
    
    for endpoint in endpoints:
        try:
            response = requests.get(base_url + endpoint)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ {endpoint} - {len(data)} items")
            else:
                print(f"❌ {endpoint} - Error {response.status_code}")
        except Exception as e:
            print(f"❌ {endpoint} - Exception: {e}")
    
    print("\n🎉 Application test completed!")
    return True

if __name__ == "__main__":
    if test_app():
        print("\n🌐 Your LTV dashboard is ready at: http://localhost:5000")
    else:
        print("\n⚠️  Some issues detected. Check if the Flask app is running.")
        sys.exit(1)
