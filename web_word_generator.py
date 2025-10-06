#!/usr/bin/env python3
"""
Web-based Word Document Generator
Creates proper Word documents with actual questions from given data
"""

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.shared import OxmlElement, qn
import os
import json
import random
from datetime import datetime
import tempfile
import base64

class WebWordGenerator:
    def __init__(self):
        self.document = None
        
    def create_question_paper(self, data):
        """Create a complete question paper document from web data"""
        self.document = Document()
        
        # Set up document properties
        self.document.core_properties.title = f"{data['course_code']} - {data['subject_name']} Question Paper"
        self.document.core_properties.author = "AI Question Paper Generator"
        self.document.core_properties.created = datetime.now()
        
        # Create header
        self._create_header(data)
        
        # Create instructions
        self._create_instructions(data)
        
        # Create sections with questions
        self._create_sections(data)
        
        # Create footer
        self._create_footer(data)
        
        return self.document
    
    def _create_header(self, data):
        """Create document header"""
        # Title
        title = self.document.add_heading(f"{data['subject_name']} Question Paper", 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Course details
        course_info = self.document.add_paragraph()
        course_info.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        course_info.add_run(f"Course Code: {data['course_code']}\n").bold = True
        course_info.add_run(f"Duration: {data['duration']}\n").bold = True
        course_info.add_run(f"Total Marks: {data['total_marks']}\n").bold = True
        course_info.add_run(f"Date: {datetime.now().strftime('%B %d, %Y')}\n").bold = True
        
        # Add some space
        self.document.add_paragraph()
    
    def _create_instructions(self, data):
        """Create general instructions"""
        instructions_heading = self.document.add_heading("General Instructions", level=1)
        instructions_heading.alignment = WD_ALIGN_PARAGRAPH.LEFT
        
        instructions = self.document.add_paragraph()
        instructions.add_run("1. ").bold = True
        instructions.add_run("All questions are compulsory.\n")
        
        instructions.add_run("2. ").bold = True
        instructions.add_run("Read all questions carefully before attempting.\n")
        
        instructions.add_run("3. ").bold = True
        instructions.add_run("Use blue or black ink only.\n")
        
        instructions.add_run("4. ").bold = True
        instructions.add_run("Write clearly and legibly.\n")
        
        instructions.add_run("5. ").bold = True
        instructions.add_run("Show all working for calculation-based questions.\n")
        
        instructions.add_run("6. ").bold = True
        instructions.add_run("Answer questions in the order given.\n")
        
        # Add space
        self.document.add_paragraph()
    
    def _create_sections(self, data):
        """Create question sections"""
        sections = data.get('sections', [])
        syllabus_content = data.get('syllabus_content', '')
        
        for i, section in enumerate(sections, 1):
            self._create_section_header(section, i)
            self._create_questions_for_section(section, i, syllabus_content)
            self.document.add_paragraph()  # Add space between sections
    
    def _create_section_header(self, section, section_num):
        """Create section header"""
        section_heading = self.document.add_heading(f"{section['section_name']}", level=1)
        
        # Section details
        section_info = self.document.add_paragraph()
        section_info.add_run(f"Question Type: ").bold = True
        section_info.add_run(f"{section['question_type'].replace('_', ' ').title()}\n")
        
        section_info.add_run(f"Number of Questions: ").bold = True
        section_info.add_run(f"{section['number_of_questions']}\n")
        
        section_info.add_run(f"Marks per Question: ").bold = True
        section_info.add_run(f"{section['marks_per_question']}\n")
        
        section_info.add_run(f"Total Marks: ").bold = True
        section_info.add_run(f"{section['number_of_questions'] * section['marks_per_question']}\n")
        
        section_info.add_run(f"Difficulty Level: ").bold = True
        section_info.add_run(f"{section['difficulty_level'].title()}\n")
        
        if section.get('instructions'):
            section_info.add_run(f"Instructions: ").bold = True
            section_info.add_run(f"{section['instructions']}\n")
        
        self.document.add_paragraph()
    
    def _create_questions_for_section(self, section, section_num, syllabus_content):
        """Create questions for a section"""
        question_type = section['question_type']
        num_questions = section['number_of_questions']
        marks_per_question = section['marks_per_question']
        difficulty = section['difficulty_level']
        
        for i in range(1, num_questions + 1):
            self._create_question(question_type, i, marks_per_question, difficulty, syllabus_content)
            self.document.add_paragraph()  # Space between questions
    
    def _create_question(self, question_type, question_num, marks, difficulty, syllabus_content):
        """Create individual questions based on type"""
        question_para = self.document.add_paragraph()
        question_para.add_run(f"Q{question_num}. ").bold = True
        
        if question_type == 'short_answer':
            self._create_short_answer_question(question_para, marks, difficulty, syllabus_content)
        elif question_type == 'long_answer':
            self._create_long_answer_question(question_para, marks, difficulty, syllabus_content)
        elif question_type == 'multiple_choice':
            self._create_multiple_choice_question(question_para, marks, difficulty, syllabus_content)
        elif question_type == 'true_false':
            self._create_true_false_question(question_para, marks, difficulty, syllabus_content)
        else:
            self._create_general_question(question_para, marks, difficulty, syllabus_content)
        
        # Add marks
        question_para.add_run(f" [{marks} marks]").bold = True
    
    def _create_short_answer_question(self, para, marks, difficulty, syllabus_content):
        """Create short answer questions"""
        topics = self._extract_topics_from_syllabus(syllabus_content)
        topic = self._get_random_topic(topics)
        
        # Create specific questions based on syllabus content
        questions = [
            f"Explain the concept of {topic} and its importance in computer science.",
            f"What are the key characteristics of {topic}?",
            f"Describe the working principle of {topic}.",
            f"How does {topic} differ from traditional approaches?",
            f"List the main components of {topic}.",
            f"What are the applications of {topic} in real-world scenarios?",
            f"Explain the role of {topic} in software development.",
            f"What are the advantages of using {topic}?",
            f"Describe the implementation of {topic}.",
            f"How is {topic} used in modern programming?"
        ]
        
        question_text = random.choice(questions)
        para.add_run(question_text)
    
    def _create_long_answer_question(self, para, marks, difficulty, syllabus_content):
        """Create long answer questions"""
        topics = self._extract_topics_from_syllabus(syllabus_content)
        topic1 = self._get_random_topic(topics)
        topic2 = self._get_random_topic(topics)
        
        # Create specific long answer questions based on syllabus content
        questions = [
            f"Explain in detail the concept of {topic1}. Discuss its working principle, advantages, disadvantages, and provide real-world examples.",
            f"Compare and contrast {topic1} with {topic2}. Analyze their similarities, differences, and use cases in software development.",
            f"Describe the implementation of {topic1} in detail. Include algorithm steps, complexity analysis, and practical applications.",
            f"Discuss the role of {topic1} in modern computer science. Explain its importance, applications, and future prospects.",
            f"Analyze the design and implementation of {topic1}. Discuss its key features, benefits, and limitations with examples.",
            f"Explain how {topic1} works in practice. Provide detailed explanation with examples, use cases, and implementation details.",
            f"Critically evaluate {topic1} and its impact on software development. Discuss advantages, disadvantages, and provide recommendations.",
            f"Describe the architecture and components of {topic1}. Explain how they work together and provide implementation examples.",
            f"Discuss the evolution and development of {topic1}. Explain its current state, challenges, and future directions.",
            f"Explain the theoretical foundations of {topic1}. Discuss its mathematical basis, algorithms, and practical implementations."
        ]
        
        question_text = random.choice(questions)
        para.add_run(question_text)
    
    def _create_multiple_choice_question(self, para, marks, difficulty, syllabus_content):
        """Create multiple choice questions"""
        topics = self._extract_topics_from_syllabus(syllabus_content)
        topic = self._get_random_topic(topics)
        
        question_text = f"Which of the following best describes {topic}?"
        para.add_run(question_text)
        
        # Add options
        options = [
            f"A) Option A related to {topic}",
            f"B) Option B related to {topic}",
            f"C) Option C related to {topic}",
            f"D) Option D related to {topic}"
        ]
        
        for option in options:
            self.document.add_paragraph(option, style='List Bullet')
    
    def _create_true_false_question(self, para, marks, difficulty, syllabus_content):
        """Create true/false questions"""
        topics = self._extract_topics_from_syllabus(syllabus_content)
        topic = self._get_random_topic(topics)
        
        question_text = f"State whether the following statement is True or False: '{topic} is an important concept in computer science.'"
        para.add_run(question_text)
    
    def _create_general_question(self, para, marks, difficulty, syllabus_content):
        """Create general questions"""
        topics = self._extract_topics_from_syllabus(syllabus_content)
        topic = self._get_random_topic(topics)
        
        question_text = f"Write a brief note on {topic} and its significance."
        para.add_run(question_text)
    
    def _extract_topics_from_syllabus(self, syllabus_content):
        """Extract topics from syllabus content"""
        if not syllabus_content:
            return ["Programming", "Data Structures", "Algorithms", "Computer Science"]
        
        # Simple topic extraction
        topics = []
        lines = syllabus_content.split('\n')
        
        for line in lines:
            line = line.strip()
            if line and not line.startswith('-') and not line.startswith('Unit'):
                # Extract potential topics
                words = line.split()
                for word in words:
                    if len(word) > 3 and word.isalpha():
                        topics.append(word)
        
        return topics[:10] if topics else ["Programming", "Data Structures", "Algorithms"]
    
    def _get_random_topic(self, topics):
        """Get a random topic from the list"""
        return random.choice(topics) if topics else "Computer Science"
    
    def _create_footer(self, data):
        """Create document footer"""
        self.document.add_paragraph()
        self.document.add_paragraph()
        
        footer = self.document.add_paragraph()
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        footer.add_run("--- End of Question Paper ---").bold = True
        
        # Add space for answers
        self.document.add_paragraph()
        self.document.add_paragraph()
        self.document.add_paragraph()
        
        answer_space = self.document.add_paragraph()
        answer_space.add_run("Answer Space:").bold = True
        
        # Add ruled lines for answers
        for i in range(20):
            self.document.add_paragraph("_" * 80)
    
    def save_document(self, filename):
        """Save the document to file"""
        if self.document:
            self.document.save(filename)
            return True
        return False
    
    def get_document_bytes(self):
        """Get document as bytes for web download"""
        if self.document:
            # Save to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.docx') as tmp_file:
                self.document.save(tmp_file.name)
                with open(tmp_file.name, 'rb') as f:
                    return f.read()
        return None

def generate_question_paper_from_web_data(data):
    """Generate a complete question paper document from web data"""
    generator = WebWordGenerator()
    document = generator.create_question_paper(data)
    
    # Generate filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{data['course_code']}_{data['subject_name'].replace(' ', '_')}_QuestionPaper_{timestamp}.docx"
    
    # Get document bytes
    doc_bytes = generator.get_document_bytes()
    
    if doc_bytes:
        return filename, doc_bytes
    return None, None

# Test function
if __name__ == "__main__":
    # Sample data
    sample_data = {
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
                'instructions': 'Answer all questions briefly'
            },
            {
                'section_name': 'Section B',
                'question_type': 'long_answer',
                'number_of_questions': 3,
                'marks_per_question': 15,
                'difficulty_level': 'medium',
                'instructions': 'Answer any two questions in detail'
            }
        ],
        'syllabus_content': 'Computer Science Fundamentals\n\nUnit 1: Introduction to Programming\n- Basic concepts of programming\n- Variables, data types, and operators\n\nUnit 2: Data Structures\n- Arrays and linked lists\n- Stacks and queues\n\nUnit 3: Algorithms\n- Sorting algorithms\n- Searching algorithms'
    }
    
    # Generate document
    filename, doc_bytes = generate_question_paper_from_web_data(sample_data)
    if filename and doc_bytes:
        print(f"Question paper generated successfully: {filename}")
        print(f"Document size: {len(doc_bytes)} bytes")
    else:
        print("Failed to generate question paper")
