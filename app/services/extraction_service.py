"""
Extraction Service - Extracts medical test information from text
Uses regex patterns to identify test names, values, units, and status
"""

import re
from typing import List, Dict, Optional
from app.utils.helpers import clean_text, extract_number


class ExtractionService:
    """Service for extracting medical test information from text"""
    
    # Regex pattern to match medical test entries
    # Matches patterns like: "Hemoglobin: 10.2 g/dL (Low)"
    # or "WBC Count 11200 /uL High"
    # or "Glucose - 95 mg/dL"
    TEST_PATTERN = re.compile(
        r'([A-Za-z][A-Za-z0-9\s\-\/]+?)'  # Test name (starts with letter)
        r'\s*[:\-]?\s*'                     # Optional separator
        r'(\d+\.?\d*)'                      # Numeric value
        r'\s*'
        r'([A-Za-z\/µμ%°\^0-9\*\s]+?)'     # Unit (letters, slashes, special chars)
        r'(?:\s*[\(\[]?\s*'                 # Optional opening bracket/paren
        r'(Low|High|Normal|low|high|normal)?'  # Optional status
        r'\s*[\)\]]?)?',                    # Optional closing bracket/paren
        re.IGNORECASE
    )
    
    def __init__(self):
        """Initialize extraction service"""
        pass
    
    def extract_tests_from_text(self, text: str) -> List[Dict[str, str]]:
        """
        Extract medical tests from text using regex patterns
        
        Args:
            text: Input text (from OCR or direct input)
            
        Returns:
            List of dictionaries containing test information
        """
        # Clean input text
        text = clean_text(text)
        
        extracted_tests = []
        
        # Find all matches
        matches = self.TEST_PATTERN.finditer(text)
        
        for match in matches:
            test_name = match.group(1).strip()
            value_str = match.group(2).strip()
            unit = match.group(3).strip() if match.group(3) else ""
            status = match.group(4).strip().lower() if match.group(4) else ""
            
            # Validate test name (must be at least 2 characters and not just numbers)
            if len(test_name) < 2 or test_name.isdigit():
                continue
            
            # Clean unit (remove trailing text that might be part of next field)
            unit = self._clean_unit(unit)
            
            # Skip if unit looks like it contains the test name from next entry
            if len(unit) > 20 or any(char.isalpha() and char.isupper() for char in unit[1:]):
                unit = unit.split()[0] if unit else ""
            
            # Extract numeric value
            value = extract_number(value_str)
            if value is None:
                continue
            
            # Build raw text representation
            raw_text = f"{test_name} {value}"
            if unit:
                raw_text += f" {unit}"
            if status:
                raw_text += f" ({status.capitalize()})"
            
            extracted_tests.append({
                "name": test_name,
                "value": value,
                "unit": unit,
                "status": status,
                "raw_text": raw_text
            })
        
        return extracted_tests
    
    def _clean_unit(self, unit: str) -> str:
        """
        Clean unit string by removing extraneous text
        
        Args:
            unit: Raw unit string
            
        Returns:
            Cleaned unit string
        """
        # Remove common non-unit words
        unit = re.sub(r'\b(to|and|or|the|of|in|at|on)\b', '', unit, flags=re.IGNORECASE)
        
        # Take only the first part if multiple words (likely the unit)
        parts = unit.split()
        if parts:
            # Keep common multi-word units together
            if len(parts) >= 2 and parts[0].lower() in ['cells', 'x10']:
                return ' '.join(parts[:2])
            return parts[0]
        
        return unit
    
    def extract_tests_raw_strings(self, text: str) -> List[str]:
        """
        Extract raw test strings without detailed parsing
        Used for the first-step extraction response
        
        Args:
            text: Input text
            
        Returns:
            List of raw test strings
        """
        tests = self.extract_tests_from_text(text)
        return [test["raw_text"] for test in tests]
    
    def calculate_extraction_confidence(self, text: str, extracted_count: int) -> float:
        """
        Calculate confidence score based on extraction success
        
        Args:
            text: Input text
            extracted_count: Number of tests extracted
            
        Returns:
            Confidence score (0-1)
        """
        # Base confidence on number of tests found and text quality
        if extracted_count == 0:
            return 0.0
        
        # Count potential test indicators in text
        test_indicators = len(re.findall(r'\d+\.?\d*\s*[a-zA-Z/µ]+', text))
        
        if test_indicators == 0:
            return 0.5  # Found tests but low confidence
        
        # Calculate ratio of extracted vs potential
        extraction_ratio = min(extracted_count / test_indicators, 1.0)
        
        # Confidence based on extraction success
        confidence = 0.6 + (extraction_ratio * 0.4)  # Scale: 0.6 to 1.0
        
        return round(confidence, 2)