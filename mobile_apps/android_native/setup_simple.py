#!/usr/bin/env python3
"""
Simple setup script for Android Studio project
"""

import os
import socket

def get_computer_ip():
    """Get the computer's IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "192.168.1.4"  # Default fallback

def update_network_config():
    """Update the network configuration with current IP"""
    print("Updating network configuration...")
    
    ip_address = get_computer_ip()
    print(f"Detected IP address: {ip_address}")
    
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
        
        print(f"Updated BASE_URL to: http://{ip_address}:8000")
    else:
        print("NetworkModule.kt not found")

def main():
    """Main setup function"""
    print("Android Studio Setup for AI Question Paper Generator")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists("app/build.gradle"):
        print("Please run this script from the android_native directory")
        print("Expected location: mobile_apps/android_native/")
        return False
    
    # Update network configuration
    update_network_config()
    
    print("\n" + "=" * 60)
    print("Setup completed successfully!")
    print("\nNext steps:")
    print("1. Open Android Studio")
    print("2. Select 'Open an existing Android Studio project'")
    print("3. Navigate to this directory: mobile_apps/android_native/")
    print("4. Click 'OK' and wait for Gradle sync")
    print("5. Connect your Android device or start an emulator")
    print("6. Click the 'Run' button to build and install the app")
    print("\nMake sure your FastAPI backend is running on your computer!")
    print(f"Backend URL: http://{get_computer_ip()}:8000")
    
    return True

if __name__ == "__main__":
    main()
