#!/usr/bin/env python3
"""
Test script to demonstrate the DMCA automation tool
Shows form filling without requiring manual interaction
"""

import sys
import time
from dmca_automation import DMCAFormAutomator

def test_form_filling():
    """Test the form filling functionality."""
    print("🧪 Testing DMCA Form Automation Tool")
    print("=" * 50)
    
    # Initialize the automator
    automator = DMCAFormAutomator(headless=False)  # Show browser for demo
    
    # Load demo data
    dmca_data_list = automator.load_csv_data("demo_dmca_data.csv")
    if not dmca_data_list:
        print("❌ Could not load demo data")
        return False
    
    # Setup WebDriver
    if not automator.setup_driver():
        print("❌ Could not setup WebDriver")
        return False
    
    try:
        # Test with first record only
        dmca_data = dmca_data_list[0]
        print(f"\n📋 Testing with first record:")
        print(f"   Copyright Holder: {dmca_data['copyright_holder']}")
        print(f"   Contact Email: {dmca_data['contact_email']}")
        print(f"   Infringing URL: {dmca_data['infringing_url']}")
        
        # Navigate to form
        if not automator.navigate_to_form():
            print("❌ Could not navigate to form")
            return False
        
        # Fill form
        print("\n📝 Attempting to fill form fields...")
        filled_fields = automator.fill_dmca_form(dmca_data)
        
        if filled_fields:
            print("✅ Form filling completed!")
            print("\n🔍 Browser window should be open showing the filled form")
            print("   You can manually review and test the form")
            
            # Wait a bit for user to see the form
            print("\n⏳ Keeping browser open for 30 seconds for review...")
            time.sleep(30)
        else:
            print("⚠️  No fields were filled - form structure may have changed")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        return False
    finally:
        automator.cleanup()
        print("\n🧹 Test completed and browser closed")

if __name__ == "__main__":
    test_form_filling()
