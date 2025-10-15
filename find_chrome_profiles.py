#!/usr/bin/env python3
"""
Helper script to find Chrome profiles on macOS
"""

import os
import json
import glob

def find_chrome_profiles():
    """Find available Chrome profiles."""
    print("🔍 Searching for Chrome profiles...")
    
    # Chrome profile directory on macOS
    chrome_dir = os.path.expanduser("~/Library/Application Support/Google/Chrome")
    
    if not os.path.exists(chrome_dir):
        print("❌ Chrome directory not found")
        return []
    
    # Look for profile directories
    profile_dirs = []
    
    # Check for Default profile
    default_dir = os.path.join(chrome_dir, "Default")
    if os.path.exists(default_dir):
        profile_dirs.append(default_dir)
    
    # Check for numbered profiles
    profile_dirs.extend(glob.glob(os.path.join(chrome_dir, "Profile *")))
    
    # Also check for any directory that might be a profile
    for item in os.listdir(chrome_dir):
        item_path = os.path.join(chrome_dir, item)
        if os.path.isdir(item_path) and item not in ['Default', 'System Profile']:
            # Check if it looks like a profile directory
            prefs_file = os.path.join(item_path, "Preferences")
            if os.path.exists(prefs_file):
                profile_dirs.append(item_path)
    
    profiles = []
    
    for profile_dir in profile_dirs:
        profile_name = os.path.basename(profile_dir)
        
        # Try to get profile info
        preferences_file = os.path.join(profile_dir, "Preferences")
        if os.path.exists(preferences_file):
            try:
                with open(preferences_file, 'r') as f:
                    prefs = json.load(f)
                    
                profile_info = {
                    'name': profile_name,
                    'path': profile_dir,
                    'email': 'Unknown'
                }
                
                # Try to extract email from preferences
                email = 'Unknown'
                
                # Method 1: Check profile info cache
                if 'profile' in prefs:
                    profile_data = prefs['profile']
                    if 'info_cache' in profile_data:
                        info_cache = profile_data['info_cache']
                        if profile_name in info_cache:
                            email = info_cache[profile_name].get('user_name', 'Unknown')
                
                # Method 2: Check account info
                if email == 'Unknown' and 'account_info' in prefs:
                    account_info = prefs['account_info']
                    if isinstance(account_info, dict):
                        for account_id, account_data in account_info.items():
                            if isinstance(account_data, dict) and 'email' in account_data:
                                email = account_data['email']
                                break
                    elif isinstance(account_info, list):
                        for account_data in account_info:
                            if isinstance(account_data, dict) and 'email' in account_data:
                                email = account_data['email']
                                break
                
                # Method 3: Check for email in various places
                if email == 'Unknown':
                    # Look for email patterns in the entire preferences
                    prefs_str = json.dumps(prefs)
                    import re
                    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
                    emails = re.findall(email_pattern, prefs_str)
                    if emails:
                        # Find the most likely email (not system emails)
                        for found_email in emails:
                            if not any(system in found_email.lower() for system in ['localhost', 'example', 'test', 'chrome']):
                                email = found_email
                                break
                
                profile_info['email'] = email
                
                profiles.append(profile_info)
                
            except Exception as e:
                print(f"⚠️  Could not read preferences for {profile_name}: {e}")
    
    return profiles

def main():
    """Main function to list Chrome profiles."""
    profiles = find_chrome_profiles()
    
    if not profiles:
        print("❌ No Chrome profiles found")
        return
    
    print(f"\n✅ Found {len(profiles)} Chrome profile(s):")
    print("=" * 60)
    
    for i, profile in enumerate(profiles, 1):
        print(f"{i}. Profile Name: {profile['name']}")
        print(f"   Email: {profile['email']}")
        print(f"   Path: {profile['path']}")
        print()
    
    print("Usage examples:")
    print("python dmca_automation.py demo_dmca_data.csv --chrome-profile 'Profile 1'")
    print("python dmca_automation.py demo_dmca_data.csv --chrome-profile 'Default'")

if __name__ == "__main__":
    main()
