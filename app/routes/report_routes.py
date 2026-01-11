"""
API Routes for Medical Report Processing
Thin route handlers that delegate to service layer
"""

import os
import uuid
from fastapi import APIRouter, UploadFile, File, Form, HTTPException, status
from fastapi.responses import JSONResponse
from PIL import Image
from typing import Optional

from app.models.request_models import TextReportRequest
from app.models.response_models import (
    ProcessedReportResponse,
    ErrorResponse,
    MedicalTest
)
from app.services.ocr_service import OCRService
from app.services.extraction_service import ExtractionService
from app.services.normalization_service import NormalizationService
from app.services.explanation_service import ExplanationService
from app.services.guardrail_service import GuardrailService
from app.core.config import settings
from app.utils.helpers import (
    ensure_directory_exists,
    is_valid_file_extension,
    sanitize_filename
)

router = APIRouter(prefix="/api", tags=["Medical Reports"])

# Initialize services
ocr_service = OCRService()
extraction_service = ExtractionService()
normalization_service = NormalizationService()
explanation_service = ExplanationService()
guardrail_service = GuardrailService()


@router.post(
    "/process",
    response_model=ProcessedReportResponse,
    responses={
        400: {"model": ErrorResponse},
        422: {"model": ErrorResponse},
        500: {"model": ErrorResponse}
    },
    summary="Process Medical Report",
    description="Process medical report from text or image and return structured analysis"
)
async def process_report(
    report_text: Optional[str] = Form(None),
    report_image: Optional[UploadFile] = File(None),
    patient_gender: str = Form(default="default")
):
    """
    Process medical report and return structured test results with explanations
    
    Accepts either:
    - report_text: Plain text medical report
    - report_image: Image file (JPG, PNG, PDF)
    
    Returns normalized test results with patient-friendly explanations
    """
    
    try:
        # Validate input: must provide either text or image
        if not report_text and not report_image:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "status": "error",
                    "error": "validation_error",
                    "message": "Either report_text or report_image must be provided",
                }
            )
        
        if report_text and report_image:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "status": "error",
                    "error": "validation_error",
                    "message": "Provide either report_text or report_image, not both",
                }
            )
        
        # Process based on input type
        source_text = ""
        ocr_confidence = 1.0
        
        if report_image:
            # Validate file
            if not is_valid_file_extension(
                report_image.filename, settings.allowed_extensions_list
            ):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail={
                        "status": "error",
                        "error": "invalid_file_type",
                        "message": f"Invalid file format. Allowed: {settings.allowed_extensions}",
                        "details": {"allowed_formats": settings.allowed_extensions_list}
                    }
                )
            
            # Check file size
            file_content = await report_image.read()
            if len(file_content) > settings.max_file_size:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail={
                        "status": "error",
                        "error": "file_too_large",
                        "message": f"File size exceeds maximum of {settings.max_file_size} bytes",
                    }
                )
            
            # Save file temporarily
            ensure_directory_exists(settings.upload_dir)
            
            safe_filename = sanitize_filename(report_image.filename)
            unique_filename = f"{uuid.uuid4()}_{safe_filename}"
            file_path = os.path.join(settings.upload_dir, unique_filename)
            
            try:
                # Save and process image
                with open(file_path, "wb") as f:
                    f.write(file_content)
                
                # Perform OCR
                source_text, ocr_confidence = ocr_service.extract_text_from_image(file_path)
                
            finally:
                # Clean up temporary file
                if os.path.exists(file_path):
                    os.remove(file_path)
        
        else:
            # Use provided text
            source_text = report_text.strip()
        
        # Validate we have text to process
        if not source_text or len(source_text) < 10:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "status": "error",
                    "error": "insufficient_data",
                    "message": "Unable to extract sufficient text from input",
                }
            )
        
        # Step 1: Extract tests from text
        raw_tests = extraction_service.extract_tests_from_text(source_text)
        
        if not raw_tests:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "status": "error",
                    "error": "no_tests_found",
                    "message": "No medical tests could be extracted from the input",
                }
            )
        
        # Step 2: Normalize tests
        normalized_tests, normalization_confidence = normalization_service.normalize_tests(
            raw_tests, patient_gender
        )
        
        if not normalized_tests:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "status": "error",
                    "error": "normalization_failed",
                    "message": "Tests were extracted but could not be normalized",
                }
            )
        
        # Step 3: Apply guardrails to prevent hallucinations
        validated_tests, warnings, passed_guardrails = guardrail_service.run_all_guardrails(
            normalized_tests, source_text
        )
        
        if not passed_guardrails or not validated_tests:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "status": "unprocessed",
                    "error": "guardrail_failure",
                    "message": "Guardrail checks failed - possible hallucinated tests detected",
                    "details": {"warnings": warnings}
                }
            )
        
        # Step 4: Generate explanations
        summary, explanations = explanation_service.generate_complete_explanation(
            validated_tests
        )
        
        # Calculate overall confidence
        overall_confidence = (ocr_confidence + normalization_confidence) / 2
        
        # Count abnormal tests
        abnormal_count = sum(1 for test in validated_tests if test.status in ["low", "high"])
        
        # Build response
        response = ProcessedReportResponse(
            status="ok",
            tests=validated_tests,
            summary=summary,
            explanations=explanations,
            total_tests=len(validated_tests),
            abnormal_count=abnormal_count,
            confidence=round(overall_confidence, 2),
            warnings=warnings if warnings else []
        )
        
        return response
    
    except HTTPException:
        raise
    
    except Exception as e:
        # Log the error (in production, use proper logging)
        print(f"Error processing report: {str(e)}")
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "status": "error",
                "error": "processing_error",
                "message": f"An error occurred while processing the report: {str(e)}",
            }
        )


@router.get(
    "/health",
    summary="Health Check",
    description="Check if the API is running"
)
async def health_check():
    """Simple health check endpoint"""
    return {
        "status": "healthy",
        "service": "Medical Report Simplifier",
        "version": settings.app_version
    }