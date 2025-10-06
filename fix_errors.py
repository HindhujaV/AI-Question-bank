#!/usr/bin/env python3
"""
Comprehensive error fixing script for AI Question Paper Generator
"""

import os
import sys
import subprocess
import nltk

def download_nltk_data():
    """Download required NLTK data"""
    print("Downloading NLTK data...")
    try:
        nltk.download('punkt', quiet=True)
        nltk.download('punkt_tab', quiet=True)
        nltk.download('stopwords', quiet=True)
        nltk.download('averaged_perceptron_tagger', quiet=True)
        print("✅ NLTK data downloaded successfully")
        return True
    except Exception as e:
        print(f"❌ Error downloading NLTK data: {e}")
        return False

def check_imports():
    """Check if all imports work correctly"""
    print("Checking imports...")
    try:
        # Test main imports
        import main
        print("✅ Main module imports successful")
        
        # Test service imports
        from services.pdf_processor import PDFProcessor
        from services.nlp_processor import NLPProcessor
        from services.question_generator import QuestionGenerator
        from services.word_generator import WordDocumentGenerator
        print("✅ Service modules import successful")
        
        # Test model imports
        from models.schemas import QuestionPaperPattern, GeneratedQuestion
        print("✅ Model schemas import successful")
        
        # Test utility imports
        from utils.file_utils import save_upload_file
        print("✅ Utility modules import successful")
        
        return True
    except Exception as e:
        print(f"❌ Import error: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    print("Creating necessary directories...")
    directories = [
        "generated_documents",
        "temp_uploads",
        "logs"
    ]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✅ Created directory: {directory}")
        else:
            print(f"✅ Directory already exists: {directory}")

def test_backend_startup():
    """Test if backend can start without errors"""
    print("Testing backend startup...")
    try:
        from main import app
        print("✅ FastAPI app created successfully")
        return True
    except Exception as e:
        print(f"❌ Backend startup error: {e}")
        return False

def run_health_check():
    """Run a basic health check"""
    print("Running health check...")
    try:
        # Test basic functionality
        from services.nlp_processor import NLPProcessor
        nlp = NLPProcessor()
        print("✅ NLP processor initialized")
        
        from services.question_generator import QuestionGenerator
        qg = QuestionGenerator()
        print("✅ Question generator initialized")
        
        from services.word_generator import WordDocumentGenerator
        wg = WordDocumentGenerator()
        print("✅ Word generator initialized")
        
        return True
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        return False

def main():
    """Main error fixing function"""
    print("🔧 AI Question Paper Generator - Error Fixing Script")
    print("=" * 60)
    
    success = True
    
    # Step 1: Download NLTK data
    if not download_nltk_data():
        success = False
    
    # Step 2: Create directories
    create_directories()
    
    # Step 3: Check imports
    if not check_imports():
        success = False
    
    # Step 4: Test backend startup
    if not test_backend_startup():
        success = False
    
    # Step 5: Run health check
    if not run_health_check():
        success = False
    
    print("\n" + "=" * 60)
    if success:
        print("🎉 All errors fixed successfully!")
        print("\n✅ System Status:")
        print("   - NLTK data downloaded")
        print("   - All imports working")
        print("   - Backend can start")
        print("   - All services initialized")
        print("\n🚀 You can now run the backend with:")
        print("   uvicorn main:app --host 0.0.0.0 --port 8000 --reload")
    else:
        print("❌ Some errors remain. Check the output above.")
        return False
    
    return True

if __name__ == "__main__":
    main()
