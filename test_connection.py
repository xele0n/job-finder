"""
Test script to verify API connection and configuration
Run this before starting the main app to ensure everything is set up correctly
"""

import os
from dotenv import load_dotenv

load_dotenv()

def test_environment():
    """Test environment variables"""
    print("🔧 Testing Environment Configuration...")
    print("-" * 50)
    
    api_key = os.getenv('GOOGLE_MAPS_API_KEY')
    
    if not api_key:
        print("❌ GOOGLE_MAPS_API_KEY not found")
        print("   Please add it to your .env file")
        return False
    elif api_key == 'your_google_maps_api_key_here':
        print("⚠️  GOOGLE_MAPS_API_KEY is still the default placeholder")
        print("   Please replace it with your actual API key")
        return False
    else:
        print(f"✅ GOOGLE_MAPS_API_KEY found ({api_key[:10]}...)")
    
    print()
    return True

def test_dependencies():
    """Test if all dependencies are installed"""
    print("📦 Testing Dependencies...")
    print("-" * 50)
    
    dependencies = [
        ('flask', 'Flask'),
        ('googlemaps', 'Google Maps Client'),
        ('requests', 'Requests'),
        ('bs4', 'BeautifulSoup4'),
        ('flask_cors', 'Flask-CORS'),
        ('dotenv', 'python-dotenv')
    ]
    
    all_ok = True
    for module, name in dependencies:
        try:
            __import__(module)
            print(f"✅ {name}")
        except ImportError:
            print(f"❌ {name} - NOT INSTALLED")
            all_ok = False
    
    print()
    return all_ok

def test_google_api():
    """Test Google Maps API connection"""
    print("🌍 Testing Google Maps API Connection...")
    print("-" * 50)
    
    try:
        import googlemaps
        
        api_key = os.getenv('GOOGLE_MAPS_API_KEY')
        if not api_key or api_key == 'your_google_maps_api_key_here':
            print("⚠️  Skipping API test (no valid key)")
            return False
        
        client = googlemaps.Client(key=api_key)
        
        # Test geocoding
        result = client.geocode("London, UK")
        
        if result:
            print("✅ API connection successful")
            print(f"   Test location: {result[0]['formatted_address']}")
            return True
        else:
            print("❌ API returned no results")
            return False
            
    except Exception as e:
        print(f"❌ API connection failed: {e}")
        return False

def test_database():
    """Test database connection"""
    print("\n💾 Testing Database...")
    print("-" * 50)
    
    try:
        from database import Database
        
        db = Database('test_connection.db')
        print("✅ Database initialized successfully")
        
        # Clean up test database
        import os
        if os.path.exists('test_connection.db'):
            os.remove('test_connection.db')
            print("✅ Database test completed and cleaned up")
        
        return True
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("\n" + "=" * 50)
    print("🚀 LocalBiz Connect Pro - Connection Test")
    print("=" * 50 + "\n")
    
    results = []
    
    results.append(("Environment", test_environment()))
    results.append(("Dependencies", test_dependencies()))
    results.append(("Database", test_database()))
    results.append(("Google API", test_google_api()))
    
    print("\n" + "=" * 50)
    print("📊 Test Summary")
    print("=" * 50)
    
    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name:20} {status}")
    
    all_passed = all(result[1] for result in results if result[0] != "Google API")
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 All tests passed! You're ready to run the app.")
        print("\n🚀 Start the app with:")
        print("   python app.py")
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
        print("\n💡 Quick fixes:")
        print("   - Install dependencies: pip install -r requirements.txt")
        print("   - Add API key to .env file")
        print("   - Run setup: python setup.py")
    print("=" * 50 + "\n")

if __name__ == '__main__':
    main()

