"""
PyMuPDF-based fallback PDF to Markdown converter.
"""

import logging
from pathlib import Path
from typing import Optional, Union, List, Dict, Any
import json
import re

from .base_converter import BaseConverter

logger = logging.getLogger(__name__)


class FallbackConverter(BaseConverter):
    """Reliable PDF to Markdown converter using PyMuPDF."""
    
    def __init__(self):
        """Initialize fallback converter."""
        super().__init__()
        self._check_dependencies()
        
    def _check_dependencies(self) -> None:
        """Check if required dependencies are available."""
        if not self.is_available():
            raise ImportError("PyMuPDF is required for the fallback converter. Install with: pip install PyMuPDF")
            
        try:
            from PIL import Image
            self.has_pil = True
        except ImportError:
            logger.warning("⚠️ PIL not found. Image extraction will be disabled")
            self.has_pil = False
            
        logger.info("✅ Fallback converter initialized successfully")
    
    def is_available(self) -> bool:
        """Check if PyMuPDF is available."""
        try:
            import fitz
            return True
        except ImportError:
            return False
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize extracted text."""
        if not text:
            return ""
        
        # Remove excessive whitespace
        text = re.sub(r'\\s+', ' ', text)
        
        # Fix common PDF extraction issues
        text = text.replace('  ', ' ')  # Double spaces
        text = text.replace(' .', '.')  # Space before period
        text = text.replace(' ,', ',')  # Space before comma
        text = text.replace('( ', '(')  # Space after opening paren
        text = text.replace(' )', ')')  # Space before closing paren
        
        # Handle hyphenated words at line breaks
        text = re.sub(r'-\\s+', '', text)
        
        return text.strip()
    
    def _extract_text_blocks(self, page) -> List[Dict[str, Any]]:
        """Extract text blocks with formatting information."""
        blocks = []
        
        try:
            # Get text blocks with formatting
            text_dict = page.get_text("dict")
            
            for block in text_dict.get("blocks", []):
                if "lines" in block:  # Text block
                    block_text = ""
                    for line in block["lines"]:
                        line_text = ""
                        for span in line.get("spans", []):
                            span_text = span.get("text", "")
                            if span_text.strip():
                                line_text += span_text
                        
                        if line_text.strip():
                            block_text += line_text + "\\n"
                    
                    if block_text.strip():
                        blocks.append({
                            "text": self._clean_text(block_text),
                            "bbox": block.get("bbox", [0, 0, 0, 0]),
                            "type": "text"
                        })
                        
        except Exception as e:
            logger.warning(f"Error extracting formatted text blocks: {e}")
            # Fallback to simple text extraction
            try:
                simple_text = page.get_text()
                if simple_text.strip():
                    blocks.append({
                        "text": self._clean_text(simple_text),
                        "bbox": [0, 0, page.rect.width, page.rect.height],
                        "type": "text"
                    })
            except Exception as e2:
                logger.error(f"Error with fallback text extraction: {e2}")
        
        return blocks
    
    def _extract_images(self, page, page_num: int, output_dir: Path) -> List[Dict[str, Any]]:
        """Extract images from a page."""
        images = []
        
        if not self.has_pil:
            return images
        
        try:
            import fitz
            
            # Create images directory
            images_dir = output_dir / "images"
            images_dir.mkdir(exist_ok=True)
            
            image_list = page.get_images()
            
            for img_index, img in enumerate(image_list):
                try:
                    # Get image data
                    xref = img[0]
                    pix = fitz.Pixmap(page.parent, xref)
                    
                    if pix.n < 5:  # Skip if too many channels
                        # Convert to RGB if needed
                        if pix.n != 4:  # Not RGBA
                            pix_rgb = fitz.Pixmap(fitz.csRGB, pix)
                            pix_to_use = pix_rgb
                        else:
                            pix_to_use = pix
                        
                        # Save image
                        img_filename = f"page_{page_num:03d}_img_{img_index:03d}.png"
                        img_path = images_dir / img_filename
                        
                        pix_to_use.save(str(img_path))
                        
                        images.append({
                            "filename": img_filename,
                            "path": str(img_path),
                            "page": page_num,
                            "index": img_index
                        })
                        
                        logger.debug(f"Extracted image: {img_filename}")
                        
                        # Clean up
                        if 'pix_rgb' in locals():
                            pix_rgb = None
                    
                    pix = None
                    
                except Exception as e:
                    logger.warning(f"Error extracting image {img_index} from page {page_num}: {e}")
                    continue
                    
        except Exception as e:
            logger.warning(f"Error extracting images from page {page_num}: {e}")
        
        return images
    
    def _format_as_markdown(self, blocks: List[Dict[str, Any]], images: List[Dict[str, Any]]) -> str:
        """Convert extracted content to Markdown format."""
        markdown_lines = []
        
        # Add images at the top if any
        if images:
            markdown_lines.append("## Images\\n")
            for img in images:
                markdown_lines.append(f"![Image {img['index']}](images/{img['filename']})\\n")
            markdown_lines.append("\\n---\\n")
        
        # Process text blocks
        for block in blocks:
            text = block["text"]
            
            if not text.strip():
                continue
            
            # Simple heuristics for formatting
            lines = text.split('\\n')
            
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                # Detect potential headers (short lines, all caps, etc.)
                if len(line) < 100 and (
                    line.isupper() or 
                    line.endswith(':') or
                    len(line.split()) <= 5
                ):
                    markdown_lines.append(f"\\n## {line}\\n")
                else:
                    # Regular paragraph
                    markdown_lines.append(f"{line}\\n")
            
            markdown_lines.append("\\n")
        
        return ''.join(markdown_lines)
    
    def convert_document(
        self, 
        input_path: Union[str, Path], 
        output_path: Optional[Union[str, Path]] = None
    ) -> Optional[str]:
        """Convert PDF to Markdown using PyMuPDF."""
        input_path = self.validate_input(input_path)
        
        try:
            import fitz
            
            logger.info(f"🔄 Converting with PyMuPDF: {input_path.name}")
            
            # Open PDF
            doc = fitz.open(str(input_path))
            
            if doc.page_count == 0:
                logger.error("❌ PDF has no pages")
                return None
            
            logger.info(f"📖 Processing {doc.page_count} pages")
            
            # Set up output directory for images
            if output_path:
                output_dir = Path(output_path).parent
            else:
                output_dir = input_path.parent / "output"
            
            output_dir.mkdir(exist_ok=True)
            
            all_blocks = []
            all_images = []
            
            # Process each page
            for page_num in range(doc.page_count):
                page = doc[page_num]
                
                logger.debug(f"Processing page {page_num + 1}/{doc.page_count}")
                
                # Extract text blocks
                blocks = self._extract_text_blocks(page)
                all_blocks.extend(blocks)
                
                # Extract images
                images = self._extract_images(page, page_num + 1, output_dir)
                all_images.extend(images)
            
            # Close PDF
            doc.close()
            
            # Convert to markdown
            markdown_content = self._format_as_markdown(all_blocks, all_images)
            
            # Save output
            if output_path:
                output_path = Path(output_path)
                output_path.parent.mkdir(parents=True, exist_ok=True)
                
                # Write markdown content
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(markdown_content)
                
                logger.info(f"✅ Fallback conversion completed! Output saved to: {output_path}")
                
                # Save metadata
                metadata = {
                    "source_file": str(input_path),
                    "page_count": len(all_blocks),
                    "image_count": len(all_images),
                    "converter": "FallbackConverter (PyMuPDF)",
                    "images": all_images
                }
                
                meta_path = output_path.with_suffix('.json')
                with open(meta_path, 'w', encoding='utf-8') as f:
                    json.dump(metadata, f, indent=2, default=str)
                logger.info(f"📋 Metadata saved to: {meta_path}")
            
            return markdown_content
            
        except Exception as e:
            logger.error(f"❌ Error during PyMuPDF conversion: {e}")
            return None
    
    def get_info(self) -> Dict[str, Any]:
        """Get information about this converter."""
        info = super().get_info()
        info.update({
            "description": "Reliable text extraction using PyMuPDF",
            "has_pil": getattr(self, 'has_pil', False)
        })
        return info
