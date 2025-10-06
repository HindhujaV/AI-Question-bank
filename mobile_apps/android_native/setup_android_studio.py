#!/usr/bin/env python3
"""
Setup script for Android Studio project
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_android_studio():
    """Check if Android Studio is installed"""
    print("🔍 Checking Android Studio installation...")
    
    # Common Android Studio paths
    possible_paths = [
        r"C:\Program Files\Android\Android Studio\bin\studio64.exe",
        r"C:\Program Files (x86)\Android\Android Studio\bin\studio64.exe",
        r"C:\Users\{}\AppData\Local\Android\Sdk".format(os.getenv('USERNAME', '')),
        r"C:\Android\Sdk"
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            print(f"✅ Found Android Studio at: {path}")
            return True
    
    print("❌ Android Studio not found. Please install Android Studio first.")
    print("Download from: https://developer.android.com/studio")
    return False

def get_computer_ip():
    """Get the computer's IP address"""
    try:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "192.168.1.4"  # Default fallback

def update_network_config():
    """Update the network configuration with current IP"""
    print("🌐 Updating network configuration...")
    
    ip_address = get_computer_ip()
    print(f"📡 Detected IP address: {ip_address}")
    
    # Update NetworkModule.kt
    network_module_path = "app/src/main/java/com/example/aiquestionpapergenerator/di/NetworkModule.kt"
    
    if os.path.exists(network_module_path):
        with open(network_module_path, 'r') as f:
            content = f.read()
        
        # Replace the BASE_URL
        updated_content = content.replace(
            'private const val BASE_URL = "http://192.168.1.4:8000"',
            f'private const val BASE_URL = "http://{ip_address}:8000"'
        )
        
        with open(network_module_path, 'w') as f:
            f.write(updated_content)
        
        print(f"✅ Updated BASE_URL to: http://{ip_address}:8000")
    else:
        print("❌ NetworkModule.kt not found")

def create_gradle_wrapper():
    """Create gradle wrapper if it doesn't exist"""
    print("📦 Setting up Gradle wrapper...")
    
    if not os.path.exists("gradlew.bat"):
        print("Creating gradle wrapper...")
        # This would typically be done by Android Studio
        print("⚠️  Gradle wrapper will be created when you open the project in Android Studio")

def main():
    """Main setup function"""
    print("🚀 Android Studio Setup for AI Question Paper Generator")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists("app/build.gradle"):
        print("❌ Please run this script from the android_native directory")
        print("Expected location: mobile_apps/android_native/")
        return False
    
    # Check Android Studio
    if not check_android_studio():
        return False
    
    # Update network configuration
    update_network_config()
    
    # Create gradle wrapper
    create_gradle_wrapper()
    
    print("\n" + "=" * 60)
    print("🎉 Setup completed successfully!")
    print("\n📱 Next steps:")
    print("1. Open Android Studio")
    print("2. Select 'Open an existing Android Studio project'")
    print("3. Navigate to this directory: mobile_apps/android_native/")
    print("4. Click 'OK' and wait for Gradle sync")
    print("5. Connect your Android device or start an emulator")
    print("6. Click the 'Run' button to build and install the app")
    print("\n🔧 Make sure your FastAPI backend is running on your computer!")
    print(f"   Backend URL: http://{get_computer_ip()}:8000")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
