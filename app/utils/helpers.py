"""
Helper utility functions used across the application
"""

import re
import os
from typing import Optional
from pathlib import Path


def clean_text(text: str) -> str:
    """
    Clean and normalize text by removing extra whitespace
    
    Args:
        text: Input text to clean
        
    Returns:
        Cleaned text string
    """
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Strip leading/trailing whitespace
    text = text.strip()
    return text


def extract_number(text: str) -> Optional[float]:
    """
    Extract numeric value from text string
    Handles various formats like "10.5", "10,5", "10.5-12.0" (takes first number)
    
    Args:
        text: Text containing a number
        
    Returns:
        Extracted number as float, or None if not found
    """
    # Remove commas that might be used as decimal separators
    text = text.replace(',', '.')
    
    # Extract first number found (handles ranges by taking first value)
    match = re.search(r'(\d+\.?\d*)', text)
    if match:
        try:
            return float(match.group(1))
        except ValueError:
            return None
    return None


def normalize_string(text: str) -> str:
    """
    Normalize string for comparison (lowercase, remove special chars)
    
    Args:
        text: Input text to normalize
        
    Returns:
        Normalized text string
    """
    # Convert to lowercase
    text = text.lower()
    # Remove special characters except spaces and hyphens
    text = re.sub(r'[^a-z0-9\s\-]', '', text)
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Strip leading/trailing whitespace
    text = text.strip()
    return text


def ensure_directory_exists(directory_path: str) -> None:
    """
    Ensure directory exists, create if it doesn't
    
    Args:
        directory_path: Path to directory
    """
    Path(directory_path).mkdir(parents=True, exist_ok=True)


def is_valid_file_extension(filename: str, allowed_extensions: list) -> bool:
    """
    Check if file has a valid extension
    
    Args:
        filename: Name of file to check
        allowed_extensions: List of allowed extensions (without dots)
        
    Returns:
        True if extension is valid, False otherwise
    """
    if not filename:
        return False
    
    extension = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
    return extension in allowed_extensions


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename to prevent directory traversal attacks
    
    Args:
        filename: Original filename
        
    Returns:
        Sanitized filename
    """
    # Get just the filename, no path components
    filename = os.path.basename(filename)
    # Remove any non-alphanumeric characters except dots, hyphens, and underscores
    filename = re.sub(r'[^a-zA-Z0-9._-]', '_', filename)
    return filename


def calculate_confidence(total_items: int, successful_items: int) -> float:
    """
    Calculate confidence score based on success rate
    
    Args:
        total_items: Total number of items
        successful_items: Number of successfully processed items
        
    Returns:
        Confidence score between 0 and 1
    """
    if total_items == 0:
        return 0.0
    
    confidence = successful_items / total_items
    return round(confidence, 2)