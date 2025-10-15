#!/usr/bin/env python3
"""
Setup script for DMCA Automation Tool
Installs dependencies and sets up ChromeDriver
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required Python packages."""
    print("📦 Installing Python dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Python dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def check_chrome():
    """Check if Google Chrome is installed."""
    print("🔍 Checking for Google Chrome...")
    
    # Check common Chrome installation paths
    chrome_paths = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",  # macOS
        "/usr/bin/google-chrome",  # Linux
        "/usr/bin/chromium-browser",  # Linux alternative
        "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",  # Windows
        "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe"  # Windows 32-bit
    ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            print("✅ Google Chrome found")
            return True
    
    print("⚠️  Google Chrome not found in common locations")
    print("Please ensure Google Chrome is installed:")
    print("- macOS: https://www.google.com/chrome/")
    print("- Windows: https://www.google.com/chrome/")
    print("- Linux: sudo apt-get install google-chrome-stable")
    return False

def create_sample_data():
    """Create sample CSV data file."""
    print("📝 Creating sample CSV file...")
    try:
        from dmca_automation import DMCAFormAutomator
        automator = DMCAFormAutomator()
        automator.create_sample_csv()
        print("✅ Sample CSV file created: sample_dmca_data.csv")
        return True
    except Exception as e:
        print(f"❌ Error creating sample CSV: {e}")
        return False

def main():
    """Main setup function."""
    print("🚀 Setting up DMCA Automation Tool...")
    print("=" * 50)
    
    # Install requirements
    if not install_requirements():
        print("❌ Setup failed: Could not install dependencies")
        return False
    
    # Check Chrome
    chrome_ok = check_chrome()
    
    # Create sample data
    if not create_sample_data():
        print("❌ Setup failed: Could not create sample data")
        return False
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed!")
    print("=" * 50)
    
    if chrome_ok:
        print("✅ Ready to use! Run: python dmca_automation.py your_data.csv")
    else:
        print("⚠️  Please install Google Chrome before using the tool")
    
    print("\nNext steps:")
    print("1. Edit sample_dmca_data.csv with your actual data")
    print("2. Run: python dmca_automation.py sample_dmca_data.csv")
    print("3. Review the filled form and confirm submission")
    
    return True

if __name__ == "__main__":
    main()
