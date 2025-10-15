#!/usr/bin/env python3
"""
Test script to verify Chrome profile usage
"""

from dmca_automation import DMCAFormAutomator

def test_profile():
    """Test that the correct Chrome profile is being used."""
    print("🧪 Testing Chrome Profile Usage")
    print("=" * 50)
    
    # Initialize with Default profile
    automator = DMCAFormAutomator(headless=False, chrome_profile="Default")
    
    # Setup WebDriver
    if not automator.setup_driver():
        print("❌ Could not setup WebDriver")
        return False
    
    try:
        # Navigate to a page that shows login status
        print("🌐 Navigating to Google account page...")
        automator.driver.get("https://myaccount.google.com/")
        
        # Wait for page to load
        import time
        time.sleep(3)
        
        # Check if we're signed in
        page_source = automator.driver.page_source.lower()
        
        if "niko.tecx@gmail.com" in page_source:
            print("✅ SUCCESS: Using correct profile with niko.tecx@gmail.com")
        elif "sign in" in page_source:
            print("⚠️  WARNING: Not signed in - may need to authenticate")
        else:
            print("❓ UNKNOWN: Could not determine sign-in status")
        
        # Keep browser open for inspection
        print("\n🔍 Browser is open for inspection...")
        print("   Check if you're signed in as niko.tecx@gmail.com")
        print("   Close the browser when done")
        
        # Wait for user to close browser manually
        input("Press ENTER when you've finished inspecting the browser...")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        return False
    finally:
        automator.cleanup()
        print("\n🧹 Test completed and browser closed")

if __name__ == "__main__":
    test_profile()
