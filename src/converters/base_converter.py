"""
Base converter interface for PDF to Markdown conversion.
"""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Optional, Union, Dict, Any


class BaseConverter(ABC):
    """Abstract base class for PDF to Markdown converters."""
    
    def __init__(self):
        """Initialize the converter."""
        self.name = self.__class__.__name__
        
    @abstractmethod
    def convert_document(
        self, 
        input_path: Union[str, Path], 
        output_path: Optional[Union[str, Path]] = None
    ) -> Optional[str]:
        """
        Convert a PDF document to Markdown.
        
        Args:
            input_path: Path to input PDF file
            output_path: Optional output path for Markdown file
            
        Returns:
            str: Converted markdown content, or None if conversion failed
        """
        pass
    
    @abstractmethod
    def is_available(self) -> bool:
        """Check if this converter is available on the current system."""
        pass
    
    def get_info(self) -> Dict[str, Any]:
        """Get information about this converter."""
        return {
            "name": self.name,
            "available": self.is_available(),
            "description": self.__doc__ or "PDF to Markdown converter"
        }
    
    def validate_input(self, input_path: Union[str, Path]) -> Path:
        """Validate input file and return Path object."""
        input_path = Path(input_path)
        
        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_path}")
            
        if not input_path.suffix.lower() == '.pdf':
            raise ValueError(f"Only PDF files are supported. Got: {input_path.suffix}")
            
        return input_path
