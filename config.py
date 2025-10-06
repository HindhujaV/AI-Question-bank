"""
Configuration settings for AI Question Paper Generator
"""

import os
from typing import List

class Settings:
    """Application settings"""
    
    # Server configuration
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"
    
    # File upload configuration
    MAX_FILE_SIZE_MB: int = int(os.getenv("MAX_FILE_SIZE_MB", "10"))
    ALLOWED_FILE_TYPES: List[str] = os.getenv("ALLOWED_FILE_TYPES", "pdf,txt").split(",")
    UPLOAD_DIR: str = "temp_uploads"
    OUTPUT_DIR: str = "generated_documents"
    
    # NLP configuration
    SPACY_MODEL: str = os.getenv("SPACY_MODEL", "en_core_web_sm")
    USE_ADVANCED_NLP: bool = os.getenv("USE_ADVANCED_NLP", "True").lower() == "true"
    
    # Question generation configuration
    MAX_QUESTIONS_PER_SECTION: int = int(os.getenv("MAX_QUESTIONS_PER_SECTION", "20"))
    DEFAULT_MARKS_PER_QUESTION: int = int(os.getenv("DEFAULT_MARKS_PER_QUESTION", "5"))
    
    # Document generation configuration
    DOCUMENT_TITLE_FONT_SIZE: int = 18
    SECTION_HEADER_FONT_SIZE: int = 14
    QUESTION_FONT_SIZE: int = 11
    FONT_FAMILY: str = "Times New Roman"
    
    # Cleanup configuration
    TEMP_FILE_CLEANUP_HOURS: int = int(os.getenv("TEMP_FILE_CLEANUP_HOURS", "24"))
    MAX_GENERATED_DOCUMENTS: int = int(os.getenv("MAX_GENERATED_DOCUMENTS", "100"))
    
    # API configuration
    API_TITLE: str = "AI-Based Question Paper Generator"
    API_DESCRIPTION: str = "Backend API for generating question papers from syllabus content"
    API_VERSION: str = "1.0.0"
    
    # CORS configuration
    CORS_ORIGINS: List[str] = os.getenv("CORS_ORIGINS", "*").split(",")
    CORS_METHODS: List[str] = ["GET", "POST", "PUT", "DELETE"]
    CORS_HEADERS: List[str] = ["*"]
    
    @classmethod
    def get_upload_path(cls) -> str:
        """Get the upload directory path"""
        return os.path.abspath(cls.UPLOAD_DIR)
    
    @classmethod
    def get_output_path(cls) -> str:
        """Get the output directory path"""
        return os.path.abspath(cls.OUTPUT_DIR)
    
    @classmethod
    def validate_file_type(cls, filename: str) -> bool:
        """Validate if file type is allowed"""
        if not filename:
            return False
        
        file_extension = os.path.splitext(filename.lower())[1][1:]  # Remove the dot
        return file_extension in cls.ALLOWED_FILE_TYPES
    
    @classmethod
    def get_max_file_size_bytes(cls) -> int:
        """Get maximum file size in bytes"""
        return cls.MAX_FILE_SIZE_MB * 1024 * 1024

# Create settings instance
settings = Settings()
