"""
Smart PDF to Markdown Converter

A comprehensive document conversion system with intelligent fallback capabilities.
"""

__version__ = "1.0.0"
__author__ = "GitHub Copilot"

from .converters.smart_converter import SmartConverter
from .converters.marker_converter import MarkerConverter  
from .converters.fallback_converter import FallbackConverter

__all__ = ["SmartConverter", "MarkerConverter", "FallbackConverter"]
