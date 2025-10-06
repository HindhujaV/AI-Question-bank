#!/usr/bin/env python3
"""
Setup script for AI Question Paper Generator Mobile Apps
"""

import os
import sys
import subprocess
import platform

def print_header():
    print("=" * 60)
    print("AI Question Paper Generator - Mobile Apps Setup")
    print("=" * 60)

def check_requirements():
    """Check if required tools are installed"""
    print("\n🔍 Checking requirements...")
    
    requirements = {
        "Node.js": "node --version",
        "npm": "npm --version",
        "React Native CLI": "npx react-native --version",
        "Flutter": "flutter --version",
        "Android SDK": "adb version",
        "Xcode": "xcodebuild -version"
    }
    
    missing_tools = []
    
    for tool, command in requirements.items():
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ {tool}: {result.stdout.strip().split()[0] if result.stdout.strip() else 'Installed'}")
            else:
                print(f"❌ {tool}: Not found")
                missing_tools.append(tool)
        except:
            print(f"❌ {tool}: Not found")
            missing_tools.append(tool)
    
    if missing_tools:
        print(f"\n⚠️  Missing tools: {', '.join(missing_tools)}")
        print("Please install the missing tools before proceeding.")
        return False
    
    return True

def setup_react_native():
    """Setup React Native app"""
    print("\n📱 Setting up React Native app...")
    
    try:
        os.chdir("react_native")
        
        # Install dependencies
        print("Installing npm dependencies...")
        subprocess.run(["npm", "install"], check=True)
        
        # iOS setup (if on macOS)
        if platform.system() == "Darwin":
            print("Setting up iOS dependencies...")
            subprocess.run(["cd", "ios", "&&", "pod", "install"], shell=True)
        
        print("✅ React Native setup completed")
        os.chdir("..")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ React Native setup failed: {e}")
        os.chdir("..")
        return False

def setup_flutter():
    """Setup Flutter app"""
    print("\n📱 Setting up Flutter app...")
    
    try:
        os.chdir("flutter")
        
        # Get Flutter dependencies
        print("Getting Flutter dependencies...")
        subprocess.run(["flutter", "pub", "get"], check=True)
        
        print("✅ Flutter setup completed")
        os.chdir("..")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Flutter setup failed: {e}")
        os.chdir("..")
        return False

def setup_android_native():
    """Setup Android native app"""
    print("\n📱 Setting up Android native app...")
    
    try:
        os.chdir("android_native")
        
        # Build project
        print("Building Android project...")
        subprocess.run(["./gradlew", "assembleDebug"], check=True)
        
        print("✅ Android native setup completed")
        os.chdir("..")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Android native setup failed: {e}")
        os.chdir("..")
        return False

def create_environment_files():
    """Create environment configuration files"""
    print("\n⚙️  Creating environment files...")
    
    # React Native environment
    env_react = """# React Native Environment Configuration
REACT_NATIVE_API_URL=http://localhost:8000
REACT_NATIVE_APP_NAME=AI Question Paper Generator
REACT_NATIVE_APP_VERSION=1.0.0
"""
    
    with open("react_native/.env", "w") as f:
        f.write(env_react)
    
    # Flutter environment
    env_flutter = """# Flutter Environment Configuration
API_BASE_URL=http://localhost:8000
APP_NAME=AI Question Paper Generator
APP_VERSION=1.0.0
"""
    
    with open("flutter/.env", "w") as f:
        f.write(env_flutter)
    
    print("✅ Environment files created")

def create_run_scripts():
    """Create run scripts for each platform"""
    print("\n🚀 Creating run scripts...")
    
    # React Native run script
    run_react = """#!/bin/bash
# React Native Run Script
echo "Starting React Native app..."
cd react_native
npm start
"""
    
    with open("run_react_native.sh", "w") as f:
        f.write(run_react)
    
    # Flutter run script
    run_flutter = """#!/bin/bash
# Flutter Run Script
echo "Starting Flutter app..."
cd flutter
flutter run
"""
    
    with open("run_flutter.sh", "w") as f:
        f.write(run_flutter)
    
    # Make scripts executable
    if platform.system() != "Windows":
        os.chmod("run_react_native.sh", 0o755)
        os.chmod("run_flutter.sh", 0o755)
    
    print("✅ Run scripts created")

def main():
    """Main setup function"""
    print_header()
    
    # Check requirements
    if not check_requirements():
        print("\n❌ Please install missing requirements first")
        sys.exit(1)
    
    # Setup each platform
    setups = [
        ("React Native", setup_react_native),
        ("Flutter", setup_flutter),
        ("Android Native", setup_android_native),
    ]
    
    successful_setups = []
    
    for name, setup_func in setups:
        if setup_func():
            successful_setups.append(name)
    
    # Create environment files
    create_environment_files()
    
    # Create run scripts
    create_run_scripts()
    
    print("\n" + "=" * 60)
    print("🎉 Mobile Apps Setup Completed!")
    print("=" * 60)
    
    print(f"\n✅ Successfully set up: {', '.join(successful_setups)}")
    
    print("\n📱 Next Steps:")
    print("1. Ensure the backend API is running on http://localhost:8000")
    print("2. Choose your preferred mobile platform")
    print("3. Run the appropriate setup commands:")
    
    if "React Native" in successful_setups:
        print("   • React Native: cd react_native && npm start")
    if "Flutter" in successful_setups:
        print("   • Flutter: cd flutter && flutter run")
    if "Android Native" in successful_setups:
        print("   • Android: cd android_native && ./gradlew assembleDebug")
    
    print("\n📚 Documentation:")
    print("• Mobile Apps README: mobile_apps/README.md")
    print("• Backend API Docs: http://localhost:8000/docs")
    print("• Platform-specific docs in each app directory")

if __name__ == "__main__":
    main()
