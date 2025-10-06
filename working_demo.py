#!/usr/bin/env python3
"""
Working demo of the AI Question Paper Generator
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def main():
    print("AI Question Paper Generator - Working Demo")
    print("=" * 50)
    
    # Test 1: Health check
    print("1. Testing system...")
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
    
    # Test 2: Generate question paper directly
    print("\n2. Generating question paper...")
    
    # Sample syllabus content
    syllabus_content = """
    Computer Science Fundamentals
    
    Unit 1: Introduction to Programming
    - Basic concepts of programming
    - Variables, data types, and operators
    - Control structures (if-else, loops)
    - Functions and procedures
    
    Unit 2: Data Structures
    - Arrays and linked lists
    - Stacks and queues
    - Trees and graphs
    - Hash tables
    
    Unit 3: Algorithms
    - Sorting algorithms (bubble, quick, merge)
    - Searching algorithms (linear, binary)
    - Time and space complexity
    - Dynamic programming
    """
    
    # Question pattern
    pattern = {
        "subject_name": "Computer Science",
        "course_code": "CS101",
        "total_marks": 95,  # 5*10 + 3*15 = 95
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
    
    # Generate request
    request_data = {
        "syllabus_content": syllabus_content,
        "pattern": pattern,
        "subject_name": "Computer Science",
        "course_code": "CS101",
        "duration": "3 hours",
        "additional_requirements": None
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/generate-question-paper",
            json=request_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print("   SUCCESS: Question paper generated!")
            print(f"   Document: {data.get('document_path')}")
            print(f"   Download URL: {data.get('download_url')}")
            
            # Download the document
            print("\n3. Downloading document...")
            download_url = data.get('download_url', '')
            if download_url:
                filename = download_url.split('/')[-1]
                try:
                    download_response = requests.get(f"{BASE_URL}/download/{filename}")
                    if download_response.status_code == 200:
                        with open(f"demo_question_paper.docx", "wb") as f:
                            f.write(download_response.content)
                        print(f"   SUCCESS: Document saved as demo_question_paper.docx")
                    else:
                        print("   ERROR: Download failed")
                except Exception as e:
                    print(f"   ERROR: Download failed - {str(e)}")
            
            print("\n" + "=" * 50)
            print("DEMO COMPLETED SUCCESSFULLY!")
            print("\nWhat you can do now:")
            print("1. Open demo_question_paper.docx to see the generated questions")
            print("2. Visit http://localhost:8000/docs for web interface")
            print("3. Try different patterns and syllabus content")
            print("4. Check the generated_documents/ folder for all documents")
            
        else:
            print(f"   ERROR: Generation failed - {response.status_code}")
            print(f"   Response: {response.text}")
            
    except Exception as e:
        print(f"   ERROR: {str(e)}")

if __name__ == "__main__":
    main()
