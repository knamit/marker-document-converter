"""
Configuration management for PDF to Markdown converter.
"""

import os
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass, asdict


@dataclass
class Config:
    """Configuration class for PDF to Markdown conversion."""
    
    # Conversion settings
    force_cpu: bool = False
    force_fallback: bool = False
    extract_images: bool = True
    
    # Output settings
    output_format: str = "markdown"  # markdown, html
    include_metadata: bool = True
    create_image_folder: bool = True
    
    # Logging settings
    log_level: str = "INFO"
    log_to_file: bool = False
    log_file: Optional[Path] = None
    
    # Performance settings
    batch_size: int = 10
    max_workers: int = 4
    timeout: int = 300  # seconds
    
    # Marker-specific settings
    marker_sdpa_fix: bool = True
    marker_cpu_fallback: bool = True
    
    # PyMuPDF-specific settings
    pymupdf_image_quality: int = 95
    pymupdf_image_format: str = "PNG"
    
    @classmethod
    def from_env(cls) -> "Config":
        """Create configuration from environment variables."""
        return cls(
            force_cpu=os.getenv("PDF_CONVERTER_FORCE_CPU", "false").lower() == "true",
            force_fallback=os.getenv("PDF_CONVERTER_FORCE_FALLBACK", "false").lower() == "true",
            extract_images=os.getenv("PDF_CONVERTER_EXTRACT_IMAGES", "true").lower() == "true",
            log_level=os.getenv("PDF_CONVERTER_LOG_LEVEL", "INFO"),
            log_to_file=os.getenv("PDF_CONVERTER_LOG_TO_FILE", "false").lower() == "true",
            batch_size=int(os.getenv("PDF_CONVERTER_BATCH_SIZE", "10")),
            max_workers=int(os.getenv("PDF_CONVERTER_MAX_WORKERS", "4")),
            timeout=int(os.getenv("PDF_CONVERTER_TIMEOUT", "300"))
        )
    
    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]) -> "Config":
        """Create configuration from dictionary."""
        # Filter out unknown keys
        valid_keys = {field.name for field in cls.__dataclass_fields__.values()}
        filtered_dict = {k: v for k, v in config_dict.items() if k in valid_keys}
        return cls(**filtered_dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary."""
        return asdict(self)
    
    def update(self, **kwargs) -> "Config":
        """Update configuration with new values."""
        current_dict = self.to_dict()
        current_dict.update(kwargs)
        return self.from_dict(current_dict)
    
    def setup_logging(self) -> None:
        """Set up logging based on configuration."""
        from .logger import setup_logger
        
        setup_logger(
            level=self.log_level,
            log_file=self.log_file if self.log_to_file else None,
            console=True
        )


# Default configuration instance
default_config = Config()
