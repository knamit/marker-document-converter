"""
Marker-based PDF to Markdown converter with SDPA compatibility handling.
"""

import os
import logging
from pathlib import Path
from typing import Optional, Union, Dict, Any
import json

from .base_converter import BaseConverter

logger = logging.getLogger(__name__)


class MarkerConverter(BaseConverter):
    """PDF to Markdown converter using Marker with compatibility fixes."""
    
    def __init__(self, cpu_only: bool = False):
        """
        Initialize Marker converter.
        
        Args:
            cpu_only: Force CPU-only mode for compatibility
        """
        super().__init__()
        self.cpu_only = cpu_only
        self.models = None
        self._setup_compatibility()
        
    def _setup_compatibility(self) -> None:
        """Setup compatibility fixes for SDPA and other issues."""
        if self.cpu_only:
            logger.info("🔧 Applying CPU-only mode for Marker")
            # Force CPU mode
            os.environ["TORCH_DEVICE"] = "cpu"
            os.environ["CUDA_VISIBLE_DEVICES"] = ""
            os.environ["PYTORCH_MPS_HIGH_WATERMARK_RATIO"] = "0.0"
            os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "0"
            
            try:
                import torch
                torch.set_default_device('cpu')
            except ImportError:
                pass
        else:
            logger.info("🔧 Applying SDPA compatibility fixes for Marker")
            # Apply SDPA fixes
            os.environ["TORCH_ATTENTION_BACKEND"] = "math"
            os.environ["PYTORCH_ATTENTION_USE_SDPA"] = "0"
    
    def is_available(self) -> bool:
        """Check if Marker is available and working."""
        try:
            from marker.convert import convert_single_pdf
            from marker.models import load_all_models
            return True
        except ImportError:
            logger.warning("⚠️ Marker not available")
            return False
        except Exception as e:
            logger.warning(f"⚠️ Marker import issue: {e}")
            return False
    
    def load_models(self) -> bool:
        """Load Marker models."""
        if not self.is_available():
            return False
            
        try:
            from marker.models import load_all_models
            
            logger.info("🔄 Loading Marker models...")
            self.models = load_all_models()
            
            # Verify models are on correct device if CPU-only
            if self.cpu_only:
                self._ensure_cpu_models()
            
            logger.info("✅ Marker models loaded successfully")
            return True
            
        except Exception as e:
            logger.error(f"❌ Error loading Marker models: {e}")
            return False
    
    def _ensure_cpu_models(self) -> None:
        """Ensure all models are on CPU when in CPU-only mode."""
        if not self.models:
            return
            
        for model_name, model in self.models.items():
            if hasattr(model, 'device'):
                if str(model.device) != 'cpu':
                    logger.debug(f"Moving {model_name} to CPU")
                    model.to('cpu')
            elif hasattr(model, 'parameters'):
                for param in model.parameters():
                    if param.device.type != 'cpu':
                        logger.debug(f"Moving {model_name} parameters to CPU")
                        model.to('cpu')
                        break
    
    def convert_document(
        self, 
        input_path: Union[str, Path], 
        output_path: Optional[Union[str, Path]] = None
    ) -> Optional[str]:
        """Convert PDF to Markdown using Marker."""
        input_path = self.validate_input(input_path)
        
        # Load models if not already loaded
        if self.models is None:
            if not self.load_models():
                return None
        
        try:
            from marker.convert import convert_single_pdf
            import torch
            
            logger.info(f"🔄 Converting with Marker ({'CPU-only' if self.cpu_only else 'with SDPA fixes'}): {input_path.name}")
            
            # Convert document
            with torch.no_grad():  # Disable gradients for inference
                if self.cpu_only:
                    torch.set_default_device('cpu')
                
                full_text, images, out_meta = convert_single_pdf(
                    str(input_path),
                    self.models
                )
            
            # Save output if path provided
            if output_path:
                output_path = Path(output_path)
                output_path.parent.mkdir(parents=True, exist_ok=True)
                
                # Write markdown content
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(full_text)
                
                logger.info(f"✅ Marker conversion completed! Output saved to: {output_path}")
                
                # Save metadata
                if out_meta:
                    meta_path = output_path.with_suffix('.json')
                    with open(meta_path, 'w', encoding='utf-8') as f:
                        json.dump(out_meta, f, indent=2, default=str)
                    logger.info(f"📋 Metadata saved to: {meta_path}")
            
            return full_text
            
        except Exception as e:
            error_msg = str(e).lower()
            if "sdpa" in error_msg:
                logger.error(f"❌ Marker SDPA error: {e}")
            else:
                logger.error(f"❌ Marker conversion error: {e}")
            return None
    
    def get_info(self) -> Dict[str, Any]:
        """Get information about this converter."""
        info = super().get_info()
        info.update({
            "description": f"AI-powered conversion {'(CPU-only mode)' if self.cpu_only else '(with SDPA fixes)'}",
            "cpu_only": self.cpu_only,
            "models_loaded": self.models is not None
        })
        return info
