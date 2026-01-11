"""
Normalization Service - Normalizes test names, units, and determines status
Uses reference ranges to classify results as low, normal, or high
"""

from typing import Dict, List, Optional
from app.utils.constants import TEST_NAME_MAPPING, UNIT_MAPPING, REFERENCE_RANGES
from app.utils.helpers import normalize_string, calculate_confidence
from app.models.response_models import MedicalTest, ReferenceRange


class NormalizationService:
    """Service for normalizing medical test data"""
    
    def __init__(self):
        """Initialize normalization service"""
        pass
    
    def normalize_test_name(self, raw_name: str) -> Optional[str]:
        """
        Normalize test name to standard form
        
        Args:
            raw_name: Raw test name from extraction
            
        Returns:
            Standardized test name or None if not recognized
        """
        # Normalize for comparison
        normalized = normalize_string(raw_name)
        
        # Direct lookup
        if normalized in TEST_NAME_MAPPING:
            return TEST_NAME_MAPPING[normalized]
        
        # Partial matching for variations
        for key, standard_name in TEST_NAME_MAPPING.items():
            if key in normalized or normalized in key:
                return standard_name
        
        # If not found in mapping, return capitalized version
        # This allows for unknown tests to still be processed
        return raw_name.strip().title()
    
    def normalize_unit(self, raw_unit: str) -> str:
        """
        Normalize unit to standard form
        
        Args:
            raw_unit: Raw unit from extraction
            
        Returns:
            Standardized unit
        """
        # Normalize for comparison
        normalized = normalize_string(raw_unit)
        
        # Direct lookup
        if normalized in UNIT_MAPPING:
            return UNIT_MAPPING[normalized]
        
        # Return original if not found (might be correct already)
        return raw_unit.strip()
    
    def get_reference_range(
        self, test_name: str, unit: str, gender: str = "default"
    ) -> Optional[ReferenceRange]:
        """
        Get reference range for a test
        
        Args:
            test_name: Standardized test name
            unit: Standardized unit
            gender: Patient gender (male/female/default)
            
        Returns:
            ReferenceRange object or None if not found
        """
        if test_name not in REFERENCE_RANGES:
            return None
        
        test_ranges = REFERENCE_RANGES[test_name]
        
        if unit not in test_ranges:
            # Try to find a similar unit
            for ref_unit in test_ranges.keys():
                if unit.lower() == ref_unit.lower():
                    unit = ref_unit
                    break
            else:
                return None
        
        ranges = test_ranges[unit]
        
        # Get gender-specific range if available
        if gender in ranges:
            range_data = ranges[gender]
        elif "default" in ranges:
            range_data = ranges["default"]
        else:
            return None
        
        return ReferenceRange(low=range_data["low"], high=range_data["high"])
    
    def determine_status(
        self, value: float, ref_range: Optional[ReferenceRange]
    ) -> str:
        """
        Determine if test value is low, normal, or high
        
        Args:
            value: Test value
            ref_range: Reference range
            
        Returns:
            Status string: "low", "normal", or "high"
        """
        if ref_range is None:
            return "unknown"
        
        if value < ref_range.low:
            return "low"
        elif value > ref_range.high:
            return "high"
        else:
            return "normal"
    
    def normalize_test(
        self, raw_test: Dict[str, any], gender: str = "default"
    ) -> Optional[MedicalTest]:
        """
        Normalize a single test result
        
        Args:
            raw_test: Raw test data from extraction
            gender: Patient gender
            
        Returns:
            MedicalTest object or None if normalization fails
        """
        try:
            # Normalize test name
            standard_name = self.normalize_test_name(raw_test["name"])
            if not standard_name:
                return None
            
            # Normalize unit
            standard_unit = self.normalize_unit(raw_test["unit"])
            
            # Get reference range
            ref_range = self.get_reference_range(standard_name, standard_unit, gender)
            
            # If no reference range found, create a default one
            if ref_range is None:
                # Use a wide default range
                ref_range = ReferenceRange(low=0.0, high=999999.0)
            
            # Determine status (use extracted status if available, otherwise calculate)
            if raw_test.get("status") and raw_test["status"] in ["low", "normal", "high"]:
                status = raw_test["status"]
            else:
                status = self.determine_status(raw_test["value"], ref_range)
            
            return MedicalTest(
                name=standard_name,
                value=float(raw_test["value"]),
                unit=standard_unit,
                status=status,
                ref_range=ref_range,
                raw_text=raw_test.get("raw_text", "")
            )
            
        except Exception as e:
            # Log error and skip this test
            print(f"Error normalizing test: {e}")
            return None
    
    def normalize_tests(
        self, raw_tests: List[Dict[str, any]], gender: str = "default"
    ) -> tuple[List[MedicalTest], float]:
        """
        Normalize multiple test results
        
        Args:
            raw_tests: List of raw test data
            gender: Patient gender
            
        Returns:
            Tuple of (normalized_tests, confidence_score)
        """
        normalized_tests = []
        
        for raw_test in raw_tests:
            normalized = self.normalize_test(raw_test, gender)
            if normalized:
                normalized_tests.append(normalized)
        
        # Calculate confidence based on success rate
        confidence = calculate_confidence(len(raw_tests), len(normalized_tests))
        
        return normalized_tests, confidence