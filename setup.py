"""
Setup script for LocalBiz Connect Pro
Helps users get started quickly
"""

import os
import sys


def create_env_file():
    """Create .env file from template"""
    if os.path.exists('.env'):
        print("✅ .env file already exists")
        return
    
    print("📝 Creating .env file...")
    
    api_key = input("\n🔑 Enter your Google Maps API Key (or press Enter to skip): ").strip()
    
    env_content = f"""# Google Maps API Configuration
GOOGLE_MAPS_API_KEY={api_key if api_key else 'your_google_maps_api_key_here'}

# Application Configuration
FLASK_ENV=development
FLASK_DEBUG=1

# Optional: Customize these
YOUR_NAME=Ilya Movshin
YOUR_TITLE=IT Student & Web Developer
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ .env file created!")
    
    if not api_key:
        print("\n⚠️  Remember to add your Google Maps API Key to the .env file")
        print("   Get one from: https://console.cloud.google.com/apis/credentials")


def check_dependencies():
    """Check if dependencies are installed"""
    print("\n📦 Checking dependencies...")
    
    try:
        import flask
        import googlemaps
        import requests
        import bs4
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e.name}")
        print("\n💡 Install dependencies with:")
        print("   pip install -r requirements.txt")
        return False


def setup():
    """Run setup wizard"""
    print("=" * 60)
    print("🚀 LocalBiz Connect Pro - Setup Wizard")
    print("=" * 60)
    
    # Create .env file
    create_env_file()
    
    # Check dependencies
    deps_ok = check_dependencies()
    
    print("\n" + "=" * 60)
    print("✨ Setup Complete!")
    print("=" * 60)
    
    if deps_ok:
        print("\n🎉 You're ready to go! Run the app with:")
        print("   python app.py")
        print("\n📊 Then open: http://localhost:5000")
    else:
        print("\n⚠️  Install dependencies first, then run:")
        print("   python app.py")
    
    print("\n📖 For more info, see README.md")
    print("=" * 60)


if __name__ == '__main__':
    setup()

