"""
Run the Agent Search System Web Interface
"""
import subprocess
import sys
import os

def main():
    print("🚀 Starting Agent Search System Web Interface...")
    print("=" * 60)

    # Check if Flask is installed
    try:
        import flask
        print("✅ Flask is installed")
    except ImportError:
        print("❌ Flask not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "flask==2.3.0"])
        print("✅ Flask installed")

    # Check if other dependencies are installed
    try:
        import requests, numpy, sklearn, bs4
        print("✅ All dependencies ready")
    except ImportError:
        print("❌ Missing dependencies. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed")

    print("\n🌐 Starting web server...")
    print("📱 Open your browser to: http://localhost:5000")
    print("❌ Press Ctrl+C to stop the server")
    print("=" * 60)

    # Run the web app
    os.system("python web_app.py")

if __name__ == "__main__":
    main()
