from pydantic import BaseModel, Field
from typing import List, Optional, Literal, Dict
from enum import Enum

class QuestionType(str, Enum):
    SHORT_ANSWER = "short_answer"
    LONG_ANSWER = "long_answer"
    MULTIPLE_CHOICE = "multiple_choice"
    TRUE_FALSE = "true_false"
    FILL_IN_BLANKS = "fill_in_blanks"
    MATCHING = "matching"
    ESSAY = "essay"

class DifficultyLevel(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"

class SectionPattern(BaseModel):
    section_name: str = Field(..., description="Name of the section (e.g., 'Section A')")
    question_type: QuestionType = Field(..., description="Type of questions in this section")
    number_of_questions: int = Field(..., gt=0, description="Number of questions in this section")
    marks_per_question: int = Field(..., gt=0, description="Marks per question")
    difficulty_level: DifficultyLevel = Field(default=DifficultyLevel.MEDIUM, description="Difficulty level")
    instructions: Optional[str] = Field(None, description="Special instructions for this section")

class QuestionPaperPattern(BaseModel):
    subject_name: str = Field(..., description="Name of the subject")
    course_code: str = Field(..., description="Course code")
    total_marks: int = Field(..., gt=0, description="Total marks for the question paper")
    duration: str = Field(default="3 hours", description="Duration of the exam")
    sections: List[SectionPattern] = Field(..., min_items=1, description="List of sections in the question paper")
    general_instructions: Optional[str] = Field(None, description="General instructions for the exam")

class SyllabusUpload(BaseModel):
    content: str = Field(..., description="Extracted text content from syllabus")
    filename: str = Field(..., description="Original filename")
    file_type: str = Field(..., description="Type of uploaded file")

class GeneratedQuestion(BaseModel):
    question_text: str = Field(..., description="The generated question")
    marks: int = Field(..., description="Marks for this question")
    difficulty: DifficultyLevel = Field(..., description="Difficulty level")
    topic: str = Field(..., description="Topic this question covers")
    question_type: QuestionType = Field(..., description="Type of question")

class GeneratedDocument(BaseModel):
    document_path: str = Field(..., description="Path to the generated document")
    filename: str = Field(..., description="Name of the generated file")
    download_url: str = Field(..., description="URL to download the document")
    generation_timestamp: str = Field(..., description="When the document was generated")

class TopicExtraction(BaseModel):
    topics: List[str] = Field(..., description="Extracted topics from syllabus")
    key_concepts: List[str] = Field(..., description="Key concepts identified")
    subject_areas: List[str] = Field(..., description="Main subject areas")
    difficulty_distribution: Dict[str, int] = Field(..., description="Distribution of difficulty levels")

class QuestionGenerationRequest(BaseModel):
    syllabus_content: str = Field(..., description="Processed syllabus content")
    pattern: QuestionPaperPattern = Field(..., description="Question paper pattern")
    subject_name: str = Field(default="Subject", description="Name of the subject")
    course_code: str = Field(default="CS101", description="Course code")
    duration: str = Field(default="3 hours", description="Duration of the exam")
    additional_requirements: Optional[str] = Field(None, description="Additional requirements for question generation")
