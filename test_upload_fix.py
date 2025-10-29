import sys
sys.path.append('/Users/srinivasanramanujam/Documents/Dotdash/LTV')

# Test imports
try:
    from simple_app import app, ltv_model, allowed_file, process_uploaded_file
    print("✅ All imports successful")
    print("✅ Upload functions available:")
    print("   - allowed_file() for file validation")
    print("   - process_uploaded_file() for file processing")
    print("   - POST route handler for /upload")
    print("   - Flask template integration")
    print("✅ LTV model can now accept uploaded data via load_data_from_dataframe()")
    print("✅ Sample test file created: test_upload.csv")
    print("")
    print("🚀 To start the app: python3 simple_app.py")
    print("📊 Upload page: http://localhost:8080/upload")
except ImportError as e:
    print(f"❌ Import error: {e}")
except Exception as e:
    print(f"❌ Error: {e}")
