# 📱 Android Studio Deployment Guide

## 🚀 Complete Setup Instructions

### Prerequisites
- ✅ **Android Studio** (latest version)
- ✅ **Android SDK** (API level 24+)
- ✅ **Java 8+** installed
- ✅ **FastAPI backend** running on your computer

### Step 1: Open Project in Android Studio

1. **Launch Android Studio**
2. **Select "Open an existing Android Studio project"**
3. **Navigate to:** `D:\lathika\mobile_apps\android_native\`
4. **Click "OK"**
5. **Wait for Gradle sync** (this may take a few minutes)

### Step 2: Configure Project Settings

#### Network Configuration
- ✅ **IP Address**: Already configured to `192.168.1.4:8000`
- ✅ **Permissions**: Internet access enabled
- ✅ **Security**: Cleartext traffic allowed for local development

#### Build Configuration
- ✅ **Target SDK**: 34 (Android 14)
- ✅ **Min SDK**: 24 (Android 7.0)
- ✅ **Compile SDK**: 34

### Step 3: Build and Run

#### Option A: Physical Device
1. **Enable Developer Options** on your Android device:
   - Go to Settings → About Phone
   - Tap "Build Number" 7 times
   - Go back to Settings → Developer Options
   - Enable "USB Debugging"

2. **Connect Device**:
   - Connect your Android device via USB
   - Allow USB debugging when prompted
   - Device should appear in Android Studio

3. **Run App**:
   - Click the "Run" button (green play icon)
   - Select your device from the dropdown
   - App will install and launch automatically

#### Option B: Android Emulator
1. **Create AVD**:
   - Go to Tools → AVD Manager
   - Click "Create Virtual Device"
   - Choose a device (e.g., Pixel 6)
   - Select system image (API 34)
   - Click "Finish"

2. **Start Emulator**:
   - Click the play button next to your AVD
   - Wait for emulator to boot

3. **Run App**:
   - Click the "Run" button
   - Select the emulator
   - App will install and launch

### Step 4: Test the App

#### Backend Requirements
- ✅ **FastAPI server** must be running on your computer
- ✅ **URL**: `http://192.168.1.4:8000`
- ✅ **Network**: Both devices on same WiFi network

#### Test Features
1. **Health Check**: App should connect to backend
2. **File Upload**: Upload syllabus files
3. **Pattern Definition**: Set question paper structure
4. **Question Generation**: Generate questions using AI
5. **Document Download**: Download Word documents

## 🔧 Troubleshooting

### Common Issues

#### Build Errors
```
Error: Could not find method compile()
```
**Solution**: Update `build.gradle` to use `implementation` instead of `compile`

#### Network Connection Issues
```
Error: Failed to connect to backend
```
**Solutions**:
1. Check if backend is running: `http://192.168.1.4:8000/health`
2. Verify IP address in `NetworkModule.kt`
3. Check firewall settings
4. Ensure devices are on same network

#### Permission Issues
```
Error: Permission denied
```
**Solutions**:
1. Check `AndroidManifest.xml` for required permissions
2. Grant permissions manually in device settings
3. Test on physical device instead of emulator

### Debug Steps

1. **Check Logs**:
   - Open Logcat in Android Studio
   - Filter by package name: `com.example.aiquestionpapergenerator`
   - Look for network and API errors

2. **Test API Connection**:
   - Use browser on device: `http://192.168.1.4:8000/health`
   - Verify backend is accessible

3. **Verify Configuration**:
   - Check `NetworkModule.kt` for correct IP
   - Ensure backend is running on correct port
   - Test network connectivity

## 📱 App Features

### Core Functionality
- **File Upload**: Upload syllabus files (PDF/TXT)
- **Pattern Definition**: Define question paper structure
- **AI Generation**: Generate questions using AI
- **Document Download**: Download Word documents
- **Real-time Processing**: Live progress updates

### UI Components
- **Material Design 3**: Modern, accessible UI
- **Jetpack Compose**: Reactive UI framework
- **Navigation**: Intuitive user flow
- **Progress Indicators**: Loading states and feedback
- **Error Handling**: User-friendly error messages

### Technical Features
- **Retrofit**: Type-safe HTTP client
- **Coroutines**: Asynchronous operations
- **Dependency Injection**: Clean architecture
- **File Handling**: PDF and text file support
- **Network Security**: Proper error handling

## 🎯 Development Tips

### Best Practices
1. **Use Android Studio's Layout Inspector** for UI debugging
2. **Enable Network Security Config** for production
3. **Implement proper error handling** for network calls
4. **Add loading states** for better UX
5. **Test on multiple devices** for compatibility

### Performance Optimization
1. **Use ProGuard** for release builds
2. **Optimize images** and resources
3. **Implement caching** for better performance
4. **Monitor memory usage** during development

### Security Considerations
1. **Use HTTPS** in production
2. **Implement certificate pinning**
3. **Validate user inputs**
4. **Secure API endpoints**

## 📚 Next Steps

### Immediate Actions
1. **Test all features** on your device
2. **Customize UI** to your preferences
3. **Add error handling** for edge cases
4. **Test with different file types**

### Advanced Development
1. **Add offline support** for better UX
2. **Implement user authentication**
3. **Add question paper templates**
4. **Create question bank system**
5. **Add export options** (PDF, Word, etc.)

### Deployment
1. **Build release APK** for distribution
2. **Sign the APK** for installation
3. **Test on multiple devices**
4. **Optimize for production**

## 🚀 Success!

Your Android app is now ready for development and testing! The app will connect to your FastAPI backend and provide a complete mobile experience for generating question papers.

### Quick Start Checklist
- ✅ Android Studio project opened
- ✅ Gradle sync completed
- ✅ Device/emulator connected
- ✅ Backend server running
- ✅ App installed and running
- ✅ Network connection working

**You're all set to start developing your AI Question Paper Generator mobile app!** 🎉📱
