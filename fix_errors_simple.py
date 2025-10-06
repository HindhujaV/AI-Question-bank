#!/usr/bin/env python3
"""
Error fixing script for AI Question Paper Generator
"""

import os
import sys
import nltk

def download_nltk_data():
    """Download required NLTK data"""
    print("Downloading NLTK data...")
    try:
        nltk.download('punkt', quiet=True)
        nltk.download('punkt_tab', quiet=True)
        nltk.download('stopwords', quiet=True)
        nltk.download('averaged_perceptron_tagger', quiet=True)
        print("SUCCESS: NLTK data downloaded successfully")
        return True
    except Exception as e:
        print(f"ERROR: Error downloading NLTK data: {e}")
        return False

def check_imports():
    """Check if all imports work correctly"""
    print("Checking imports...")
    try:
        # Test main imports
        import main
        print("SUCCESS: Main module imports successful")
        
        # Test service imports
        from services.pdf_processor import PDFProcessor
        from services.nlp_processor import NLPProcessor
        from services.question_generator import QuestionGenerator
        from services.word_generator import WordDocumentGenerator
        print("SUCCESS: Service modules import successful")
        
        # Test model imports
        from models.schemas import QuestionPaperPattern, GeneratedQuestion
        print("SUCCESS: Model schemas import successful")
        
        # Test utility imports
        from utils.file_utils import save_upload_file
        print("SUCCESS: Utility modules import successful")
        
        return True
    except Exception as e:
        print(f"ERROR: Import error: {e}")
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
            print(f"SUCCESS: Created directory: {directory}")
        else:
            print(f"SUCCESS: Directory already exists: {directory}")

def test_backend_startup():
    """Test if backend can start without errors"""
    print("Testing backend startup...")
    try:
        from main import app
        print("SUCCESS: FastAPI app created successfully")
        return True
    except Exception as e:
        print(f"ERROR: Backend startup error: {e}")
        return False

def run_health_check():
    """Run a basic health check"""
    print("Running health check...")
    try:
        # Test basic functionality
        from services.nlp_processor import NLPProcessor
        nlp = NLPProcessor()
        print("SUCCESS: NLP processor initialized")
        
        from services.question_generator import QuestionGenerator
        qg = QuestionGenerator()
        print("SUCCESS: Question generator initialized")
        
        from services.word_generator import WordDocumentGenerator
        wg = WordDocumentGenerator()
        print("SUCCESS: Word generator initialized")
        
        return True
    except Exception as e:
        print(f"ERROR: Health check failed: {e}")
        return False

def main():
    """Main error fixing function"""
    print("AI Question Paper Generator - Error Fixing Script")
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
        print("All errors fixed successfully!")
        print("\nSystem Status:")
        print("   - NLTK data downloaded")
        print("   - All imports working")
        print("   - Backend can start")
        print("   - All services initialized")
        print("\nYou can now run the backend with:")
        print("   uvicorn main:app --host 0.0.0.0 --port 8000 --reload")
    else:
        print("Some errors remain. Check the output above.")
        return False
    
    return True

if __name__ == "__main__":
    main()
