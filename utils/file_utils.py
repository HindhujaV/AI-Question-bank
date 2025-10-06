import os
import shutil
import tempfile
from typing import List
import logging

logger = logging.getLogger(__name__)

async def save_upload_file(upload_file) -> str:
    """
    Save uploaded file to temporary location
    
    Args:
        upload_file: FastAPI UploadFile object
        
    Returns:
        str: Path to saved file
    """
    try:
        # Create temp directory if it doesn't exist
        temp_dir = "temp_uploads"
        os.makedirs(temp_dir, exist_ok=True)
        
        # Generate unique filename
        file_extension = os.path.splitext(upload_file.filename)[1]
        temp_file = tempfile.NamedTemporaryFile(
            delete=False, 
            suffix=file_extension, 
            dir=temp_dir
        )
        
        # Write file content
        content = await upload_file.read()
        temp_file.write(content)
        temp_file.close()
        
        return temp_file.name
        
    except Exception as e:
        logger.error(f"Error saving upload file: {str(e)}")
        raise Exception(f"Failed to save uploaded file: {str(e)}")

def cleanup_temp_files(file_paths: List[str]):
    """
    Clean up temporary files
    
    Args:
        file_paths: List of file paths to delete
    """
    for file_path in file_paths:
        try:
            if os.path.exists(file_path):
                os.unlink(file_path)
                logger.info(f"Cleaned up temp file: {file_path}")
        except Exception as e:
            logger.warning(f"Could not delete temp file {file_path}: {str(e)}")

def cleanup_old_files(directory: str, max_age_hours: int = 24):
    """
    Clean up old files from a directory
    
    Args:
        directory: Directory to clean
        max_age_hours: Maximum age of files in hours
    """
    try:
        if not os.path.exists(directory):
            return
        
        current_time = os.path.getctime(directory)
        max_age_seconds = max_age_hours * 3600
        
        for filename in os.listdir(directory):
            file_path = os.path.join(directory, filename)
            if os.path.isfile(file_path):
                file_age = current_time - os.path.getctime(file_path)
                if file_age > max_age_seconds:
                    os.unlink(file_path)
                    logger.info(f"Cleaned up old file: {file_path}")
                    
    except Exception as e:
        logger.warning(f"Error cleaning up old files: {str(e)}")

def validate_file_type(filename: str, allowed_extensions: List[str]) -> bool:
    """
    Validate file type based on extension
    
    Args:
        filename: Name of the file
        allowed_extensions: List of allowed extensions
        
    Returns:
        bool: True if file type is allowed
    """
    if not filename:
        return False
    
    file_extension = os.path.splitext(filename.lower())[1]
    return file_extension in allowed_extensions

def get_file_size_mb(file_path: str) -> float:
    """
    Get file size in MB
    
    Args:
        file_path: Path to the file
        
    Returns:
        float: File size in MB
    """
    try:
        size_bytes = os.path.getsize(file_path)
        return size_bytes / (1024 * 1024)  # Convert to MB
    except Exception:
        return 0.0

def create_directory_if_not_exists(directory: str):
    """
    Create directory if it doesn't exist
    
    Args:
        directory: Directory path to create
    """
    try:
        os.makedirs(directory, exist_ok=True)
    except Exception as e:
        logger.error(f"Error creating directory {directory}: {str(e)}")
        raise
