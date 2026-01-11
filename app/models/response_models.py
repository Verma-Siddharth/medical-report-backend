"""
Response models for API endpoints
Defines structure of JSON responses
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any


class ReferenceRange(BaseModel):
    """Reference range for a medical test"""
    low: float = Field(..., description="Lower bound of normal range")
    high: float = Field(..., description="Upper bound of normal range")


class MedicalTest(BaseModel):
    """Normalized medical test result"""
    name: str = Field(..., description="Standardized test name")
    value: float = Field(..., description="Numeric test value")
    unit: str = Field(..., description="Standardized unit of measurement")
    status: str = Field(..., description="Test status: low, normal, or high")
    ref_range: ReferenceRange = Field(..., description="Reference range for this test")
    raw_text: Optional[str] = Field(None, description="Original extracted text")


class ExtractionResponse(BaseModel):
    """Response model for OCR and extraction step"""
    tests_raw: List[str] = Field(..., description="Raw extracted test strings from report")
    confidence: float = Field(..., description="OCR/extraction confidence score (0-1)")
    source_type: str = Field(..., description="Input type: text or image")
    
    class Config:
        json_schema_extra = {
            "example": {
                "tests_raw": [
                    "Hemoglobin 10.2 g/dL (Low)",
                    "WBC 11200 /uL (High)",
                    "Glucose 95 mg/dL"
                ],
                "confidence": 0.85,
                "source_type": "text"
            }
        }


class NormalizationResponse(BaseModel):
    """Response model for normalization step"""
    tests: List[MedicalTest] = Field(..., description="Normalized test results")
    normalization_confidence: float = Field(..., description="Normalization success rate (0-1)")
    
    class Config:
        json_schema_extra = {
            "example": {
                "tests": [
                    {
                        "name": "Hemoglobin",
                        "value": 10.2,
                        "unit": "g/dL",
                        "status": "low",
                        "ref_range": {"low": 12.0, "high": 15.5},
                        "raw_text": "Hemoglobin 10.2 g/dL (Low)"
                    }
                ],
                "normalization_confidence": 0.90
            }
        }


class ProcessedReportResponse(BaseModel):
    """Complete response model for processed medical report"""
    status: str = Field(..., description="Processing status: ok, partial, or unprocessed")
    tests: List[MedicalTest] = Field(..., description="Normalized test results")
    summary: str = Field(..., description="Patient-friendly summary of results")
    explanations: List[str] = Field(..., description="Detailed explanations for each abnormal test")
    total_tests: int = Field(..., description="Total number of tests extracted")
    abnormal_count: int = Field(..., description="Number of abnormal tests")
    confidence: float = Field(..., description="Overall processing confidence (0-1)")
    warnings: Optional[List[str]] = Field(default=[], description="Any warnings or issues detected")
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "ok",
                "tests": [
                    {
                        "name": "Hemoglobin",
                        "value": 10.2,
                        "unit": "g/dL",
                        "status": "low",
                        "ref_range": {"low": 12.0, "high": 15.5},
                        "raw_text": "Hemoglobin 10.2 g/dL (Low)"
                    },
                    {
                        "name": "White Blood Cells",
                        "value": 11200,
                        "unit": "/µL",
                        "status": "high",
                        "ref_range": {"low": 4000, "high": 11000},
                        "raw_text": "WBC 11200 /uL (High)"
                    }
                ],
                "summary": "Your report shows 2 tests with abnormal values: low Hemoglobin and high White Blood Cells.",
                "explanations": [
                    "Low hemoglobin may indicate anemia, which can cause fatigue and weakness. Common causes include iron deficiency, blood loss, or nutritional deficiencies.",
                    "High white blood cell count often indicates the body is fighting an infection or inflammation. It can also occur with stress or certain medications."
                ],
                "total_tests": 2,
                "abnormal_count": 2,
                "confidence": 0.88,
                "warnings": []
            }
        }


class ErrorResponse(BaseModel):
    """Error response model"""
    status: str = Field(default="error", description="Status indicator")
    error: str = Field(..., description="Error type or category")
    message: str = Field(..., description="Detailed error message")
    details: Optional[Dict[str, Any]] = Field(default=None, description="Additional error details")
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "error",
                "error": "validation_error",
                "message": "Invalid file format. Only JPG, PNG, and PDF files are allowed.",
                "details": {"allowed_formats": ["jpg", "jpeg", "png", "pdf"]}
            }
        }