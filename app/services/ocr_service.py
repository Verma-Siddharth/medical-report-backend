"""
OCR Service - Handles image processing and text extraction
Uses Tesseract OCR with preprocessing for better accuracy
"""

import re
import cv2
import numpy as np
import pytesseract
from PIL import Image
from typing import Tuple
from app.core.config import settings
from app.utils.constants import OCR_CORRECTIONS


class OCRService:
    """Service for performing OCR on medical report images"""
    
    def __init__(self):
        """Initialize OCR service with Tesseract configuration"""
        # Set Tesseract command path (for Windows: r'C:\Program Files\Tesseract-OCR\tesseract.exe')
        # pytesseract.pytesseract.tesseract_cmd = settings.tesseract_cmd
        pass
    
    def preprocess_image(self, image: np.ndarray) -> np.ndarray:
        """
        Preprocess image for better OCR accuracy
        
        Args:
            image: Input image as numpy array
            
        Returns:
            Preprocessed image
        """
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Apply denoising
        denoised = cv2.fastNlMeansDenoising(gray, None, 10, 7, 21)
        
        # Apply adaptive thresholding for better contrast
        binary = cv2.adaptiveThreshold(
            denoised, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2
        )
        
        # Remove noise with morphological operations
        kernel = np.ones((1, 1), np.uint8)
        processed = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)
        
        return processed
    
    def correct_ocr_errors(self, text: str) -> str:
        """
        Correct common OCR errors using predefined mappings
        
        Args:
            text: OCR extracted text
            
        Returns:
            Corrected text
        """
        corrected_text = text.lower()
        
        # Apply OCR corrections
        for error, correction in OCR_CORRECTIONS.items():
            corrected_text = corrected_text.replace(error, correction)
        
        return corrected_text
    
    def extract_text_from_image(self, image_path: str) -> Tuple[str, float]:
        """
        Extract text from image using OCR with confidence scoring
        
        Args:
            image_path: Path to image file
            
        Returns:
            Tuple of (extracted_text, confidence_score)
        """
        try:
            # Read image using OpenCV
            image = cv2.imread(image_path)
            
            if image is None:
                raise ValueError(f"Failed to load image from {image_path}")
            
            # Preprocess image
            processed_image = self.preprocess_image(image)
            
            # Perform OCR with detailed output
            ocr_data = pytesseract.image_to_data(
                processed_image,
                lang=settings.ocr_lang,
                output_type=pytesseract.Output.DICT
            )
            
            # Extract text and calculate average confidence
            text_parts = []
            confidences = []
            
            for i, conf in enumerate(ocr_data['conf']):
                if int(conf) > 0:  # Only consider text with positive confidence
                    text = ocr_data['text'][i]
                    if text.strip():
                        text_parts.append(text)
                        confidences.append(int(conf))
            
            # Combine text
            extracted_text = ' '.join(text_parts)
            
            # Calculate average confidence (0-1 scale)
            avg_confidence = sum(confidences) / len(confidences) / 100 if confidences else 0.0
            
            # Correct OCR errors
            corrected_text = self.correct_ocr_errors(extracted_text)
            
            return corrected_text, round(avg_confidence, 2)
            
        except Exception as e:
            raise Exception(f"OCR processing failed: {str(e)}")
    
    def extract_text_from_pil_image(self, pil_image: Image.Image) -> Tuple[str, float]:
        """
        Extract text from PIL Image object
        
        Args:
            pil_image: PIL Image object
            
        Returns:
            Tuple of (extracted_text, confidence_score)
        """
        try:
            # Convert PIL Image to numpy array
            image = np.array(pil_image)
            
            # Convert RGB to BGR (OpenCV format)
            if len(image.shape) == 3 and image.shape[2] == 3:
                image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
            
            # Preprocess image
            processed_image = self.preprocess_image(image)
            
            # Perform OCR with detailed output
            ocr_data = pytesseract.image_to_data(
                processed_image,
                lang=settings.ocr_lang,
                output_type=pytesseract.Output.DICT
            )
            
            # Extract text and calculate average confidence
            text_parts = []
            confidences = []
            
            for i, conf in enumerate(ocr_data['conf']):
                if int(conf) > 0:
                    text = ocr_data['text'][i]
                    if text.strip():
                        text_parts.append(text)
                        confidences.append(int(conf))
            
            # Combine text
            extracted_text = ' '.join(text_parts)
            
            # Calculate average confidence
            avg_confidence = sum(confidences) / len(confidences) / 100 if confidences else 0.0
            
            # Correct OCR errors
            corrected_text = self.correct_ocr_errors(extracted_text)
            
            return corrected_text, round(avg_confidence, 2)
            
        except Exception as e:
            raise Exception(f"OCR processing failed: {str(e)}")