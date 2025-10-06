#!/usr/bin/env python3
"""
Simple demo script to show how to use the AI Question Paper Generator
"""

import requests
import json

# API base URL
BASE_URL = "http://localhost:8000"

def test_system():
    """Test the complete system"""
    print("AI Question Paper Generator - Demo")
    print("=" * 50)
    
    # Step 1: Health check
    print("1. Testing system health...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("   SUCCESS: System is running")
        else:
            print("   ERROR: System not responding")
            return
    except:
        print("   ERROR: Cannot connect to system")
        return
    
    # Step 2: Upload syllabus
    print("\n2. Uploading syllabus...")
    try:
        with open("sample_syllabus.txt", "rb") as f:
            files = {"file": f}
            response = requests.post(f"{BASE_URL}/upload-syllabus", files=files)
        
        if response.status_code == 200:
            data = response.json()
            print("   SUCCESS: Syllabus uploaded")
            print(f"   Topics found: {len(data.get('topics', []))}")
        else:
            print("   ERROR: Upload failed")
            return
    except Exception as e:
        print(f"   ERROR: {str(e)}")
        return
    
    # Step 3: Define pattern
    print("\n3. Defining question pattern...")
    pattern = {
        "subject_name": "Computer Science",
        "course_code": "CS101",
        "total_marks": 100,
        "duration": "3 hours",
        "sections": [
            {
                "section_name": "Section A",
                "question_type": "short_answer",
                "number_of_questions": 5,
                "marks_per_question": 10,
                "difficulty_level": "easy"
            },
            {
                "section_name": "Section B",
                "question_type": "long_answer",
                "number_of_questions": 3,
                "marks_per_question": 15,
                "difficulty_level": "medium"
            }
        ]
    }
    
    try:
        response = requests.post(f"{BASE_URL}/define-pattern", json=pattern)
        if response.status_code == 200:
            print("   SUCCESS: Pattern defined")
        else:
            print("   ERROR: Pattern definition failed")
            return
    except Exception as e:
        print(f"   ERROR: {str(e)}")
        return
    
    # Step 4: Generate questions
    print("\n4. Generating question paper...")
    try:
        with open("sample_syllabus.txt", "r", encoding="utf-8") as f:
            syllabus_content = f.read()
        
        request_data = {
            "syllabus_content": syllabus_content,
            "pattern": pattern,
            "subject_name": "Computer Science",
            "course_code": "CS101",
            "duration": "3 hours"
        }
        
        response = requests.post(f"{BASE_URL}/generate-question-paper", json=request_data)
        if response.status_code == 200:
            data = response.json()
            print("   SUCCESS: Question paper generated")
            print(f"   Document: {data.get('document_path')}")
            return data
        else:
            print("   ERROR: Generation failed")
            return None
    except Exception as e:
        print(f"   ERROR: {str(e)}")
        return None

def main():
    """Main demo function"""
    result = test_system()
    
    if result:
        print("\n" + "=" * 50)
        print("DEMO COMPLETED SUCCESSFULLY!")
        print("\nNext steps:")
        print("1. Check the generated_documents/ folder")
        print("2. Open the Word document to see questions")
        print("3. Visit http://localhost:8000/docs for web interface")
        print("4. Try different patterns and syllabus files")
    else:
        print("\nDemo failed. Check the error messages above.")

if __name__ == "__main__":
    main()
