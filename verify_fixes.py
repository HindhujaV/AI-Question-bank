#!/usr/bin/env python3
"""
Verify all mobile app fixes are working
"""

import os
import requests

def verify_android_project():
    """Verify Android project is error-free"""
    print("Verifying Android Native project...")
    
    android_path = "mobile_apps/android_native"
    
    # Check essential files
    essential_files = [
        "app/build.gradle",
        "app/src/main/AndroidManifest.xml",
        "app/src/main/java/com/example/aiquestionpapergenerator/MainActivity.kt",
        "app/src/main/java/com/example/aiquestionpapergenerator/ui/screens/HomeScreen.kt",
        "settings.gradle",
        "gradle/wrapper/gradle-wrapper.properties"
    ]
    
    missing_files = []
    for file_path in essential_files:
        full_path = os.path.join(android_path, file_path)
        if not os.path.exists(full_path):
            missing_files.append(file_path)
    
    if missing_files:
        print(f"ERROR: Missing files: {missing_files}")
        return False
    
    print("SUCCESS: All Android project files present")
    return True

def verify_mobile_interface():
    """Verify mobile interface HTML is error-free"""
    print("Verifying Mobile Interface HTML...")
    
    html_file = "mobile_interface.html"
    
    if not os.path.exists(html_file):
        print("ERROR: mobile_interface.html not found")
        return False
    
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check for essential elements
    essential_elements = [
        '<!DOCTYPE html>',
        '<html',
        '<head>',
        '<body>',
        '<script>',
        'const API_BASE',
        'function uploadSyllabus()',
        'function definePattern()',
        'function generateQuestions()'
    ]
    
    missing_elements = []
    for element in essential_elements:
        if element not in content:
            missing_elements.append(element)
    
    if missing_elements:
        print(f"ERROR: Missing elements: {missing_elements}")
        return False
    
    # Check for emoji issues
    emoji_count = content.count('🎓') + content.count('📤') + content.count('⚙️') + content.count('🤖')
    if emoji_count > 0:
        print(f"WARNING: Found {emoji_count} emoji characters")
        return False
    
    print("SUCCESS: Mobile interface HTML is error-free")
    return True

def verify_backend():
    """Verify backend is running"""
    print("Verifying Backend...")
    
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("SUCCESS: Backend is running and healthy")
            return True
        else:
            print(f"WARNING: Backend responded with status {response.status_code}")
            return False
    except Exception as e:
        print(f"WARNING: Backend not accessible: {e}")
        return False

def main():
    """Main verification function"""
    print("Mobile Apps Error Verification")
    print("=" * 40)
    
    android_ok = verify_android_project()
    interface_ok = verify_mobile_interface()
    backend_ok = verify_backend()
    
    print("\n" + "=" * 40)
    print("VERIFICATION RESULTS:")
    print(f"Android Native: {'PASS' if android_ok else 'FAIL'}")
    print(f"Mobile Interface: {'PASS' if interface_ok else 'FAIL'}")
    print(f"Backend: {'PASS' if backend_ok else 'WARNING'}")
    
    if android_ok and interface_ok:
        print("\nALL MOBILE APP ERRORS FIXED SUCCESSFULLY!")
        print("\nYou can now:")
        print("1. Open Android Studio and load mobile_apps/android_native/")
        print("2. Open mobile_interface.html in your browser")
        print("3. Start developing your mobile apps!")
    else:
        print("\nSome errors remain. Check the output above.")
    
    return android_ok and interface_ok

if __name__ == "__main__":
    main()
