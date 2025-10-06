#!/usr/bin/env python3
"""
Test mobile interface HTML for errors
"""

import os
import re

def check_html_errors():
    """Check mobile interface HTML for errors"""
    print("Checking mobile interface HTML for errors...")
    
    html_file = "mobile_interface.html"
    errors = []
    
    if not os.path.exists(html_file):
        errors.append("mobile_interface.html file not found")
        return errors
    
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check for HTML structure issues
    if '<!DOCTYPE html>' not in content:
        errors.append("Missing DOCTYPE declaration")
    
    if '<html' not in content:
        errors.append("Missing <html> tag")
    
    if '</html>' not in content:
        errors.append("Missing closing </html> tag")
    
    if '<head>' not in content:
        errors.append("Missing <head> section")
    
    if '<body>' not in content:
        errors.append("Missing <body> section")
    
    # Check for JavaScript issues
    if 'function uploadSyllabus()' not in content:
        errors.append("Missing uploadSyllabus function")
    
    if 'function definePattern()' not in content:
        errors.append("Missing definePattern function")
    
    if 'function generateQuestions()' not in content:
        errors.append("Missing generateQuestions function")
    
    # Check for API base URL
    if 'http://192.168.1.4:8000' not in content:
        errors.append("API base URL not found or incorrect")
    
    # Check for form elements
    if 'id="syllabusFile"' not in content:
        errors.append("Missing syllabus file input")
    
    if 'id="subjectName"' not in content:
        errors.append("Missing subject name input")
    
    if 'id="courseCode"' not in content:
        errors.append("Missing course code input")
    
    # Check for CSS issues
    if '<style>' not in content:
        errors.append("Missing CSS styles")
    
    # Check for potential encoding issues
    emoji_count = content.count('🎓') + content.count('📤') + content.count('⚙️') + content.count('🤖')
    if emoji_count > 0:
        errors.append(f"Found {emoji_count} emoji characters that might cause encoding issues")
    
    return errors

def main():
    """Main function"""
    print("Mobile Interface HTML Error Checker")
    print("=" * 40)
    
    errors = check_html_errors()
    
    if errors:
        print(f"Found {len(errors)} errors:")
        for i, error in enumerate(errors, 1):
            print(f"{i}. {error}")
    else:
        print("No errors found in mobile interface HTML")
    
    return len(errors) == 0

if __name__ == "__main__":
    main()
