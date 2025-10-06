#!/usr/bin/env python3
"""
Installation script for AI Question Paper Generator
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"📦 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    print("🐍 Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python {version.major}.{version.minor} is not supported")
        print("Please install Python 3.8 or higher")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def install_requirements():
    """Install Python requirements"""
    print("\n📚 Installing Python packages...")
    
    # Upgrade pip first
    if not run_command(f"{sys.executable} -m pip install --upgrade pip", "Upgrading pip"):
        print("⚠️  Failed to upgrade pip, continuing anyway...")
    
    # Install requirements
    if not run_command(f"{sys.executable} -m pip install -r requirements.txt", "Installing requirements"):
        print("❌ Failed to install requirements")
        return False
    
    return True

def download_nltk_data():
    """Download NLTK data"""
    print("\n📥 Downloading NLTK data...")
    
    nltk_data = [
        'punkt', 'stopwords', 'averaged_perceptron_tagger',
        'maxent_ne_chunker', 'words'
    ]
    
    for data in nltk_data:
        if not run_command(f"{sys.executable} -c \"import nltk; nltk.download('{data}', quiet=True)\"", f"Downloading {data}"):
            print(f"⚠️  Failed to download {data}, continuing anyway...")

def install_spacy_model():
    """Install spaCy model"""
    print("\n🧠 Installing spaCy model...")
    
    if not run_command(f"{sys.executable} -m spacy download en_core_web_sm", "Installing spaCy model"):
        print("⚠️  spaCy model installation failed")
        print("The application will work with basic NLP processing")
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
    
    # Create __init__.py files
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

def test_installation():
    """Test the installation"""
    print("\n🧪 Testing installation...")
    
    try:
        # Test imports
        import fastapi
        import uvicorn
        import docx
        import PyPDF2
        import nltk
        import spacy
        print("✅ All required packages imported successfully")
        
        # Test spaCy model
        try:
            nlp = spacy.load("en_core_web_sm")
            print("✅ spaCy model loaded successfully")
        except OSError:
            print("⚠️  spaCy model not found, but basic functionality will work")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {str(e)}")
        return False

def create_startup_script():
    """Create a startup script"""
    print("\n🚀 Creating startup script...")
    
    startup_script = """#!/usr/bin/env python3
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from start_server import main
if __name__ == "__main__":
    main()
"""
    
    with open("run.py", "w") as f:
        f.write(startup_script)
    
    # Make it executable on Unix systems
    if platform.system() != "Windows":
        os.chmod("run.py", 0o755)
    
    print("✅ Startup script created: run.py")

def main():
    """Main installation function"""
    print("🎓 AI-Based Question Paper Generator - Installation")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\n❌ Installation failed at requirements step")
        sys.exit(1)
    
    # Download NLTK data
    download_nltk_data()
    
    # Install spaCy model
    install_spacy_model()
    
    # Create directories
    create_directories()
    
    # Test installation
    if not test_installation():
        print("\n❌ Installation test failed")
        sys.exit(1)
    
    # Create startup script
    create_startup_script()
    
    print("\n" + "=" * 60)
    print("🎉 Installation completed successfully!")
    print("\n📚 Quick Start:")
    print("1. Start the server: python start_server.py")
    print("2. Or use the startup script: python run.py")
    print("3. Open your browser: http://localhost:8000/docs")
    print("4. Run the example: python example_usage.py")
    print("5. Run tests: python test_api.py")
    
    print("\n📖 Documentation:")
    print("• README.md - Complete setup and usage guide")
    print("• API Documentation: http://localhost:8000/docs (after starting server)")
    print("• Example usage: example_usage.py")
    
    print("\n🔧 Configuration:")
    print("• Edit config.py for custom settings")
    print("• Modify requirements.txt for different package versions")
    print("• Check generated_documents/ for output files")

if __name__ == "__main__":
    main()
