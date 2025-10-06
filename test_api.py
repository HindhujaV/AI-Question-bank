#!/usr/bin/env python3
"""
Test script for AI Question Paper Generator API
"""

import requests
import json
import time
import os

# API base URL
BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test API health check"""
    print("Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {str(e)}")
        return False

def test_suggested_models():
    """Test suggested NLP models endpoint"""
    print("\nTesting suggested NLP models...")
    try:
        response = requests.get(f"{BASE_URL}/suggested-nlp-models")
        if response.status_code == 200:
            data = response.json()
            print("✅ Suggested models retrieved successfully")
            print(f"Found {len(data['models'])} recommended models")
            return True
        else:
            print(f"❌ Failed to get suggested models: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error getting suggested models: {str(e)}")
        return False

def test_define_pattern():
    """Test question paper pattern definition"""
    print("\nTesting pattern definition...")
    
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
            },
            {
                "section_name": "Section C",
                "question_type": "essay",
                "number_of_questions": 1,
                "marks_per_question": 25,
                "difficulty_level": "hard",
                "instructions": "Write a comprehensive essay"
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
            print("✅ Pattern definition successful")
            return pattern
        else:
            print(f"❌ Pattern definition failed: {response.status_code}")
            print(f"Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Error defining pattern: {str(e)}")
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
    
    Unit 4: Object-Oriented Programming
    - Classes and objects
    - Inheritance and polymorphism
    - Encapsulation and abstraction
    - Design patterns
    
    Unit 5: Database Systems
    - Relational database concepts
    - SQL queries and operations
    - Database design and normalization
    - Transaction management
    """
    
    try:
        response = requests.post(
            f"{BASE_URL}/generate-question-paper",
            json={
                "syllabus_content": syllabus_content,
                "pattern": pattern,
                "subject_name": "Computer Science",
                "course_code": "CS101",
                "duration": "3 hours"
            },
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Question paper generated successfully")
            print(f"Document path: {data.get('document_path')}")
            print(f"Download URL: {data.get('download_url')}")
            return data
        else:
            print(f"❌ Question paper generation failed: {response.status_code}")
            print(f"Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Error generating question paper: {str(e)}")
        return None

def test_download_document(filename):
    """Test document download"""
    print(f"\nTesting document download: {filename}")
    
    try:
        response = requests.get(f"{BASE_URL}/download/{filename}")
        
        if response.status_code == 200:
            print("✅ Document download successful")
            # Save the document
            with open(f"downloaded_{filename}", "wb") as f:
                f.write(response.content)
            print(f"Document saved as: downloaded_{filename}")
            return True
        else:
            print(f"❌ Document download failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error downloading document: {str(e)}")
        return False

def create_sample_syllabus_file():
    """Create a sample syllabus file for testing"""
    sample_content = """
    COMPUTER SCIENCE FUNDAMENTALS
    Course Code: CS101
    Credits: 3
    
    COURSE OBJECTIVES:
    This course introduces students to fundamental concepts in computer science including programming, data structures, algorithms, and software engineering principles.
    
    UNIT 1: INTRODUCTION TO PROGRAMMING (4 weeks)
    1.1 Basic concepts of programming
    1.2 Variables, data types, and operators
    1.3 Control structures (if-else, loops)
    1.4 Functions and procedures
    1.5 Debugging and testing
    
    UNIT 2: DATA STRUCTURES (4 weeks)
    2.1 Arrays and linked lists
    2.2 Stacks and queues
    2.3 Trees and graphs
    2.4 Hash tables
    2.5 Performance analysis
    
    UNIT 3: ALGORITHMS (4 weeks)
    3.1 Sorting algorithms (bubble, quick, merge)
    3.2 Searching algorithms (linear, binary)
    3.3 Time and space complexity
    3.4 Dynamic programming
    3.5 Greedy algorithms
    
    UNIT 4: OBJECT-ORIENTED PROGRAMMING (4 weeks)
    4.1 Classes and objects
    4.2 Inheritance and polymorphism
    4.3 Encapsulation and abstraction
    4.4 Design patterns
    4.5 Exception handling
    
    UNIT 5: DATABASE SYSTEMS (4 weeks)
    5.1 Relational database concepts
    5.2 SQL queries and operations
    5.3 Database design and normalization
    5.4 Transaction management
    5.5 Database security
    
    ASSESSMENT:
    - Mid-term exam: 30%
    - Final exam: 40%
    - Assignments: 20%
    - Lab work: 10%
    
    TEXTBOOKS:
    1. "Introduction to Algorithms" by Cormen, Leiserson, Rivest, and Stein
    2. "Data Structures and Algorithms" by Aho, Hopcroft, and Ullman
    3. "Database System Concepts" by Silberschatz, Korth, and Sudarshan
    """
    
    with open("sample_syllabus.txt", "w", encoding="utf-8") as f:
        f.write(sample_content)
    
    print("✅ Sample syllabus file created: sample_syllabus.txt")

def main():
    """Run all tests"""
    print("🚀 Starting AI Question Paper Generator API Tests")
    print("=" * 50)
    
    # Test 1: Health check
    if not test_health_check():
        print("\n❌ API is not running. Please start the server first:")
        print("python main.py")
        return
    
    # Test 2: Suggested models
    test_suggested_models()
    
    # Test 3: Create sample syllabus
    create_sample_syllabus_file()
    
    # Test 4: Define pattern
    pattern = test_define_pattern()
    if not pattern:
        print("\n❌ Pattern definition failed. Stopping tests.")
        return
    
    # Test 5: Generate question paper
    result = test_generate_question_paper(pattern)
    if not result:
        print("\n❌ Question paper generation failed. Stopping tests.")
        return
    
    # Test 6: Download document
    download_url = result.get('download_url', '')
    if download_url:
        filename = download_url.split('/')[-1]
        test_download_document(filename)
    
    print("\n" + "=" * 50)
    print("🎉 All tests completed!")
    print("\nNext steps:")
    print("1. Check the generated_documents/ folder for the Word document")
    print("2. Open the downloaded document to verify the output")
    print("3. Review the API documentation at http://localhost:8000/docs")

if __name__ == "__main__":
    main()
