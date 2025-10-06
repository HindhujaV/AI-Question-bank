#!/usr/bin/env python3
"""
Simple test script for AI Question Paper Generator API
"""

import requests
import json
import time

# API base URL
BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test API health check"""
    print("Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("SUCCESS: Health check passed")
            return True
        else:
            print(f"FAILED: Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"ERROR: Health check error: {str(e)}")
        return False

def test_suggested_models():
    """Test suggested NLP models endpoint"""
    print("\nTesting suggested NLP models...")
    try:
        response = requests.get(f"{BASE_URL}/suggested-nlp-models")
        if response.status_code == 200:
            data = response.json()
            print("SUCCESS: Suggested models retrieved successfully")
            print(f"Found {len(data['models'])} recommended models")
            return True
        else:
            print(f"FAILED: Failed to get suggested models: {response.status_code}")
            return False
    except Exception as e:
        print(f"ERROR: Error getting suggested models: {str(e)}")
        return False

def test_define_pattern():
    """Test question paper pattern definition"""
    print("\nTesting pattern definition...")
    
    pattern = {
        "subject_name": "Computer Science",
        "course_code": "CS101",
        "total_marks": 95,  # 5*10 + 3*15 = 50 + 45 = 95
        "duration": "3 hours",
        "sections": [
            {
                "section_name": "Section A",
                "question_type": "short_answer",
                "number_of_questions": 5,
                "marks_per_question": 10,
                "difficulty_level": "easy",
                "instructions": "Answer all questions briefly"
            },
            {
                "section_name": "Section B",
                "question_type": "long_answer",
                "number_of_questions": 3,
                "marks_per_question": 15,
                "difficulty_level": "medium",
                "instructions": "Answer any two questions in detail"
            }
        ],
        "general_instructions": "All questions are compulsory. Use blue or black ink only."
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/define-pattern",
            json=pattern,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            print("SUCCESS: Pattern definition successful")
            return pattern
        else:
            print(f"FAILED: Pattern definition failed: {response.status_code}")
            print(f"Response: {response.text}")
            return None
    except Exception as e:
        print(f"ERROR: Error defining pattern: {str(e)}")
        return None

def test_generate_question_paper(pattern):
    """Test question paper generation"""
    print("\nTesting question paper generation...")
    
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
    
    try:
        response = requests.post(
            f"{BASE_URL}/generate-question-paper",
            json={
                "syllabus_content": syllabus_content,
                "pattern": pattern,
                "subject_name": "Computer Science",
                "course_code": "CS101",
                "duration": "3 hours",
                "additional_requirements": None
            },
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print("SUCCESS: Question paper generated successfully")
            print(f"Document path: {data.get('document_path')}")
            print(f"Download URL: {data.get('download_url')}")
            return data
        else:
            print(f"FAILED: Question paper generation failed: {response.status_code}")
            print(f"Response: {response.text}")
            return None
    except Exception as e:
        print(f"ERROR: Error generating question paper: {str(e)}")
        return None

def main():
    """Run all tests"""
    print("AI Question Paper Generator API Tests")
    print("=" * 50)
    
    # Test 1: Health check
    if not test_health_check():
        print("\nERROR: API is not running. Please start the server first.")
        return
    
    # Test 2: Suggested models
    test_suggested_models()
    
    # Test 3: Define pattern
    pattern = test_define_pattern()
    if not pattern:
        print("\nERROR: Pattern definition failed. Stopping tests.")
        return
    
    # Test 4: Generate question paper
    result = test_generate_question_paper(pattern)
    if not result:
        print("\nERROR: Question paper generation failed. Stopping tests.")
        return
    
    print("\n" + "=" * 50)
    print("ALL TESTS COMPLETED SUCCESSFULLY!")
    print("\nNext steps:")
    print("1. Check the generated_documents/ folder for the Word document")
    print("2. Open the generated document to verify the output")
    print("3. Visit http://localhost:8000/docs for API documentation")

if __name__ == "__main__":
    main()
