#!/usr/bin/env python3
"""
Example usage of AI Question Paper Generator API
This script demonstrates how to use the API programmatically
"""

import requests
import json
import time
from typing import Dict, Any

class QuestionPaperGeneratorClient:
    """Client for interacting with the AI Question Paper Generator API"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def health_check(self) -> bool:
        """Check if the API is running"""
        try:
            response = self.session.get(f"{self.base_url}/health")
            return response.status_code == 200
        except:
            return False
    
    def upload_syllabus(self, file_path: str) -> Dict[str, Any]:
        """Upload syllabus file"""
        try:
            with open(file_path, 'rb') as f:
                files = {'file': f}
                response = self.session.post(f"{self.base_url}/upload-syllabus", files=files)
                return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    def define_pattern(self, pattern: Dict[str, Any]) -> Dict[str, Any]:
        """Define question paper pattern"""
        try:
            response = self.session.post(
                f"{self.base_url}/define-pattern",
                json=pattern,
                headers={"Content-Type": "application/json"}
            )
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    def generate_question_paper(
        self, 
        syllabus_content: str, 
        pattern: Dict[str, Any],
        subject_name: str = "Subject",
        course_code: str = "CS101",
        duration: str = "3 hours"
    ) -> Dict[str, Any]:
        """Generate question paper"""
        try:
            payload = {
                "syllabus_content": syllabus_content,
                "pattern": pattern,
                "subject_name": subject_name,
                "course_code": course_code,
                "duration": duration
            }
            response = self.session.post(
                f"{self.base_url}/generate-question-paper",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    def download_document(self, filename: str, save_path: str = None) -> bool:
        """Download generated document"""
        try:
            response = self.session.get(f"{self.base_url}/download/{filename}")
            if response.status_code == 200:
                if save_path is None:
                    save_path = f"downloaded_{filename}"
                
                with open(save_path, 'wb') as f:
                    f.write(response.content)
                return True
            return False
        except Exception as e:
            print(f"Download error: {str(e)}")
            return False

def create_sample_syllabus():
    """Create a sample syllabus file"""
    syllabus_content = """
    COMPUTER SCIENCE FUNDAMENTALS
    Course Code: CS101 | Credits: 3 | Duration: 3 hours
    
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
    """
    
    with open("sample_syllabus.txt", "w", encoding="utf-8") as f:
        f.write(syllabus_content)
    
    print("✅ Sample syllabus created: sample_syllabus.txt")

def create_question_pattern():
    """Create a sample question paper pattern"""
    return {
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
                "instructions": "Answer all questions briefly (2-3 sentences each)"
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
                "instructions": "Write a comprehensive essay with examples"
            }
        ],
        "general_instructions": "All questions are compulsory. Use blue or black ink only. Write clearly and legibly."
    }

def main():
    """Main example function"""
    print("🎓 AI Question Paper Generator - Example Usage")
    print("=" * 60)
    
    # Initialize client
    client = QuestionPaperGeneratorClient()
    
    # Check if API is running
    print("1. Checking API health...")
    if not client.health_check():
        print("❌ API is not running. Please start the server first:")
        print("   python start_server.py")
        return
    print("✅ API is running")
    
    # Create sample syllabus
    print("\n2. Creating sample syllabus...")
    create_sample_syllabus()
    
    # Upload syllabus
    print("\n3. Uploading syllabus...")
    upload_result = client.upload_syllabus("sample_syllabus.txt")
    if "error" in upload_result:
        print(f"❌ Upload failed: {upload_result['error']}")
        return
    print("✅ Syllabus uploaded successfully")
    print(f"   Topics found: {len(upload_result.get('topics', []))}")
    print(f"   Key concepts: {len(upload_result.get('key_concepts', []))}")
    
    # Define question pattern
    print("\n4. Defining question paper pattern...")
    pattern = create_question_pattern()
    pattern_result = client.define_pattern(pattern)
    if "error" in pattern_result:
        print(f"❌ Pattern definition failed: {pattern_result['error']}")
        return
    print("✅ Pattern defined successfully")
    
    # Generate question paper
    print("\n5. Generating question paper...")
    
    # Read syllabus content for generation
    with open("sample_syllabus.txt", "r", encoding="utf-8") as f:
        syllabus_content = f.read()
    
    generation_result = client.generate_question_paper(
        syllabus_content=syllabus_content,
        pattern=pattern,
        subject_name="Computer Science",
        course_code="CS101",
        duration="3 hours"
    )
    
    if "error" in generation_result:
        print(f"❌ Generation failed: {generation_result['error']}")
        return
    
    print("✅ Question paper generated successfully")
    print(f"   Document path: {generation_result.get('document_path')}")
    print(f"   Download URL: {generation_result.get('download_url')}")
    
    # Download document
    print("\n6. Downloading generated document...")
    download_url = generation_result.get('download_url', '')
    if download_url:
        filename = download_url.split('/')[-1]
        if client.download_document(filename, "generated_question_paper.docx"):
            print("✅ Document downloaded successfully")
            print("   Saved as: generated_question_paper.docx")
        else:
            print("❌ Document download failed")
    else:
        print("❌ No download URL provided")
    
    print("\n" + "=" * 60)
    print("🎉 Example completed successfully!")
    print("\nNext steps:")
    print("1. Open 'generated_question_paper.docx' to view the generated question paper")
    print("2. Check the 'generated_documents/' folder for the original file")
    print("3. Modify the pattern in create_question_pattern() to generate different types of questions")
    print("4. Try uploading different syllabus files to test the system")

if __name__ == "__main__":
    main()
