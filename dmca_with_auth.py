#!/usr/bin/env python3
"""
DMCA Automation Tool with Google Authentication
Handles sign-in process if needed
"""

import csv
import time
import os
from dmca_automation import DMCAFormAutomator

class DMCAWithAuth(DMCAFormAutomator):
    def __init__(self, headless=False, chrome_profile=None):
        super().__init__(headless, chrome_profile)
        self.auth_handled = False
    
    def check_and_handle_auth(self):
        """Check if user is signed in and handle authentication if needed."""
        try:
            print("🔐 Checking Google sign-in status...")
            
            # Navigate to Google account page to check sign-in status
            self.driver.get("https://myaccount.google.com/")
            time.sleep(3)
            
            # Check if we're signed in by looking for user info
            page_source = self.driver.page_source.lower()
            
            if "niko.tecx@gmail.com" in page_source:
                print("✅ Already signed in with niko.tecx@gmail.com")
                self.auth_handled = True
                return True
            elif "sign in" in page_source or "signin" in page_source:
                print("⚠️  Not signed in - you'll need to authenticate manually")
                self.handle_manual_auth()
                return True
            else:
                print("❓ Could not determine sign-in status")
                return False
                
        except Exception as e:
            print(f"❌ Error checking authentication: {e}")
            return False
    
    def handle_manual_auth(self):
        """Guide user through manual authentication."""
        print("\n" + "="*60)
        print("🔐 MANUAL AUTHENTICATION REQUIRED")
        print("="*60)
        print("The browser is now open. Please:")
        print("1. Sign in with your niko.tecx@gmail.com account if prompted")
        print("2. Complete any 2FA/verification if required")
        print("3. Make sure you're signed in to Google")
        print("4. Navigate to the DMCA form when ready")
        print("\nThe tool will continue automatically once you're signed in.")
        print("="*60)
        
        # Wait for user to complete authentication
        while not self.auth_handled:
            try:
                user_input = input("\nPress ENTER when you've completed sign-in, or type 'skip' to continue anyway: ").strip().lower()
                
                if user_input == 'skip':
                    print("⏭️  Skipping authentication check")
                    self.auth_handled = True
                    break
                elif user_input == '':
                    # Check if now signed in
                    try:
                        self.driver.get("https://myaccount.google.com/")
                        time.sleep(2)
                        page_source = self.driver.page_source.lower()
                        
                        if "niko.tecx@gmail.com" in page_source:
                            print("✅ Great! You're now signed in")
                            self.auth_handled = True
                        else:
                            print("⚠️  Still not seeing sign-in confirmation. Try again or type 'skip'")
                    except:
                        print("⚠️  Could not verify sign-in status")
                        
            except KeyboardInterrupt:
                print("\n👋 Authentication cancelled")
                return False
    
    def navigate_to_form(self):
        """Navigate to DMCA form with authentication check."""
        # First check authentication
        if not self.auth_handled:
            if not self.check_and_handle_auth():
                print("❌ Authentication check failed")
                return False
        
        # Now navigate to the form
        return super().navigate_to_form()
    
    def process_dmca_requests(self, csv_file):
        """Process DMCA requests with authentication handling."""
        # Load CSV data
        dmca_data_list = self.load_csv_data(csv_file)
        if not dmca_data_list:
            return False
        
        # Setup WebDriver
        if not self.setup_driver():
            return False
        
        try:
            # Check authentication first
            if not self.check_and_handle_auth():
                print("❌ Authentication failed - cannot proceed")
                return False
            
            # Process each record
            for i, dmca_data in enumerate(dmca_data_list, 1):
                print(f"\n📋 Processing record {i}/{len(dmca_data_list)}")
                
                # Navigate to form
                if not self.navigate_to_form():
                    print("⚠️  Skipping this record due to navigation error")
                    continue
                
                # Fill form
                if not self.fill_dmca_form(dmca_data):
                    print("⚠️  Could not fill form fields")
                
                # Wait for manual confirmation
                action = self.wait_for_manual_confirmation()
                
                if action == 'quit':
                    print("👋 Exiting as requested")
                    break
                elif action == 'continue':
                    print("➡️  Continuing to next record")
                    continue
                elif action == 'submit':
                    if self.submit_form():
                        print("✅ Record processed successfully")
                    else:
                        print("⚠️  Record may not have been submitted")
                
                # Small delay between requests
                time.sleep(2)
                
        except KeyboardInterrupt:
            print("\n⏹️  Process interrupted by user")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
        finally:
            self.cleanup()
        
        return True

def main():
    """Main function for DMCA with authentication."""
    import argparse
    
    parser = argparse.ArgumentParser(description='DMCA Automation Tool with Google Authentication')
    parser.add_argument('csv_file', help='CSV file containing DMCA data')
    parser.add_argument('--headless', action='store_true', help='Run browser in headless mode')
    parser.add_argument('--chrome-profile', help='Chrome profile name to use (e.g., "Profile 1", "Default")')
    
    args = parser.parse_args()
    
    automator = DMCAWithAuth(headless=args.headless, chrome_profile=args.chrome_profile)
    automator.process_dmca_requests(args.csv_file)

if __name__ == "__main__":
    main()
