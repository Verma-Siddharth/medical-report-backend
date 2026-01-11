"""
Request models for API endpoints
Validates incoming data using Pydantic
"""

from pydantic import BaseModel, Field, validator
from typing import Optional


class TextReportRequest(BaseModel):
    """Request model for text-based medical report input"""
    
    report_text: str = Field(
        ...,
        min_length=10,
        max_length=50000,
        description="Medical report as plain text",
        example="Hemoglobin: 10.2 g/dL (Low)\nWBC: 11200 /uL (High)\nGlucose: 95 mg/dL"
    )
    
    patient_gender: Optional[str] = Field(
        default="default",
        description="Patient gender for gender-specific reference ranges (male/female/default)",
        example="male"
    )
    
    @validator('report_text')
    def validate_report_text(cls, v):
        """Validate that report text is not empty after stripping whitespace"""
        if not v.strip():
            raise ValueError('Report text cannot be empty or only whitespace')
        return v.strip()
    
    @validator('patient_gender')
    def validate_gender(cls, v):
        """Validate gender value"""
        if v:
            v = v.lower()
            if v not in ['male', 'female', 'default']:
                return 'default'
        return v or 'default'
    
    class Config:
        json_schema_extra = {
            "example": {
                "report_text": "Hemoglobin: 10.2 g/dL (Low)\nWBC Count: 11200 /uL (High)\nFasting Glucose: 95 mg/dL\nTotal Cholesterol: 210 mg/dL (High)",
                "patient_gender": "female"
            }
        }