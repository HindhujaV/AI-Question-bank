#!/usr/bin/env python3
"""
Comprehensive error fixing for all mobile projects
"""

import os
import shutil

def fix_android_native_errors():
    """Fix Android native project errors"""
    print("Fixing Android Native project errors...")
    
    android_path = "mobile_apps/android_native"
    
    # Ensure all required directories exist
    required_dirs = [
        "app/src/main/java/com/example/aiquestionpapergenerator",
        "app/src/main/java/com/example/aiquestionpapergenerator/ui/screens",
        "app/src/main/java/com/example/aiquestionpapergenerator/ui/theme",
        "app/src/main/java/com/example/aiquestionpapergenerator/data/api",
        "app/src/main/java/com/example/aiquestionpapergenerator/data/models",
        "app/src/main/java/com/example/aiquestionpapergenerator/data/repository",
        "app/src/main/java/com/example/aiquestionpapergenerator/di",
        "app/src/main/res/values",
        "app/src/main/res/xml"
    ]
    
    for dir_path in required_dirs:
        full_path = os.path.join(android_path, dir_path)
        if not os.path.exists(full_path):
            os.makedirs(full_path, exist_ok=True)
            print(f"Created directory: {dir_path}")
    
    # Create missing __init__.py files for proper package structure
    init_files = [
        "app/src/main/java/com/example/aiquestionpapergenerator/__init__.py",
        "app/src/main/java/com/example/aiquestionpapergenerator/ui/__init__.py",
        "app/src/main/java/com/example/aiquestionpapergenerator/data/__init__.py"
    ]
    
    for init_file in init_files:
        full_path = os.path.join(android_path, init_file)
        if not os.path.exists(full_path):
            with open(full_path, 'w') as f:
                f.write("# Package marker\n")
            print(f"Created: {init_file}")
    
    print("SUCCESS: Android Native project structure fixed")
    return True

def fix_mobile_interface_errors():
    """Fix mobile interface HTML errors"""
    print("Fixing Mobile Interface HTML errors...")
    
    html_file = "mobile_interface.html"
    
    if not os.path.exists(html_file):
        print("ERROR: mobile_interface.html not found")
        return False
    
    # Read the current content
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix common HTML issues
    fixes_applied = 0
    
    # Ensure proper HTML structure
    if '<!DOCTYPE html>' not in content:
        content = '<!DOCTYPE html>\n' + content
        fixes_applied += 1
    
    # Ensure proper meta tags
    if 'charset="UTF-8"' not in content:
        content = content.replace('<head>', '<head>\n    <meta charset="UTF-8">')
        fixes_applied += 1
    
    # Ensure viewport meta tag
    if 'viewport' not in content:
        content = content.replace('<meta charset="UTF-8">', 
                                 '<meta charset="UTF-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1.0">')
        fixes_applied += 1
    
    # Fix any remaining emoji issues
    emoji_replacements = {
        '🎓': '',
        '📤': '',
        '⚙️': '',
        '🤖': '',
        '✅': 'SUCCESS:',
        '❌': 'ERROR:'
    }
    
    for emoji, replacement in emoji_replacements.items():
        if emoji in content:
            content = content.replace(emoji, replacement)
            fixes_applied += 1
    
    # Ensure proper JavaScript structure
    if 'const API_BASE' not in content:
        content = content.replace('<script>', 
                                 '<script>\n        const API_BASE = \'http://192.168.1.4:8000\';')
        fixes_applied += 1
    
    # Write the fixed content back
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"SUCCESS: Applied {fixes_applied} fixes to mobile interface HTML")
    return True

def create_android_gradle_wrapper():
    """Create proper Gradle wrapper files"""
    print("Creating Android Gradle wrapper...")
    
    android_path = "mobile_apps/android_native"
    
    # Create gradle wrapper properties
    gradle_wrapper_properties = """distributionBase=GRADLE_USER_HOME
distributionPath=wrapper/dists
distributionUrl=https\\://services.gradle.org/distributions/gradle-8.0-bin.zip
zipStoreBase=GRADLE_USER_HOME
zipStorePath=wrapper/dists
"""
    
    wrapper_props_path = os.path.join(android_path, "gradle/wrapper/gradle-wrapper.properties")
    os.makedirs(os.path.dirname(wrapper_props_path), exist_ok=True)
    
    with open(wrapper_props_path, 'w') as f:
        f.write(gradle_wrapper_properties)
    
    print("SUCCESS: Gradle wrapper properties created")
    return True

def create_android_settings_gradle():
    """Create settings.gradle file"""
    print("Creating Android settings.gradle...")
    
    android_path = "mobile_apps/android_native"
    
    settings_gradle_content = """pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}

rootProject.name = "AI Question Paper Generator"
include ':app'
"""
    
    settings_path = os.path.join(android_path, "settings.gradle")
    with open(settings_path, 'w') as f:
        f.write(settings_gradle_content)
    
    print("SUCCESS: settings.gradle created")
    return True

def main():
    """Main error fixing function"""
    print("Comprehensive Mobile Apps Error Fixer")
    print("=" * 50)
    
    success = True
    
    # Fix Android Native
    if not fix_android_native_errors():
        success = False
    
    # Create Android Gradle files
    if not create_android_gradle_wrapper():
        success = False
    
    if not create_android_settings_gradle():
        success = False
    
    # Fix Mobile Interface
    if not fix_mobile_interface_errors():
        success = False
    
    print("\n" + "=" * 50)
    if success:
        print("All mobile app errors fixed successfully!")
        print("\nNext steps:")
        print("1. Android Studio: Open mobile_apps/android_native/")
        print("2. Mobile Interface: Open mobile_interface.html in browser")
        print("3. Backend: Ensure FastAPI server is running")
    else:
        print("Some errors remain. Check the output above.")
        return False
    
    return True

if __name__ == "__main__":
    main()
