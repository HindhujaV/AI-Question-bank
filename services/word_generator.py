from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.shared import OxmlElement, qn
from typing import List, Dict, Any
import os
from datetime import datetime
import logging

from models.schemas import QuestionPaperPattern, GeneratedQuestion

logger = logging.getLogger(__name__)

class WordDocumentGenerator:
    """
    Service for generating professional Word documents for question papers
    """
    
    def __init__(self):
        self.output_dir = "generated_documents"
        os.makedirs(self.output_dir, exist_ok=True)
    
    def create_question_paper(
        self,
        subject_name: str,
        course_code: str,
        duration: str,
        questions: Dict[str, List[GeneratedQuestion]],
        pattern: QuestionPaperPattern
    ) -> str:
        """
        Create a professional question paper document
        
        Args:
            subject_name: Name of the subject
            course_code: Course code
            duration: Duration of the exam
            questions: Dictionary of questions by section
            pattern: Question paper pattern
            
        Returns:
            str: Path to the generated document
        """
        try:
            # Create new document
            doc = Document()
            
            # Set up document styles
            self._setup_document_styles(doc)
            
            # Add header
            self._add_header(doc, subject_name, course_code, duration)
            
            # Add general instructions
            if pattern.general_instructions:
                self._add_general_instructions(doc, pattern.general_instructions)
            
            # Add sections
            for section_name, section_questions in questions.items():
                self._add_section(doc, section_name, section_questions, pattern)
            
            # Add footer
            self._add_footer(doc)
            
            # Save document
            filename = f"{course_code}_{subject_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
            filepath = os.path.join(self.output_dir, filename)
            doc.save(filepath)
            
            logger.info(f"Question paper generated successfully: {filepath}")
            return filepath
            
        except Exception as e:
            logger.error(f"Error creating question paper: {str(e)}")
            raise Exception(f"Failed to create question paper: {str(e)}")
    
    def _setup_document_styles(self, doc: Document):
        """
        Set up document styles for professional formatting
        """
        # Title style
        title_style = doc.styles.add_style('QuestionPaperTitle', WD_STYLE_TYPE.PARAGRAPH)
        title_style.font.name = 'Times New Roman'
        title_style.font.size = Pt(18)
        title_style.font.bold = True
        title_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Header style
        header_style = doc.styles.add_style('QuestionPaperHeader', WD_STYLE_TYPE.PARAGRAPH)
        header_style.font.name = 'Times New Roman'
        header_style.font.size = Pt(12)
        header_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Section style
        section_style = doc.styles.add_style('QuestionPaperSection', WD_STYLE_TYPE.PARAGRAPH)
        section_style.font.name = 'Times New Roman'
        section_style.font.size = Pt(14)
        section_style.font.bold = True
        section_style.paragraph_format.space_after = Pt(12)
        
        # Question style
        question_style = doc.styles.add_style('QuestionPaperQuestion', WD_STYLE_TYPE.PARAGRAPH)
        question_style.font.name = 'Times New Roman'
        question_style.font.size = Pt(11)
        question_style.paragraph_format.space_after = Pt(6)
        question_style.paragraph_format.left_indent = Inches(0.5)
    
    def _add_header(self, doc: Document, subject_name: str, course_code: str, duration: str):
        """
        Add document header with subject information
        """
        # Title
        title = doc.add_paragraph()
        title.style = 'QuestionPaperTitle'
        title.add_run(f"QUESTION PAPER").bold = True
        
        # Subject information
        subject_info = doc.add_paragraph()
        subject_info.style = 'QuestionPaperHeader'
        subject_info.add_run(f"Subject: {subject_name}").bold = True
        
        course_info = doc.add_paragraph()
        course_info.style = 'QuestionPaperHeader'
        course_info.add_run(f"Course Code: {course_code}").bold = True
        
        duration_info = doc.add_paragraph()
        duration_info.style = 'QuestionPaperHeader'
        duration_info.add_run(f"Duration: {duration}").bold = True
        
        # Add some space
        doc.add_paragraph()
    
    def _add_general_instructions(self, doc: Document, instructions: str):
        """
        Add general instructions section
        """
        # Instructions header
        instructions_header = doc.add_paragraph()
        instructions_header.style = 'QuestionPaperSection'
        instructions_header.add_run("GENERAL INSTRUCTIONS:").bold = True
        
        # Instructions content
        instructions_para = doc.add_paragraph()
        instructions_para.style = 'QuestionPaperQuestion'
        instructions_para.add_run(instructions)
        
        # Add space
        doc.add_paragraph()
    
    def _add_section(self, doc: Document, section_name: str, questions: List[GeneratedQuestion], pattern: QuestionPaperPattern):
        """
        Add a section with questions
        """
        # Find section pattern
        section_pattern = None
        for section in pattern.sections:
            if section.section_name == section_name:
                section_pattern = section
                break
        
        if not section_pattern:
            return
        
        # Section header
        section_header = doc.add_paragraph()
        section_header.style = 'QuestionPaperSection'
        section_header.add_run(f"{section_name}").bold = True
        
        # Section instructions
        if section_pattern.instructions:
            instructions = doc.add_paragraph()
            instructions.style = 'QuestionPaperQuestion'
            instructions.add_run(f"Instructions: {section_pattern.instructions}")
        
        # Add questions
        for i, question in enumerate(questions, 1):
            self._add_question(doc, question, i, section_pattern)
        
        # Add space between sections
        doc.add_paragraph()
    
    def _add_question(self, doc: Document, question: GeneratedQuestion, question_number: int, section_pattern):
        """
        Add a single question to the document
        """
        # Question number and text
        question_para = doc.add_paragraph()
        question_para.style = 'QuestionPaperQuestion'
        
        # Question number
        question_para.add_run(f"Q{question_number}. ").bold = True
        
        # Question text
        question_para.add_run(question.question_text)
        
        # Add marks
        marks_text = f" [{section_pattern.marks_per_question} marks]"
        question_para.add_run(marks_text).italic = True
        
        # Add options for multiple choice questions
        if question.question_type.value == "multiple_choice":
            self._add_multiple_choice_options(doc, question)
        
        # Add space after question
        doc.add_paragraph()
    
    def _add_multiple_choice_options(self, doc: Document, question: GeneratedQuestion):
        """
        Add multiple choice options
        """
        # This is a simplified version - in a real implementation,
        # you would generate proper options based on the question content
        options = ['A) Option A', 'B) Option B', 'C) Option C', 'D) Option D']
        
        for option in options:
            option_para = doc.add_paragraph()
            option_para.style = 'QuestionPaperQuestion'
            option_para.paragraph_format.left_indent = Inches(1.0)
            option_para.add_run(option)
    
    def _add_footer(self, doc: Document):
        """
        Add document footer
        """
        # Add page break
        doc.add_page_break()
        
        # Footer content
        footer = doc.add_paragraph()
        footer.style = 'QuestionPaperHeader'
        footer.add_run("--- End of Question Paper ---").bold = True
        
        # Add generation timestamp
        timestamp = doc.add_paragraph()
        timestamp.style = 'QuestionPaperHeader'
        timestamp.add_run(f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}").italic = True
    
    def create_question_bank_document(
        self,
        subject_name: str,
        course_code: str,
        questions: List[GeneratedQuestion]
    ) -> str:
        """
        Create a question bank document
        
        Args:
            subject_name: Name of the subject
            course_code: Course code
            questions: List of questions
            
        Returns:
            str: Path to the generated document
        """
        try:
            doc = Document()
            self._setup_document_styles(doc)
            
            # Title
            title = doc.add_paragraph()
            title.style = 'QuestionPaperTitle'
            title.add_run(f"QUESTION BANK").bold = True
            
            # Subject information
            subject_info = doc.add_paragraph()
            subject_info.style = 'QuestionPaperHeader'
            subject_info.add_run(f"Subject: {subject_name}").bold = True
            
            course_info = doc.add_paragraph()
            course_info.style = 'QuestionPaperHeader'
            course_info.add_run(f"Course Code: {course_code}").bold = True
            
            doc.add_paragraph()
            
            # Add questions
            for i, question in enumerate(questions, 1):
                self._add_question_bank_item(doc, question, i)
            
            # Save document
            filename = f"{course_code}_QuestionBank_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
            filepath = os.path.join(self.output_dir, filename)
            doc.save(filepath)
            
            return filepath
            
        except Exception as e:
            logger.error(f"Error creating question bank: {str(e)}")
            raise Exception(f"Failed to create question bank: {str(e)}")
    
    def _add_question_bank_item(self, doc: Document, question: GeneratedQuestion, question_number: int):
        """
        Add a question bank item
        """
        # Question header
        question_header = doc.add_paragraph()
        question_header.style = 'QuestionPaperSection'
        question_header.add_run(f"Question {question_number}").bold = True
        
        # Question details
        details = doc.add_paragraph()
        details.style = 'QuestionPaperQuestion'
        details.add_run(f"Type: {question.question_type.value.replace('_', ' ').title()}")
        details.add_run(f" | Difficulty: {question.difficulty.value.title()}")
        details.add_run(f" | Marks: {question.marks}")
        details.add_run(f" | Topic: {question.topic}")
        
        # Question text
        question_para = doc.add_paragraph()
        question_para.style = 'QuestionPaperQuestion'
        question_para.add_run(question.question_text)
        
        # Add space
        doc.add_paragraph()
