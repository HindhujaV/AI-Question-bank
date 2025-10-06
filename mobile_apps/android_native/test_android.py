#!/usr/bin/env python3
"""
Test Android project for errors
"""

import os
import re

def check_android_errors():
    """Check for common Android project errors"""
    print("Checking Android project for errors...")
    
    android_path = "mobile_apps/android_native"
    errors = []
    
    # Check build.gradle
    build_gradle_path = os.path.join(android_path, "app/build.gradle")
    if os.path.exists(build_gradle_path):
        with open(build_gradle_path, 'r') as f:
            content = f.read()
            
        # Check for common issues
        if 'compile ' in content:
            errors.append("Found 'compile' instead of 'implementation' in build.gradle")
        
        if 'compose true' not in content:
            errors.append("Compose not enabled in build.gradle")
            
        if 'kotlinCompilerExtensionVersion' not in content:
            errors.append("Missing Compose compiler version")
    
    # Check MainActivity.kt
    main_activity_path = os.path.join(android_path, "app/src/main/java/com/example/aiquestionpapergenerator/MainActivity.kt")
    if os.path.exists(main_activity_path):
        with open(main_activity_path, 'r') as f:
            content = f.read()
            
        # Check for import issues
        if 'import androidx.compose' not in content:
            errors.append("Missing Compose imports in MainActivity")
    
    # Check HomeScreen.kt
    home_screen_path = os.path.join(android_path, "app/src/main/java/com/example/aiquestionpapergenerator/ui/screens/HomeScreen.kt")
    if os.path.exists(home_screen_path):
        with open(home_screen_path, 'r') as f:
            content = f.read()
            
        # Check for missing imports
        if 'import androidx.compose.material3' not in content:
            errors.append("Missing Material3 imports in HomeScreen")
    
    # Check AndroidManifest.xml
    manifest_path = os.path.join(android_path, "app/src/main/AndroidManifest.xml")
    if os.path.exists(manifest_path):
        with open(manifest_path, 'r') as f:
            content = f.read()
            
        if 'android:usesCleartextTraffic="true"' not in content:
            errors.append("Missing cleartext traffic permission for local development")
    
    return errors

def main():
    """Main function"""
    print("Android Project Error Checker")
    print("=" * 40)
    
    errors = check_android_errors()
    
    if errors:
        print(f"Found {len(errors)} potential errors:")
        for i, error in enumerate(errors, 1):
            print(f"{i}. {error}")
    else:
        print("No obvious errors found in Android project structure")
    
    return len(errors) == 0

if __name__ == "__main__":
    main()
