"""
Guardrail Service - Prevents hallucinated tests and ensures data integrity
Critical safety component to prevent false medical information
"""

from typing import List, Set, Tuple
from app.models.response_models import MedicalTest
from app.utils.helpers import normalize_string


class GuardrailService:
    """Service for validating and preventing hallucinated test results"""
    
    def __init__(self):
        """Initialize guardrail service"""
        pass
    
    def extract_test_names_from_text(self, text: str) -> Set[str]:
        """
        Extract all potential test names from input text
        
        Args:
            text: Original input text
            
        Returns:
            Set of normalized test name fragments
        """
        # Normalize text
        normalized_text = normalize_string(text)
        
        # Split into words and create n-grams (1 to 4 words)
        words = normalized_text.split()
        test_fragments = set()
        
        for i in range(len(words)):
            for j in range(i + 1, min(i + 5, len(words) + 1)):
                fragment = ' '.join(words[i:j])
                test_fragments.add(fragment)
        
        return test_fragments
    
    def is_test_in_source(
        self, test_name: str, source_fragments: Set[str]
    ) -> bool:
        """
        Check if test name appears in source text
        
        Args:
            test_name: Standardized test name to check
            source_fragments: Set of text fragments from source
            
        Returns:
            True if test appears in source, False otherwise
        """
        normalized_test = normalize_string(test_name)
        
        # Check exact match
        if normalized_test in source_fragments:
            return True
        
        # Check partial matches for compound names
        test_words = normalized_test.split()
        
        # Must find at least the key word(s)
        for word in test_words:
            if len(word) > 2:  # Skip very short words like "of", "in"
                if any(word in fragment for fragment in source_fragments):
                    return True
        
        # Check for common abbreviations
        # For example: "WBC" should match "White Blood Cells"
        abbreviations = {
            'hemoglobin': ['hb', 'hgb'],
            'white blood cells': ['wbc', 'leukocyte', 'leucocyte'],
            'red blood cells': ['rbc', 'erythrocyte'],
            'platelets': ['plt'],
            'glucose': ['sugar', 'fbs', 'rbs'],
            'cholesterol': ['chol'],
            'sgot': ['ast'],
            'sgpt': ['alt'],
            'creatinine': ['creat'],
        }
        
        for full_name, abbrevs in abbreviations.items():
            if full_name in normalized_test:
                for abbrev in abbrevs:
                    if any(abbrev in fragment for fragment in source_fragments):
                        return True
        
        return False
    
    def validate_tests(
        self, tests: List[MedicalTest], source_text: str
    ) -> Tuple[List[MedicalTest], List[str]]:
        """
        Validate that all tests appear in source text
        
        Args:
            tests: List of normalized tests
            source_text: Original input text
            
        Returns:
            Tuple of (validated_tests, warnings)
        """
        # Extract all text fragments from source
        source_fragments = self.extract_test_names_from_text(source_text)
        
        validated_tests = []
        warnings = []
        
        for test in tests:
            if self.is_test_in_source(test.name, source_fragments):
                validated_tests.append(test)
            else:
                warnings.append(
                    f"Test '{test.name}' not found in source text - removed to prevent hallucination"
                )
        
        return validated_tests, warnings
    
    def check_value_plausibility(self, test: MedicalTest) -> Tuple[bool, str]:
        """
        Check if test value is plausible (not impossibly high/low)
        
        Args:
            test: Medical test to validate
            
        Returns:
            Tuple of (is_valid, warning_message)
        """
        # Define extreme bounds (values outside these are likely errors)
        extreme_bounds = {
            "Hemoglobin": (0.1, 25.0),  # g/dL
            "White Blood Cells": (0.1, 100000),  # /µL
            "Red Blood Cells": (100000, 10000000),  # /µL
            "Platelets": (1000, 2000000),  # /µL
            "Glucose": (10, 1000),  # mg/dL
            "Total Cholesterol": (10, 800),  # mg/dL
            "Creatinine": (0.1, 20),  # mg/dL
        }
        
        if test.name in extreme_bounds:
            min_val, max_val = extreme_bounds[test.name]
            
            if test.value < min_val or test.value > max_val:
                return False, f"{test.name} value {test.value} {test.unit} is outside plausible range"
        
        return True, ""
    
    def validate_test_plausibility(
        self, tests: List[MedicalTest]
    ) -> Tuple[List[MedicalTest], List[str]]:
        """
        Validate plausibility of all test values
        
        Args:
            tests: List of tests to validate
            
        Returns:
            Tuple of (valid_tests, warnings)
        """
        valid_tests = []
        warnings = []
        
        for test in tests:
            is_valid, warning = self.check_value_plausibility(test)
            
            if is_valid:
                valid_tests.append(test)
            else:
                warnings.append(warning)
        
        return valid_tests, warnings
    
    def run_all_guardrails(
        self, tests: List[MedicalTest], source_text: str
    ) -> Tuple[List[MedicalTest], List[str], bool]:
        """
        Run all guardrail checks
        
        Args:
            tests: List of tests to validate
            source_text: Original input text
            
        Returns:
            Tuple of (validated_tests, warnings, passed_guardrails)
        """
        all_warnings = []
        
        # Check 1: Validate tests appear in source
        validated_tests, source_warnings = self.validate_tests(tests, source_text)
        all_warnings.extend(source_warnings)
        
        # Check 2: Validate value plausibility
        final_tests, plausibility_warnings = self.validate_test_plausibility(validated_tests)
        all_warnings.extend(plausibility_warnings)
        
        # Determine if guardrails passed
        # If we removed more than 50% of tests, something is wrong
        passed = len(final_tests) >= len(tests) * 0.5
        
        return final_tests, all_warnings, passed