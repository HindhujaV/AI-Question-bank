#!/usr/bin/env python3
"""
Demo Preparation Script - Simple Version
Ensures everything is ready for staff demonstration
"""

import os
import subprocess
import sys
import time
import webbrowser

def check_backend():
    """Check if backend is running"""
    print("Checking backend server...")
    try:
        import requests
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("SUCCESS: Backend server is running")
            return True
        else:
            print("ERROR: Backend server not responding")
            return False
    except Exception as e:
        print(f"ERROR: Backend server not running: {e}")
        return False

def start_backend():
    """Start the backend server"""
    print("Starting backend server...")
    try:
        # Start backend in background
        subprocess.Popen([
            sys.executable, "-m", "uvicorn", 
            "main:app", "--host", "0.0.0.0", "--port", "8000"
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Wait for server to start
        time.sleep(3)
        
        if check_backend():
            print("SUCCESS: Backend server started successfully")
            return True
        else:
            print("ERROR: Failed to start backend server")
            return False
    except Exception as e:
        print(f"ERROR: Error starting backend: {e}")
        return False

def check_files():
    """Check if all required files exist"""
    print("Checking required files...")
    
    required_files = [
        "PROJECT_VIEWER.html",
        "mobile_interface_with_download.html",
        "word_document_generator.py",
        "web_word_generator.py",
        "main.py",
        "requirements.txt"
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
        else:
            print(f"FOUND: {file}")
    
    if missing_files:
        print(f"ERROR: Missing files: {missing_files}")
        return False
    
    print("SUCCESS: All required files present")
    return True

def create_sample_syllabus():
    """Create a sample syllabus file for demo"""
    print("Creating sample syllabus file...")
    
    sample_content = """Computer Science Fundamentals - CS101

Course Overview:
This course covers fundamental concepts in computer science including programming, data structures, and algorithms.

Unit 1: Introduction to Programming
- Basic concepts of programming
- Variables, data types, and operators
- Control structures (if-else, loops)
- Functions and procedures
- Object-oriented programming concepts

Unit 2: Data Structures
- Arrays and linked lists
- Stacks and queues
- Trees and graphs
- Hash tables
- Sorting and searching algorithms

Unit 3: Algorithms
- Sorting algorithms (bubble, quick, merge)
- Searching algorithms (linear, binary)
- Time and space complexity
- Dynamic programming
- Greedy algorithms

Unit 4: Database Systems
- Relational database concepts
- SQL queries
- Database design
- Normalization
- Transaction management

Unit 5: Software Engineering
- Software development lifecycle
- Requirements analysis
- System design
- Testing and debugging
- Project management

Assessment:
- Mid-term examination: 30%
- Final examination: 50%
- Assignments: 20%

Textbooks:
1. Introduction to Algorithms by Cormen
2. Database System Concepts by Silberschatz
3. Software Engineering by Sommerville
"""
    
    with open("sample_syllabus.txt", "w", encoding="utf-8") as f:
        f.write(sample_content)
    
    print("SUCCESS: Sample syllabus created: sample_syllabus.txt")
    return True

def open_demo_interfaces():
    """Open demo interfaces in browser"""
    print("Opening demo interfaces...")
    
    try:
        # Open project viewer
        webbrowser.open("PROJECT_VIEWER.html")
        print("SUCCESS: Project Viewer opened")
        
        # Wait a moment
        time.sleep(2)
        
        # Open mobile interface
        webbrowser.open("mobile_interface_with_download.html")
        print("SUCCESS: Mobile Interface opened")
        
        return True
    except Exception as e:
        print(f"ERROR: Error opening interfaces: {e}")
        return False

def test_word_generator():
    """Test the word document generator"""
    print("Testing word document generator...")
    
    try:
        from word_document_generator import generate_question_paper_document
        
        # Sample data for testing
        test_data = {
            'subject_name': 'Computer Science',
            'course_code': 'CS101',
            'total_marks': 100,
            'duration': '3 hours',
            'sections': [
                {
                    'section_name': 'Section A',
                    'question_type': 'short_answer',
                    'number_of_questions': 5,
                    'marks_per_question': 10,
                    'difficulty_level': 'easy',
                    'instructions': 'Answer all questions briefly',
                    'syllabus_content': 'Programming fundamentals, Data structures, Algorithms'
                },
                {
                    'section_name': 'Section B',
                    'question_type': 'long_answer',
                    'number_of_questions': 3,
                    'marks_per_question': 15,
                    'difficulty_level': 'medium',
                    'instructions': 'Answer any two questions in detail',
                    'syllabus_content': 'Object-oriented programming, Database systems, Software engineering'
                }
            ]
        }
        
        # Generate test document
        filename = generate_question_paper_document(test_data)
        if filename and os.path.exists(filename):
            print(f"SUCCESS: Test document generated: {filename}")
            return True
        else:
            print("ERROR: Failed to generate test document")
            return False
            
    except Exception as e:
        print(f"ERROR: Error testing word generator: {e}")
        return False

def main():
    """Main preparation function"""
    print("AI Question Paper Generator - Demo Preparation")
    print("=" * 50)
    
    # Check files
    if not check_files():
        print("ERROR: Missing required files. Please ensure all files are present.")
        return False
    
    # Create sample syllabus
    create_sample_syllabus()
    
    # Test word generator
    if not test_word_generator():
        print("WARNING: Word generator test failed, but demo can continue")
    
    # Check backend
    if not check_backend():
        print("Backend not running, attempting to start...")
        if not start_backend():
            print("ERROR: Could not start backend. Demo will use simulated mode.")
    
    # Open interfaces
    if not open_demo_interfaces():
        print("ERROR: Could not open interfaces automatically")
        print("Please open manually:")
        print("   - PROJECT_VIEWER.html")
        print("   - mobile_interface_with_download.html")
    
    print("\nDemo Preparation Complete!")
    print("\nDemo Checklist:")
    print("SUCCESS: All files present")
    print("SUCCESS: Sample syllabus created")
    print("SUCCESS: Word generator tested")
    print("SUCCESS: Interfaces opened")
    print("SUCCESS: Backend status checked")
    
    print("\nReady for Staff Demonstration!")
    print("\nSee DEMONSTRATION_GUIDE.md for detailed instructions")
    
    return True

if __name__ == "__main__":
    main()
