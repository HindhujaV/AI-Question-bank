# AI-Based Question Paper Generator - Mobile Apps

This directory contains mobile app implementations for the AI-Based Question Paper Generator system. The mobile apps connect to the FastAPI backend to provide a user-friendly interface for generating question papers.

## 📱 Available Mobile App Implementations

### 1. React Native App (`/react_native/`)
**Cross-platform mobile app for iOS and Android**

**Features:**
- Cross-platform compatibility (iOS & Android)
- Modern React Native architecture
- TypeScript support
- Navigation with React Navigation
- File upload and document handling
- API integration with backend

**Setup:**
```bash
cd react_native
npm install
npx react-native run-android  # For Android
npx react-native run-ios      # For iOS
```

**Key Dependencies:**
- React Native 0.72.6
- React Navigation 6.x
- Document Picker for file uploads
- Axios for API calls
- React Native Paper for UI components

---

### 2. Flutter App (`/flutter/`)
**Cross-platform mobile app using Flutter framework**

**Features:**
- Single codebase for iOS and Android
- Material Design UI
- Provider state management
- Go Router for navigation
- File picker and PDF handling
- Dio HTTP client for API calls

**Setup:**
```bash
cd flutter
flutter pub get
flutter run
```

**Key Dependencies:**
- Flutter SDK 3.0+
- Go Router for navigation
- Provider for state management
- File Picker for document selection
- Dio for HTTP requests
- PDF package for document viewing

---

### 3. Android Native App (`/android_native/`)
**Native Android app using Kotlin**

**Features:**
- Native Android performance
- Material Design 3
- ViewBinding for UI
- Retrofit for API calls
- Navigation Component
- File handling with DocumentFile

**Setup:**
```bash
cd android_native
./gradlew assembleDebug
```

**Key Dependencies:**
- Android SDK 24+
- Kotlin 1.9.10
- Retrofit 2.9.0
- Navigation Component
- Glide for image loading
- PDF Viewer for documents

---

### 4. iOS Native App (`/ios_native/`)
**Native iOS app using Swift**

**Features:**
- Native iOS performance
- SwiftUI/UIKit
- Core Data for local storage
- URLSession for API calls
- Document Picker for file selection
- PDFKit for document viewing

**Setup:**
```bash
cd ios_native
# Open in Xcode
open AIQuestionPaperGenerator.xcodeproj
```

**Key Dependencies:**
- iOS 14.0+
- Swift 5.0+
- URLSession for networking
- PDFKit for PDF handling
- Document Picker for file selection

---

## 🚀 Getting Started

### Prerequisites
1. **Backend API Running**: Ensure the FastAPI backend is running on `http://localhost:8000`
2. **Development Environment**: Set up the appropriate development environment for your chosen platform

### Backend Connection
All mobile apps connect to the FastAPI backend with the following endpoints:

- `GET /health` - Health check
- `POST /upload-syllabus` - Upload syllabus files
- `POST /define-pattern` - Define question paper pattern
- `POST /generate-question-paper` - Generate question paper
- `GET /download/{filename}` - Download generated documents
- `GET /suggested-nlp-models` - Get NLP model recommendations

### API Configuration
Update the base URL in each app's API service:

**React Native:**
```typescript
const BASE_URL = 'http://localhost:8000';
```

**Flutter:**
```dart
static const String baseUrl = 'http://localhost:8000';
```

**Android:**
```kotlin
private const val BASE_URL = "http://localhost:8000"
```

**iOS:**
```swift
static let baseURL = "http://localhost:8000"
```

---

## 📱 App Features

### Core Functionality
1. **Upload Syllabus**
   - PDF and text file support
   - Camera capture for physical documents
   - File validation and error handling

2. **Define Question Pattern**
   - Section configuration
   - Question type selection
   - Marks distribution
   - Difficulty level settings

3. **Generate Questions**
   - AI-powered question generation
   - Real-time progress tracking
   - Error handling and retry logic

4. **Download Results**
   - Word document generation
   - File download and storage
   - Document preview

5. **History Management**
   - Generated papers history
   - Re-download previous documents
   - Pattern templates

### UI/UX Features
- **Modern Design**: Clean, intuitive interface
- **Responsive Layout**: Adapts to different screen sizes
- **Loading States**: Progress indicators and spinners
- **Error Handling**: User-friendly error messages
- **Offline Support**: Basic offline functionality
- **Dark Mode**: Theme support (where applicable)

---

## 🔧 Development Setup

### React Native
```bash
# Install dependencies
npm install

# iOS setup
cd ios && pod install && cd ..

# Run on Android
npx react-native run-android

# Run on iOS
npx react-native run-ios
```

### Flutter
```bash
# Install Flutter SDK
# Add Flutter to PATH

# Install dependencies
flutter pub get

# Run app
flutter run
```

### Android Native
```bash
# Install Android Studio
# Set up Android SDK

# Build project
./gradlew assembleDebug

# Install on device
./gradlew installDebug
```

### iOS Native
```bash
# Install Xcode
# Set up iOS development environment

# Open project
open AIQuestionPaperGenerator.xcodeproj

# Build and run in Xcode
```

---

## 📦 Deployment

### React Native
- **Android**: Generate APK or AAB for Play Store
- **iOS**: Archive and upload to App Store Connect

### Flutter
- **Android**: `flutter build apk` or `flutter build appbundle`
- **iOS**: `flutter build ios` and upload to App Store Connect

### Android Native
- **Debug**: `./gradlew assembleDebug`
- **Release**: `./gradlew assembleRelease`

### iOS Native
- **Archive**: Build and archive in Xcode
- **Upload**: Upload to App Store Connect

---

## 🧪 Testing

### Unit Tests
Each platform includes unit tests for core functionality:

```bash
# React Native
npm test

# Flutter
flutter test

# Android
./gradlew test

# iOS
# Run tests in Xcode
```

### Integration Tests
Test the complete flow from upload to download:

1. Upload a sample syllabus
2. Define a question pattern
3. Generate questions
4. Download the document
5. Verify document content

---

## 📚 Documentation

### API Documentation
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Mobile App Documentation
- **React Native**: [React Native Docs](https://reactnative.dev/docs/getting-started)
- **Flutter**: [Flutter Docs](https://docs.flutter.dev/)
- **Android**: [Android Developer Docs](https://developer.android.com/)
- **iOS**: [iOS Developer Docs](https://developer.apple.com/ios/)

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

---

## 📄 License

This project is licensed under the MIT License.

---

## 🆘 Support

For issues and questions:
1. Check the backend API documentation
2. Review the mobile app logs
3. Ensure the backend is running
4. Verify network connectivity
5. Check platform-specific requirements

---

## 🔮 Future Enhancements

- **Push Notifications**: Notify users when generation is complete
- **Offline Mode**: Basic offline functionality
- **Cloud Sync**: Sync documents across devices
- **Advanced Analytics**: Usage statistics and insights
- **Multi-language Support**: Internationalization
- **Accessibility**: Enhanced accessibility features
- **Performance Optimization**: Faster loading and processing
