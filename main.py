from fastapi import FastAPI, File, UploadFile, HTTPException, Depends
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
import tempfile
from typing import List, Dict, Any
import json

from services.pdf_processor import PDFProcessor
from services.nlp_processor import NLPProcessor
from services.question_generator import QuestionGenerator
from services.word_generator import WordDocumentGenerator
from models.schemas import QuestionPaperPattern, SyllabusUpload, GeneratedDocument, QuestionGenerationRequest
from utils.file_utils import save_upload_file, cleanup_temp_files

app = FastAPI(
    title="AI-Based Question Paper Generator",
    description="Backend API for generating question papers from syllabus content",
    version="1.0.0"
)

# CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
pdf_processor = PDFProcessor()
nlp_processor = NLPProcessor()
question_generator = QuestionGenerator()
word_generator = WordDocumentGenerator()

@app.get("/")
async def root():
    return {"message": "AI-Based Question Paper Generator API", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

@app.post("/upload-syllabus")
async def upload_syllabus(file: UploadFile = File(...)):
    """
    Upload syllabus file (PDF or text) and extract content
    """
    try:
        # Validate file type
        if not file.filename.lower().endswith(('.pdf', '.txt')):
            raise HTTPException(status_code=400, detail="Only PDF and TXT files are supported")
        
        # Save uploaded file temporarily
        temp_file_path = await save_upload_file(file)
        
        # Extract text based on file type
        if file.filename.lower().endswith('.pdf'):
            extracted_text = pdf_processor.extract_text_from_pdf(temp_file_path)
        else:
            with open(temp_file_path, 'r', encoding='utf-8') as f:
                extracted_text = f.read()
        
        # Clean up temp file
        cleanup_temp_files([temp_file_path])
        
        # Process text with NLP
        processed_content = nlp_processor.process_syllabus(extracted_text)
        
        return {
            "message": "Syllabus uploaded and processed successfully",
            "filename": file.filename,
            "content_length": len(extracted_text),
            "topics": processed_content.get("topics", []),
            "key_concepts": processed_content.get("key_concepts", [])
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing syllabus: {str(e)}")

@app.post("/define-pattern")
async def define_question_pattern(pattern: QuestionPaperPattern):
    """
    Define the structure and pattern for the question paper
    """
    try:
        # Validate pattern
        total_marks = sum(section.marks_per_question * section.number_of_questions 
                         for section in pattern.sections)
        
        if total_marks != pattern.total_marks:
            raise HTTPException(
                status_code=400, 
                detail=f"Total marks mismatch. Calculated: {total_marks}, Expected: {pattern.total_marks}"
            )
        
        return {
            "message": "Question paper pattern defined successfully",
            "pattern": pattern.dict(),
            "validation": "passed"
        }
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error validating pattern: {str(e)}")

@app.post("/generate-question-paper")
async def generate_question_paper(request: QuestionGenerationRequest):
    """
    Generate question paper based on syllabus content and defined pattern
    """
    try:
        # Process syllabus content
        processed_content = nlp_processor.process_syllabus(request.syllabus_content)
        
        # Generate questions for each section
        generated_questions = {}
        for section in request.pattern.sections:
            section_questions = question_generator.generate_questions(
                syllabus_content=processed_content,
                section_name=section.section_name,
                question_type=section.question_type,
                number_of_questions=section.number_of_questions,
                marks_per_question=section.marks_per_question,
                difficulty_level=section.difficulty_level
            )
            generated_questions[section.section_name] = section_questions
        
        # Generate Word document
        doc_path = word_generator.create_question_paper(
            subject_name=request.subject_name,
            course_code=request.course_code,
            duration=request.duration,
            questions=generated_questions,
            pattern=request.pattern
        )
        
        return {
            "message": "Question paper generated successfully",
            "document_path": doc_path,
            "download_url": f"/download/{os.path.basename(doc_path)}"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating question paper: {str(e)}")

@app.get("/download/{filename}")
async def download_document(filename: str):
    """
    Download the generated question paper document
    """
    try:
        file_path = f"generated_documents/{filename}"
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="Document not found")
        
        return FileResponse(
            path=file_path,
            filename=filename,
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error downloading document: {str(e)}")

@app.get("/suggested-nlp-models")
async def get_suggested_nlp_models():
    """
    Get information about suggested NLP models for question generation
    """
    return {
        "models": [
            {
                "name": "T5-base",
                "description": "Google's T5 model for text-to-text generation",
                "use_case": "Question generation from text passages",
                "installation": "pip install transformers torch"
            },
            {
                "name": "GPT-2",
                "description": "OpenAI's GPT-2 for text generation",
                "use_case": "Creative question generation",
                "installation": "pip install transformers"
            },
            {
                "name": "spaCy",
                "description": "Industrial-strength NLP library",
                "use_case": "Named entity recognition and text processing",
                "installation": "pip install spacy"
            },
            {
                "name": "NLTK",
                "description": "Natural Language Toolkit",
                "use_case": "Text preprocessing and analysis",
                "installation": "pip install nltk"
            }
        ],
        "recommendations": [
            "Use T5-base for high-quality question generation",
            "Combine spaCy for text preprocessing",
            "Use NLTK for additional text analysis features"
        ]
    }

if __name__ == "__main__":
    # Create necessary directories
    os.makedirs("generated_documents", exist_ok=True)
    os.makedirs("temp_uploads", exist_ok=True)
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
