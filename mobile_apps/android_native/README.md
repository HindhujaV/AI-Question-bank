# AI Question Paper Generator - Android App

## 📱 Android Studio Setup Instructions

### Prerequisites
- Android Studio (latest version)
- Android SDK (API level 24+)
- Java 8 or higher
- Your computer running the FastAPI backend

### Step 1: Open Project in Android Studio

1. **Open Android Studio**
2. **Select "Open an existing Android Studio project"**
3. **Navigate to:** `mobile_apps/android_native/`
4. **Click "OK"**

### Step 2: Configure Project

1. **Sync Project with Gradle Files**
   - Click "Sync Now" when prompted
   - Or go to: File → Sync Project with Gradle Files

2. **Update IP Address**
   - Open: `app/src/main/java/com/example/aiquestionpapergenerator/di/NetworkModule.kt`
   - Change `BASE_URL` to your computer's IP address:
   ```kotlin
   private const val BASE_URL = "http://YOUR_IP_ADDRESS:8000"
   ```

### Step 3: Build and Run

1. **Connect Android Device or Start Emulator**
   - Connect your Android device via USB
   - Or start an Android Virtual Device (AVD)

2. **Build Project**
   - Go to: Build → Make Project
   - Or press: Ctrl+F9

3. **Run App**
   - Click the "Run" button (green play icon)
   - Or press: Shift+F10

### Step 4: Test the App

1. **Ensure Backend is Running**
   - Your FastAPI server should be running on your computer
   - Check: `http://YOUR_IP_ADDRESS:8000/docs`

2. **Test Features**
   - Upload syllabus files
   - Define question patterns
   - Generate question papers
   - Download Word documents

## 🔧 Configuration

### Network Configuration
- **Base URL**: Update in `NetworkModule.kt`
- **Permissions**: Internet access enabled in `AndroidManifest.xml`
- **Security**: Cleartext traffic allowed for local development

### App Features
- **Material Design 3**: Modern UI components
- **Jetpack Compose**: Declarative UI framework
- **Retrofit**: HTTP client for API calls
- **Coroutines**: Asynchronous programming
- **File Handling**: PDF and text file support

## 📱 App Structure

```
app/
├── src/main/java/com/example/aiquestionpapergenerator/
│   ├── MainActivity.kt                    # Main activity
│   ├── ui/
│   │   ├── screens/
│   │   │   └── HomeScreen.kt             # Main UI screen
│   │   └── theme/                        # Material Design theme
│   ├── data/
│   │   ├── api/
│   │   │   └── ApiService.kt            # API interface
│   │   ├── models/
│   │   │   └── QuestionPaperPattern.kt  # Data models
│   │   └── repository/
│   │       └── QuestionPaperRepository.kt # Data repository
│   └── di/
│       └── NetworkModule.kt             # Dependency injection
├── src/main/res/                         # Resources
└── build.gradle                          # Build configuration
```

## 🚀 Features

### Core Functionality
- **File Upload**: Upload syllabus files (PDF/TXT)
- **Pattern Definition**: Define question paper structure
- **AI Generation**: Generate questions using AI
- **Document Download**: Download Word documents
- **Real-time Processing**: Live progress updates

### UI Components
- **Welcome Screen**: App introduction and navigation
- **Upload Screen**: File selection and upload
- **Generate Screen**: Question paper generation
- **Progress Indicators**: Loading states and feedback
- **Error Handling**: User-friendly error messages

### Technical Features
- **Material Design 3**: Modern, accessible UI
- **Jetpack Compose**: Reactive UI framework
- **Retrofit**: Type-safe HTTP client
- **Coroutines**: Asynchronous operations
- **Dependency Injection**: Clean architecture

## 🔧 Troubleshooting

### Common Issues

1. **Build Errors**
   - Ensure Android SDK is installed
   - Check Java version compatibility
   - Clean and rebuild project

2. **Network Issues**
   - Verify IP address in `NetworkModule.kt`
   - Check firewall settings
   - Ensure devices are on same network

3. **Runtime Errors**
   - Check backend server is running
   - Verify API endpoints are accessible
   - Check device permissions

### Debug Steps

1. **Check Logs**
   - View Logcat in Android Studio
   - Filter by your app package name
   - Look for network and API errors

2. **Test API Connection**
   - Use browser to test: `http://YOUR_IP:8000/health`
   - Verify backend is accessible from device

3. **Verify Permissions**
   - Check AndroidManifest.xml
   - Ensure internet permission is granted
   - Test on physical device if emulator fails

## 📚 Next Steps

1. **Customize UI**: Modify colors, fonts, and layouts
2. **Add Features**: Implement additional functionality
3. **Optimize Performance**: Improve loading times
4. **Add Tests**: Unit and integration tests
5. **Deploy**: Build release APK for distribution

## 🎯 Development Tips

- **Use Android Studio's Layout Inspector** for UI debugging
- **Enable Network Security Config** for production
- **Implement proper error handling** for network calls
- **Add loading states** for better UX
- **Test on multiple devices** for compatibility

The Android app is now ready for development and testing! 🚀📱
