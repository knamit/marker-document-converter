"""
Smart PDF to Markdown converter with automatic fallback capabilities.
"""

import logging
import time
from pathlib import Path
from typing import Optional, Union, Dict, Any, List

from .base_converter import BaseConverter
from .marker_converter import MarkerConverter
from .fallback_converter import FallbackConverter

logger = logging.getLogger(__name__)


class SmartConverter(BaseConverter):
    """
    Intelligent converter that tries multiple methods automatically.
    
    Conversion priority:
    1. Marker with SDPA fixes (highest quality)
    2. Marker with CPU-only mode (compatibility fallback) 
    3. PyMuPDF fallback (reliable fallback)
    """
    
    def __init__(self):
        """Initialize the smart converter."""
        super().__init__()
        self.converters = self._initialize_converters()
        self._log_available_methods()
        
    def _initialize_converters(self) -> List[BaseConverter]:
        """Initialize all available converters in priority order."""
        converters = []
        
        # Try to initialize Marker converters
        try:
            # Marker with SDPA fixes
            marker_sdpa = MarkerConverter(cpu_only=False)
            if marker_sdpa.is_available():
                converters.append(marker_sdpa)
            
            # Marker with CPU-only mode  
            marker_cpu = MarkerConverter(cpu_only=True)
            if marker_cpu.is_available():
                converters.append(marker_cpu)
                
        except Exception as e:
            logger.warning(f"⚠️ Could not initialize Marker converters: {e}")
        
        # Always add fallback converter
        try:
            fallback = FallbackConverter()
            converters.append(fallback)
        except Exception as e:
            logger.error(f"❌ Could not initialize fallback converter: {e}")
            raise RuntimeError("No working converters available")
        
        return converters
    
    def _log_available_methods(self) -> None:
        """Log information about available conversion methods."""
        if not self.converters:
            logger.error("❌ No converters available")
            return
            
        available_count = sum(1 for c in self.converters if c.is_available())
        logger.info(f"✅ Smart converter initialized with {available_count} available methods")
        
        for i, converter in enumerate(self.converters, 1):
            status = "✅" if converter.is_available() else "❌"
            logger.debug(f"  {i}. {status} {converter.get_info()['description']}")
    
    def is_available(self) -> bool:
        """Check if at least one converter is available."""
        return any(converter.is_available() for converter in self.converters)
    
    def get_available_methods(self) -> List[Dict[str, Any]]:
        """Get information about all available conversion methods."""
        methods = []
        for i, converter in enumerate(self.converters, 1):
            info = converter.get_info()
            info['priority'] = i
            methods.append(info)
        return methods
    
    def convert_document(
        self, 
        input_path: Union[str, Path], 
        output_path: Optional[Union[str, Path]] = None,
        force_fallback: bool = False
    ) -> Optional[str]:
        """
        Convert document using the best available method.
        
        Args:
            input_path: Path to input PDF file
            output_path: Optional output path for Markdown file
            force_fallback: Skip Marker and use fallback converter directly
            
        Returns:
            str: Converted markdown content, or None if all methods failed
        """
        input_path = self.validate_input(input_path)
        
        # Set output path if not provided
        if output_path:
            output_path = Path(output_path)
        else:
            output_path = input_path.with_suffix('.md')
        
        logger.info(f"📄 Converting: {input_path.name}")
        start_time = time.time()
        
        # Get converters to try
        if force_fallback:
            # Use only fallback converter
            converters_to_try = [c for c in self.converters if isinstance(c, FallbackConverter)]
        else:
            # Try all converters in priority order
            converters_to_try = [c for c in self.converters if c.is_available()]
        
        if not converters_to_try:
            logger.error("❌ No available converters")
            return None
        
        # Try each converter
        for i, converter in enumerate(converters_to_try, 1):
            method_name = converter.get_info()['description']
            logger.info(f"🎯 Attempting Method {i}: {method_name}")
            
            try:
                result = converter.convert_document(input_path, output_path)
                
                if result:
                    elapsed = time.time() - start_time
                    logger.info(f"🎉 Success with {converter.__class__.__name__}! Completed in {elapsed:.1f}s")
                    return result
                    
            except Exception as e:
                logger.warning(f"⚠️ Method {i} failed: {e}")
                continue
        
        # All methods failed
        elapsed = time.time() - start_time
        logger.error(f"❌ All conversion methods failed after {elapsed:.1f}s")
        return None
    
    def get_conversion_info(self) -> Dict[str, Any]:
        """Get comprehensive information about conversion capabilities."""
        available_methods = self.get_available_methods()
        
        return {
            "total_methods": len(self.converters),
            "available_methods": len([m for m in available_methods if m['available']]),
            "has_marker": any(isinstance(c, MarkerConverter) for c in self.converters),
            "has_fallback": any(isinstance(c, FallbackConverter) for c in self.converters),
            "methods": available_methods,
            "recommended": available_methods[0] if available_methods else None
        }
    
    def get_info(self) -> Dict[str, Any]:
        """Get information about this converter."""
        info = super().get_info()
        conversion_info = self.get_conversion_info()
        
        info.update({
            "description": "Intelligent multi-method converter with automatic fallback",
            "total_methods": conversion_info["total_methods"],
            "available_methods": conversion_info["available_methods"],
            "has_marker": conversion_info["has_marker"],
            "has_fallback": conversion_info["has_fallback"]
        })
        return info
