#!/usr/bin/env python3
"""
Simple script to demonstrate how to use the AI Question Paper Generator
"""

import requests
import json
import time

# API base URL
BASE_URL = "http://localhost:8000"

def upload_syllabus_file():
    """Upload a syllabus file"""
    print("📤 Uploading syllabus file...")
    
    try:
        with open("sample_syllabus.txt", "rb") as f:
            files = {"file": f}
            response = requests.post(f"{BASE_URL}/upload-syllabus", files=files)
            
        if response.status_code == 200:
            data = response.json()
            print("✅ Syllabus uploaded successfully!")
            print(f"   Topics found: {len(data.get('topics', []))}")
            print(f"   Key concepts: {len(data.get('key_concepts', []))}")
            return data
        else:
            print(f"❌ Upload failed: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ Error uploading: {str(e)}")
        return None

def define_question_pattern():
    """Define question paper pattern"""
    print("\n⚙️  Defining question paper pattern...")
    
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
            print("✅ Pattern defined successfully!")
            return pattern
        else:
            print(f"❌ Pattern definition failed: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ Error defining pattern: {str(e)}")
        return None

def generate_question_paper(syllabus_content, pattern):
    """Generate question paper"""
    print("\n🤖 Generating question paper...")
    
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
            print("✅ Question paper generated successfully!")
            print(f"   Document: {data.get('document_path')}")
            print(f"   Download URL: {data.get('download_url')}")
            return data
        else:
            print(f"❌ Generation failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ Error generating: {str(e)}")
        return None

def download_document(filename):
    """Download the generated document"""
    print(f"\n📥 Downloading document: {filename}")
    
    try:
        response = requests.get(f"{BASE_URL}/download/{filename}")
        
        if response.status_code == 200:
            with open(f"downloaded_{filename}", "wb") as f:
                f.write(response.content)
            print(f"✅ Document downloaded as: downloaded_{filename}")
            return True
        else:
            print(f"❌ Download failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error downloading: {str(e)}")
        return False

def main():
    """Main usage demonstration"""
    print("🎓 AI Question Paper Generator - Usage Demo")
    print("=" * 50)
    
    # Step 1: Upload syllabus
    upload_result = upload_syllabus_file()
    if not upload_result:
        print("❌ Cannot proceed without syllabus upload")
        return
    
    # Step 2: Define pattern
    pattern = define_question_pattern()
    if not pattern:
        print("❌ Cannot proceed without pattern definition")
        return
    
    # Step 3: Generate question paper
    # Read syllabus content for generation
    try:
        with open("sample_syllabus.txt", "r", encoding="utf-8") as f:
            syllabus_content = f.read()
    except:
        print("❌ Cannot read syllabus file")
        return
    
    generation_result = generate_question_paper(syllabus_content, pattern)
    if not generation_result:
        print("❌ Question paper generation failed")
        return
    
    # Step 4: Download document
    download_url = generation_result.get('download_url', '')
    if download_url:
        filename = download_url.split('/')[-1]
        download_document(filename)
    
    print("\n" + "=" * 50)
    print("🎉 Demo completed successfully!")
    print("\n📚 What you can do next:")
    print("1. Open the generated Word document to see the questions")
    print("2. Try different question patterns and difficulty levels")
    print("3. Upload different syllabus files")
    print("4. Use the web interface at http://localhost:8000/docs")
    print("5. Develop mobile apps using the mobile_apps/ folder")

if __name__ == "__main__":
    main()
