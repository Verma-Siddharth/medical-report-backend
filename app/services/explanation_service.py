"""
Explanation Service - Generates patient-friendly explanations
Provides simple language explanations without medical advice
"""

from typing import List, Tuple
from app.models.response_models import MedicalTest
from app.utils.constants import TEST_EXPLANATIONS


class ExplanationService:
    """Service for generating patient-friendly explanations"""
    
    def __init__(self):
        """Initialize explanation service"""
        pass
    
    def generate_test_explanation(self, test: MedicalTest) -> str:
        """
        Generate explanation for a single test
        
        Args:
            test: Normalized medical test
            
        Returns:
            Patient-friendly explanation string
        """
        # Get explanation template for this test
        if test.name in TEST_EXPLANATIONS:
            explanations = TEST_EXPLANATIONS[test.name]
            
            # Get status-specific explanation
            if test.status in explanations:
                return explanations[test.status]
        
        # Generic explanation if test not in database
        if test.status == "low":
            return f"{test.name} is below the normal range."
        elif test.status == "high":
            return f"{test.name} is above the normal range."
        elif test.status == "normal":
            return f"{test.name} is within the normal range."
        else:
            return f"{test.name}: {test.value} {test.unit}"
    
    def generate_summary(self, tests: List[MedicalTest]) -> str:
        """
        Generate overall summary of test results
        
        Args:
            tests: List of normalized tests
            
        Returns:
            Summary string
        """
        if not tests:
            return "No tests were successfully processed from the report."
        
        # Count abnormal tests
        abnormal_tests = [t for t in tests if t.status in ["low", "high"]]
        normal_tests = [t for t in tests if t.status == "normal"]
        
        if not abnormal_tests:
            return f"All {len(tests)} test(s) are within normal ranges."
        
        # Build summary
        summary_parts = []
        
        if len(abnormal_tests) == 1:
            summary_parts.append(f"Your report shows 1 test with an abnormal value")
        else:
            summary_parts.append(f"Your report shows {len(abnormal_tests)} tests with abnormal values")
        
        # List abnormal tests
        low_tests = [t.name for t in abnormal_tests if t.status == "low"]
        high_tests = [t.name for t in abnormal_tests if t.status == "high"]
        
        abnormal_details = []
        if low_tests:
            abnormal_details.append(f"low {', '.join(low_tests)}")
        if high_tests:
            abnormal_details.append(f"high {', '.join(high_tests)}")
        
        summary_parts.append(": " + " and ".join(abnormal_details) + ".")
        
        # Add normal test count if any
        if normal_tests:
            summary_parts.append(f" {len(normal_tests)} test(s) are within normal range.")
        
        return "".join(summary_parts)
    
    def generate_explanations(self, tests: List[MedicalTest]) -> List[str]:
        """
        Generate explanations for all abnormal tests
        
        Args:
            tests: List of normalized tests
            
        Returns:
            List of explanation strings
        """
        explanations = []
        
        for test in tests:
            # Only explain abnormal values
            if test.status in ["low", "high"]:
                explanation = self.generate_test_explanation(test)
                explanations.append(explanation)
        
        return explanations
    
    def generate_complete_explanation(
        self, tests: List[MedicalTest]
    ) -> Tuple[str, List[str]]:
        """
        Generate complete summary and explanations
        
        Args:
            tests: List of normalized tests
            
        Returns:
            Tuple of (summary, explanations_list)
        """
        summary = self.generate_summary(tests)
        explanations = self.generate_explanations(tests)
        
        return summary, explanations
    
    def add_disclaimer(self, summary: str) -> str:
        """
        Add medical disclaimer to summary
        
        Args:
            summary: Generated summary
            
        Returns:
            Summary with disclaimer
        """
        disclaimer = (
            "\n\nIMPORTANT: This is an informational summary only and not medical advice. "
            "Please consult your healthcare provider to discuss these results and any concerns."
        )
        
        return summary + disclaimer