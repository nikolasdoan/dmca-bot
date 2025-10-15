#!/usr/bin/env python3
"""
Google DMCA Form Automation Tool
Semi-automated tool to fill Google DMCA takedown forms with CSV data.
Requires manual confirmation before submission for legal compliance.
"""

import csv
import time
import json
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import argparse
import sys


class DMCAFormAutomator:
    def __init__(self, headless=False, chrome_profile=None):
        """Initialize the automation tool with Chrome WebDriver."""
        self.driver = None
        self.headless = headless
        self.chrome_profile = chrome_profile
        self.form_url = "https://reportcontent.google.com/forms/dmca_search"
        
    def setup_driver(self):
        """Set up Chrome WebDriver with appropriate options."""
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument("--headless")
        
        # Specify Chrome binary path for macOS
        chrome_options.binary_location = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        
        # Use specific Chrome profile if provided
        if self.chrome_profile:
            # Use a different approach - create a separate user data directory
            import tempfile
            temp_user_data_dir = tempfile.mkdtemp(prefix="chrome_automation_")
            
            chrome_options.add_argument(f"--user-data-dir={temp_user_data_dir}")
            chrome_options.add_argument(f"--profile-directory={self.chrome_profile}")
            
            # Copy essential profile files
            import shutil
            original_profile_dir = os.path.expanduser(f"~/Library/Application Support/Google/Chrome/{self.chrome_profile}")
            
            if os.path.exists(original_profile_dir):
                # Create the profile directory in temp location
                temp_profile_dir = os.path.join(temp_user_data_dir, self.chrome_profile)
                os.makedirs(temp_profile_dir, exist_ok=True)
                
                # Copy essential files (not the entire directory to avoid locks)
                essential_files = ['Preferences', 'Secure Preferences', 'Login Data', 'Web Data']
                for file_name in essential_files:
                    src_file = os.path.join(original_profile_dir, file_name)
                    if os.path.exists(src_file):
                        dst_file = os.path.join(temp_profile_dir, file_name)
                        try:
                            shutil.copy2(src_file, dst_file)
                        except (PermissionError, OSError):
                            # Skip files that are locked
                            pass
                
                print(f"🔐 Using Chrome profile: {self.chrome_profile}")
                print(f"📁 Temporary user data directory: {temp_user_data_dir}")
            else:
                print(f"⚠️  Profile directory not found: {original_profile_dir}")
                print("🔄 Falling back to default profile behavior")
        
        # Add options to avoid detection
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        try:
            # Use webdriver-manager to automatically handle ChromeDriver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            print("✅ Chrome WebDriver initialized successfully")
            return True
        except Exception as e:
            print(f"❌ Error initializing Chrome WebDriver: {e}")
            print("Please ensure Google Chrome is installed")
            return False
    
    def load_csv_data(self, csv_file):
        """Load DMCA data from CSV file."""
        try:
            with open(csv_file, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                data = list(reader)
                print(f"✅ Loaded {len(data)} records from {csv_file}")
                return data
        except FileNotFoundError:
            print(f"❌ CSV file not found: {csv_file}")
            return None
        except Exception as e:
            print(f"❌ Error reading CSV file: {e}")
            return None
    
    def navigate_to_form(self):
        """Navigate to the Google DMCA form."""
        try:
            print("🌐 Navigating to Google DMCA form...")
            self.driver.get(self.form_url)
            
            # Wait for page to load
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "form"))
            )
            print("✅ Successfully loaded DMCA form")
            return True
        except TimeoutException:
            print("❌ Timeout waiting for form to load")
            return False
        except Exception as e:
            print(f"❌ Error navigating to form: {e}")
            return False
    
    def fill_form_field(self, field_selector, value, field_type="text"):
        """Fill a form field with the given value."""
        try:
            element = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, field_selector))
            )
            
            if field_type == "text" or field_type == "textarea":
                element.clear()
                element.send_keys(value)
            elif field_type == "checkbox":
                if value.lower() in ['true', 'yes', '1']:
                    if not element.is_selected():
                        element.click()
            elif field_type == "radio":
                element.click()
                
            print(f"✅ Filled field: {field_selector}")
            return True
        except TimeoutException:
            print(f"⚠️  Field not found or not clickable: {field_selector}")
            return False
        except Exception as e:
            print(f"❌ Error filling field {field_selector}: {e}")
            return False
    
    def fill_dmca_form(self, dmca_data):
        """Fill the DMCA form with provided data."""
        print("📝 Starting to fill DMCA form...")
        
        # Field mappings based on Google Forms structure
        field_mappings = {
            # Personal Information Section - try multiple selector strategies
            'first_name': ['input[aria-label*="First name"]', 'input[name*="entry."][aria-label*="First"]', 'input[type="text"]'],
            'last_name': ['input[aria-label*="Last name"]', 'input[name*="entry."][aria-label*="Last"]', 'input[type="text"]'],
            'company_name': ['input[aria-label*="Company Name"]', 'input[name*="entry."][aria-label*="Company"]', 'input[type="text"]'],
            
            # Copyright Work Description
            'work_description': ['textarea[aria-label*="Enter your description here"]', 'textarea[name*="entry."]', 'textarea'],
            
            # Live Event Radio Button (Yes/No)
            'live_event_yes': ['input[type="radio"][value*="Yes"]', 'input[name*="entry."][value*="Yes"]'],
            'live_event_no': ['input[type="radio"][value*="No"]', 'input[name*="entry."][value*="No"]'],
            
            # URLs Section
            'authorized_example_urls': ['textarea[aria-label*="Enter your examples here"]', 'textarea[name*="entry."]', 'textarea'],
            'infringing_urls': ['textarea[aria-label*="Enter your URL(s) here"]', 'textarea[name*="entry."]', 'textarea'],
            
            # Sworn Statements (checkboxes) - these are required and need to be checked
            'good_faith_belief': ['input[type="checkbox"]', 'input[name*="entry."][type="checkbox"]'],
            'accurate_information': ['input[type="checkbox"]', 'input[name*="entry."][type="checkbox"]'],
            'lumen_understanding': ['input[type="checkbox"]', 'input[name*="entry."][type="checkbox"]'],
            
            # Signature Section
            'signature': ['input[aria-label*="Signature"]', 'input[name*="entry."][aria-label*="Signature"]', 'input[type="text"]'],
            'signature_date': ['input[aria-label*="Select a date"]', 'input[type="date"]', 'input[name*="entry."]']
        }
        
        filled_fields = 0
        
        # Try to fill each field
        for field_name, selectors in field_mappings.items():
            if field_name in dmca_data and dmca_data[field_name]:
                # Try each selector strategy until one works
                field_filled = False
                for selector in selectors:
                    if self.fill_form_field(selector, dmca_data[field_name]):
                        filled_fields += 1
                        field_filled = True
                        break
                if not field_filled:
                    print(f"⚠️  Could not fill field: {field_name}")
        
        # Handle special cases that don't require CSV data
        special_cases_filled = 0
        
        # Always check the three required sworn statement checkboxes
        required_checkboxes = [
            'good_faith_belief',
            'accurate_information', 
            'lumen_understanding'
        ]
        
        for checkbox_field in required_checkboxes:
            if checkbox_field in field_mappings:
                selectors = field_mappings[checkbox_field]
                checkbox_filled = False
                for selector in selectors:
                    if self.fill_form_field(selector, "true", "checkbox"):
                        special_cases_filled += 1
                        checkbox_filled = True
                        break
                if not checkbox_filled:
                    print(f"⚠️  Could not fill checkbox: {checkbox_field}")
        
        # Set today's date for signature date (since Oct 9, 2025 was invalid)
        if 'signature_date' in field_mappings:
            from datetime import date
            today = date.today().strftime("%b %d, %Y")
            selectors = field_mappings['signature_date']
            date_filled = False
            for selector in selectors:
                if self.fill_form_field(selector, today):
                    special_cases_filled += 1
                    date_filled = True
                    break
            if not date_filled:
                print(f"⚠️  Could not fill signature date field")
        
        print(f"✅ Filled {filled_fields} CSV fields and {special_cases_filled} special fields")
        return filled_fields > 0
    
    def wait_for_manual_confirmation(self):
        """Wait for user to manually review and confirm submission."""
        print("\n" + "="*60)
        print("🛑 MANUAL REVIEW REQUIRED")
        print("="*60)
        print("Please review the filled form in the browser window.")
        print("Make any necessary adjustments manually.")
        print("\nOptions:")
        print("1. Press ENTER when ready to submit")
        print("2. Type 'quit' and press ENTER to exit without submitting")
        print("3. Type 'continue' and press ENTER to proceed to next record")
        print("="*60)
        
        while True:
            user_input = input("\nYour choice: ").strip().lower()
            
            if user_input == 'quit':
                return 'quit'
            elif user_input == 'continue':
                return 'continue'
            elif user_input == '':
                return 'submit'
            else:
                print("Please enter a valid option (ENTER, 'quit', or 'continue')")
    
    def submit_form(self):
        """Submit the filled form."""
        try:
            # Look for submit button (selector may need adjustment)
            submit_selectors = [
                'input[type="submit"]',
                'button[type="submit"]',
                'button:contains("Submit")',
                '[role="button"]:contains("Submit")'
            ]
            
            for selector in submit_selectors:
                try:
                    submit_button = WebDriverWait(self.driver, 3).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                    )
                    submit_button.click()
                    print("✅ Form submitted successfully")
                    return True
                except TimeoutException:
                    continue
            
            print("⚠️  Could not find submit button automatically")
            print("Please submit the form manually")
            return False
            
        except Exception as e:
            print(f"❌ Error submitting form: {e}")
            return False
    
    def process_dmca_requests(self, csv_file):
        """Process DMCA requests from CSV file."""
        # Load CSV data
        dmca_data_list = self.load_csv_data(csv_file)
        if not dmca_data_list:
            return False
        
        # Setup WebDriver
        if not self.setup_driver():
            return False
        
        try:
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
    
    def cleanup(self):
        """Clean up resources."""
        if self.driver:
            print("🧹 Cleaning up...")
            self.driver.quit()
    
    def create_sample_csv(self, filename="sample_dmca_data.csv"):
        """Create a sample CSV file with required fields."""
        sample_data = [
            {
                'first_name': 'John',
                'last_name': 'Smith',
                'company_name': 'Your Company Name',
                'work_description': 'Description of the copyrighted material being infringed',
                'live_event_no': 'true',
                'authorized_example_urls': 'https://yourcompany.com/original-content',
                'infringing_urls': 'https://example.com/infringing-content',
                'signature': 'John Smith'
            }
        ]
        
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            fieldnames = sample_data[0].keys()
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(sample_data)
        
        print(f"✅ Created sample CSV file: {filename}")


def main():
    parser = argparse.ArgumentParser(description='Google DMCA Form Automation Tool')
    parser.add_argument('csv_file', help='CSV file containing DMCA data')
    parser.add_argument('--headless', action='store_true', help='Run browser in headless mode')
    parser.add_argument('--chrome-profile', help='Chrome profile name to use (e.g., "Profile 1", "Default")')
    parser.add_argument('--create-sample', action='store_true', help='Create a sample CSV file and exit')
    
    args = parser.parse_args()
    
    if args.create_sample:
        automator = DMCAFormAutomator()
        automator.create_sample_csv()
        return
    
    automator = DMCAFormAutomator(headless=args.headless, chrome_profile=args.chrome_profile)
    automator.process_dmca_requests(args.csv_file)


if __name__ == "__main__":
    main()
