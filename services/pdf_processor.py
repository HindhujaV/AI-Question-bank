import PyPDF2
import fitz  # PyMuPDF
from typing import Optional
import logging

logger = logging.getLogger(__name__)

class PDFProcessor:
    """
    Service for extracting text content from PDF files
    """
    
    def __init__(self):
        self.supported_formats = ['.pdf']
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        """
        Extract text content from PDF file using multiple methods for better accuracy
        
        Args:
            file_path (str): Path to the PDF file
            
        Returns:
            str: Extracted text content
        """
        try:
            # Method 1: Try PyMuPDF (fitz) first for better text extraction
            text = self._extract_with_pymupdf(file_path)
            if text and len(text.strip()) > 50:  # Minimum content check
                return text
            
            # Method 2: Fallback to PyPDF2
            text = self._extract_with_pypdf2(file_path)
            if text and len(text.strip()) > 50:
                return text
            
            raise Exception("Could not extract meaningful text from PDF")
            
        except Exception as e:
            logger.error(f"Error extracting text from PDF: {str(e)}")
            raise Exception(f"Failed to extract text from PDF: {str(e)}")
    
    def _extract_with_pymupdf(self, file_path: str) -> str:
        """
        Extract text using PyMuPDF (fitz) - better for complex layouts
        """
        try:
            doc = fitz.open(file_path)
            text = ""
            
            for page_num in range(doc.page_count):
                page = doc[page_num]
                text += page.get_text()
            
            doc.close()
            return text.strip()
            
        except Exception as e:
            logger.warning(f"PyMuPDF extraction failed: {str(e)}")
            return ""
    
    def _extract_with_pypdf2(self, file_path: str) -> str:
        """
        Extract text using PyPDF2 - fallback method
        """
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text += page.extract_text()
                
                return text.strip()
                
        except Exception as e:
            logger.warning(f"PyPDF2 extraction failed: {str(e)}")
            return ""
    
    def get_pdf_metadata(self, file_path: str) -> dict:
        """
        Extract metadata from PDF file
        
        Args:
            file_path (str): Path to the PDF file
            
        Returns:
            dict: PDF metadata
        """
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                metadata = pdf_reader.metadata
                
                return {
                    "title": metadata.get('/Title', 'Unknown'),
                    "author": metadata.get('/Author', 'Unknown'),
                    "subject": metadata.get('/Subject', 'Unknown'),
                    "creator": metadata.get('/Creator', 'Unknown'),
                    "pages": len(pdf_reader.pages),
                    "creation_date": metadata.get('/CreationDate', 'Unknown')
                }
                
        except Exception as e:
            logger.error(f"Error extracting PDF metadata: {str(e)}")
            return {}
    
    def validate_pdf(self, file_path: str) -> bool:
        """
        Validate if the PDF file is readable and not corrupted
        
        Args:
            file_path (str): Path to the PDF file
            
        Returns:
            bool: True if PDF is valid, False otherwise
        """
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                # Try to access first page to check if PDF is readable
                if len(pdf_reader.pages) > 0:
                    first_page = pdf_reader.pages[0]
                    first_page.extract_text()
                return True
                
        except Exception as e:
            logger.error(f"PDF validation failed: {str(e)}")
            return False
