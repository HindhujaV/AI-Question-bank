#!/usr/bin/env python3
"""
Startup script for AI Question Paper Generator
"""

import os
import sys
import subprocess
import time

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    required_packages = [
        'fastapi', 'uvicorn', 'python-docx', 'PyPDF2', 'nltk', 'spacy'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - not installed")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Please install them using: pip install -r requirements.txt")
        return False
    
    return True

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = [
        "generated_documents",
        "temp_uploads",
        "models",
        "services", 
        "utils"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ {directory}/")
    
    # Create __init__.py files if they don't exist
    init_files = [
        "models/__init__.py",
        "services/__init__.py", 
        "utils/__init__.py"
    ]
    
    for init_file in init_files:
        if not os.path.exists(init_file):
            with open(init_file, 'w') as f:
                f.write(f"# {init_file.split('/')[0].title()} package for AI Question Paper Generator\n")
            print(f"✅ {init_file}")

def download_nltk_data():
    """Download required NLTK data"""
    print("\n📥 Downloading NLTK data...")
    
    try:
        import nltk
        nltk_data = [
            'punkt', 'stopwords', 'averaged_perceptron_tagger',
            'maxent_ne_chunker', 'words'
        ]
        
        for data in nltk_data:
            try:
                nltk.download(data, quiet=True)
                print(f"✅ {data}")
            except Exception as e:
                print(f"⚠️  {data} - {str(e)}")
                
    except Exception as e:
        print(f"⚠️  NLTK data download failed: {str(e)}")

def check_spacy_model():
    """Check if spaCy model is available"""
    print("\n🔍 Checking spaCy model...")
    
    try:
        import spacy
        nlp = spacy.load("en_core_web_sm")
        print("✅ en_core_web_sm model found")
        return True
    except OSError:
        print("⚠️  spaCy model 'en_core_web_sm' not found")
        print("To install it, run: python -m spacy download en_core_web_sm")
        print("The application will work with basic NLP processing")
        return False

def start_server():
    """Start the FastAPI server"""
    print("\n🚀 Starting FastAPI server...")
    print("=" * 50)
    print("Server will be available at: http://localhost:8000")
    print("API Documentation: http://localhost:8000/docs")
    print("Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        # Start the server
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ])
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting server: {str(e)}")

def main():
    """Main startup function"""
    print("🎓 AI-Based Question Paper Generator")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Please install missing dependencies first")
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Download NLTK data
    download_nltk_data()
    
    # Check spaCy model
    check_spacy_model()
    
    print("\n✅ Setup completed successfully!")
    print("\n📚 Available endpoints:")
    print("  • POST /upload-syllabus - Upload syllabus file")
    print("  • POST /define-pattern - Define question paper pattern")
    print("  • POST /generate-question-paper - Generate question paper")
    print("  • GET /download/{filename} - Download generated document")
    print("  • GET /suggested-nlp-models - Get NLP model recommendations")
    
    # Start server
    start_server()

if __name__ == "__main__":
    main()
