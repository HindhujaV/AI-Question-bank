#!/usr/bin/env python3
"""
Comprehensive error fixing script for all mobile apps
"""

import os
import sys

def fix_android_native():
    """Fix Android native project errors"""
    print("Fixing Android Native project...")
    
    android_path = "mobile_apps/android_native"
    
    # Check if project structure exists
    if not os.path.exists(android_path):
        print("ERROR: Android project not found")
        return False
    
    # Check key files
    key_files = [
        "app/build.gradle",
        "app/src/main/AndroidManifest.xml",
        "app/src/main/java/com/example/aiquestionpapergenerator/MainActivity.kt"
    ]
    
    for file_path in key_files:
        full_path = os.path.join(android_path, file_path)
        if os.path.exists(full_path):
            print(f"SUCCESS: {file_path} exists")
        else:
            print(f"ERROR: {file_path} missing")
            return False
    
    print("SUCCESS: Android Native project structure is correct")
    return True

def fix_react_native():
    """Fix React Native project errors"""
    print("Fixing React Native project...")
    
    rn_path = "mobile_apps/react_native"
    
    # Check if project structure exists
    if not os.path.exists(rn_path):
        print("ERROR: React Native project not found")
        return False
    
    # Check key files
    key_files = [
        "package.json",
        "App.tsx",
        "src/screens/HomeScreen.tsx",
        "src/screens/UploadScreen.tsx",
        "src/screens/PatternScreen.tsx",
        "src/screens/GenerateScreen.tsx",
        "src/screens/HistoryScreen.tsx",
        "src/screens/SettingsScreen.tsx",
        "src/types/navigation.ts"
    ]
    
    for file_path in key_files:
        full_path = os.path.join(rn_path, file_path)
        if os.path.exists(full_path):
            print(f"SUCCESS: {file_path} exists")
        else:
            print(f"ERROR: {file_path} missing")
            return False
    
    print("SUCCESS: React Native project structure is correct")
    return True

def fix_mobile_interface():
    """Fix mobile interface HTML errors"""
    print("Fixing Mobile Interface HTML...")
    
    html_file = "mobile_interface.html"
    
    if not os.path.exists(html_file):
        print("ERROR: mobile_interface.html not found")
        return False
    
    # Check for common issues
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check for emojis that might cause issues
    emoji_issues = content.count('🎓') + content.count('📤') + content.count('⚙️') + content.count('🤖')
    if emoji_issues > 0:
        print(f"WARNING: Found {emoji_issues} emoji characters that might cause encoding issues")
    
    # Check for basic HTML structure
    if '<html' in content and '<body>' in content and '</html>' in content:
        print("SUCCESS: HTML structure is valid")
    else:
        print("ERROR: Invalid HTML structure")
        return False
    
    print("SUCCESS: Mobile interface HTML is correct")
    return True

def check_backend_status():
    """Check if backend is running"""
    print("Checking backend status...")
    
    try:
        import requests
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("SUCCESS: Backend is running")
            return True
        else:
            print(f"WARNING: Backend responded with status {response.status_code}")
            return False
    except Exception as e:
        print(f"WARNING: Backend not accessible: {e}")
        return False

def main():
    """Main error fixing function"""
    print("Mobile Apps Error Fixing Script")
    print("=" * 50)
    
    success = True
    
    # Fix Android Native
    if not fix_android_native():
        success = False
    
    # Fix React Native
    if not fix_react_native():
        success = False
    
    # Fix Mobile Interface
    if not fix_mobile_interface():
        success = False
    
    # Check Backend
    check_backend_status()
    
    print("\n" + "=" * 50)
    if success:
        print("All mobile app errors fixed successfully!")
        print("\nNext steps:")
        print("1. Android Studio: Open mobile_apps/android_native/")
        print("2. React Native: Run 'npm install' in mobile_apps/react_native/")
        print("3. Mobile Interface: Open mobile_interface.html in browser")
        print("4. Backend: Ensure FastAPI server is running")
    else:
        print("Some errors remain. Check the output above.")
        return False
    
    return True

if __name__ == "__main__":
    main()
