"""
Application configuration using Pydantic Settings
Loads environment variables and provides typed configuration
"""

from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Application
    app_name: str = "Medical Report Simplifier"
    app_version: str = "1.0.0"
    debug: bool = True
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    
    # File Upload
    upload_dir: str = "./uploads"
    max_file_size: int = 10485760  # 10MB in bytes
    allowed_extensions: str = "jpg,jpeg,png,pdf"
    
    # OCR
    tesseract_cmd: str = "C:\Program Files\Tesseract-OCR\tesseract.exe"
    ocr_lang: str = "eng"
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    @property
    def allowed_extensions_list(self) -> List[str]:
        """Convert comma-separated extensions to list"""
        return [ext.strip() for ext in self.allowed_extensions.split(",")]


# Global settings instance
settings = Settings()