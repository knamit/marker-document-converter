# API Documentation

This document provides detailed API documentation for the Marker Document Converter project.

## Core Classes

### BaseConverter

Abstract base class that defines the interface for all converters.

```python
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, Any, Optional
from src.utils import Config

class BaseConverter(ABC):
    """Abstract base class for document converters."""
    
    def __init__(self, config: Optional[Config] = None):
        """Initialize converter with optional configuration."""
```

#### Methods

- `validate_input(input_path: Path) -> Path`: Validates input file
- `convert_document(input_path: Path, output_path: Path) -> str`: Converts document
- `is_available() -> bool`: Checks if converter is available
- `get_info() -> Dict[str, Any]`: Returns converter information

### MarkerConverter

AI-powered converter using the Marker library.

```python
from src.converters import MarkerConverter
from src.utils import Config

# Initialize with default config
converter = MarkerConverter()

# Initialize with custom config
config = Config(force_cpu=True)
converter = MarkerConverter(config=config)
```

#### Methods

- `convert_document(input_path, output_path) -> str`: Convert using Marker
- `is_available() -> bool`: Check if Marker is available
- `get_info() -> Dict`: Get converter information

#### Configuration Options

- `force_cpu`: Force CPU-only mode
- `max_pages`: Maximum pages to process
- `extract_images`: Whether to extract images

### FallbackConverter

Reliable converter using PyMuPDF.

```python
from src.converters import FallbackConverter

converter = FallbackConverter()
result = converter.convert_document("input.pdf", "output.md")
```

#### Methods

- `convert_document(input_path, output_path) -> str`: Convert using PyMuPDF
- `is_available() -> bool`: Check if PyMuPDF is available
- `get_info() -> Dict`: Get converter information

### SmartConverter

Intelligent multi-method converter with automatic fallback.

```python
from src.converters import SmartConverter
from src.utils import Config

# Default initialization (tries Marker, falls back to PyMuPDF)
converter = SmartConverter()

# Custom configuration
config = Config(force_fallback=True)
converter = SmartConverter(config=config)

# Convert document
result = converter.convert_document("input.pdf", "output.md")

# Get conversion information
info = converter.get_conversion_info()
print(f"Used method: {info['last_method']}")
```

#### Methods

- `convert_document(input_path, output_path) -> str`: Smart conversion
- `is_available() -> bool`: Check if any method is available
- `get_conversion_info() -> Dict`: Get detailed conversion information
- `get_info() -> Dict`: Get converter information

#### Conversion Methods

The SmartConverter tries methods in this order:

1. **MarkerConverter**: High-quality AI conversion
2. **FallbackConverter**: Reliable PyMuPDF conversion

## Utility Classes

### Config

Configuration management for converters.

```python
from src.utils import Config

# Default configuration
config = Config()

# Custom configuration
config = Config(
    force_cpu=True,
    force_fallback=False,
    extract_images=True,
    log_level="DEBUG",
    output_format="markdown"
)

# Update configuration (immutable)
updated_config = config.update(force_cpu=False)

# Convert to dictionary
config_dict = config.to_dict()

# Create from dictionary
config = Config.from_dict(config_dict)
```

#### Properties

- `force_cpu: bool` - Force CPU-only mode
- `force_fallback: bool` - Force fallback converter
- `extract_images: bool` - Extract embedded images
- `log_level: str` - Logging level ("DEBUG", "INFO", "WARNING", "ERROR")
- `output_format: str` - Output format ("markdown")

### Logger

Logging utilities for the project.

```python
from src.utils import setup_logger

# Basic logger
logger = setup_logger(__name__)

# Logger with custom level
logger = setup_logger(__name__, level="DEBUG")

# Logger with file output
logger = setup_logger(__name__, file_path="conversion.log")

# Use logger
logger.info("Starting conversion")
logger.error("Conversion failed", exc_info=True)
```

#### Functions

- `setup_logger(name, level="INFO", file_path=None) -> Logger`: Setup logger
- `get_logger(name) -> Logger`: Get existing logger

### Validator

Input validation utilities.

```python
from src.utils import validate_pdf
from pathlib import Path

# Validate PDF file
try:
    validated_path = validate_pdf("document.pdf")
    print(f"Valid PDF: {validated_path}")
except FileNotFoundError:
    print("File not found")
except ValueError:
    print("Not a valid PDF file")
```

#### Functions

- `validate_pdf(input_path) -> Path`: Validate PDF file

## CLI Interface

The main CLI interface is provided by `pdf_converter.py`.

```bash
# Basic usage
python pdf_converter.py input.pdf

# Advanced usage
python pdf_converter.py input.pdf \
    --output output.md \
    --force-fallback \
    --extract-images \
    --debug \
    --force-cpu
```

### CLI Arguments

- `input_file`: Input PDF file path
- `--output, -o`: Output file path
- `--force-fallback`: Force fallback converter
- `--extract-images`: Extract embedded images
- `--force-cpu`: Force CPU-only mode
- `--debug`: Enable debug logging
- `--config`: Configuration file path

## Error Handling

### Exception Types

The project defines several custom exceptions:

```python
class ConversionError(Exception):
    """Base exception for conversion errors."""
    pass

class ConverterNotAvailableError(ConversionError):
    """Raised when a converter is not available."""
    pass

class ValidationError(ConversionError):
    """Raised when input validation fails."""
    pass
```

### Error Handling Patterns

```python
from src.converters import SmartConverter
from src.utils import setup_logger

logger = setup_logger(__name__)

try:
    converter = SmartConverter()
    result = converter.convert_document("input.pdf", "output.md")
    logger.info("Conversion successful")
    
except ConversionError as e:
    logger.error(f"Conversion failed: {e}")
    
except Exception as e:
    logger.error(f"Unexpected error: {e}", exc_info=True)
```

## Examples

### Basic Conversion

```python
from src.converters import SmartConverter
from pathlib import Path

def basic_conversion():
    converter = SmartConverter()
    
    input_file = Path("sample_documents/document.pdf")
    output_file = Path("output/document.md")
    
    result = converter.convert_document(input_file, output_file)
    return result
```

### Advanced Configuration

```python
from src.converters import SmartConverter
from src.utils import Config, setup_logger

def advanced_conversion():
    # Setup configuration
    config = Config(
        force_cpu=True,
        extract_images=True,
        log_level="DEBUG"
    )
    
    # Setup logging
    logger = setup_logger(__name__, level=config.log_level)
    
    # Initialize converter
    converter = SmartConverter(config=config)
    
    # Convert with error handling
    try:
        result = converter.convert_document("input.pdf", "output.md")
        
        # Get conversion details
        info = converter.get_conversion_info()
        logger.info(f"Conversion method: {info['last_method']}")
        
        return result
        
    except Exception as e:
        logger.error(f"Conversion failed: {e}")
        raise
```

### Batch Processing

```python
from src.converters import SmartConverter
from pathlib import Path
import json

def batch_conversion(input_dir: str, output_dir: str):
    converter = SmartConverter()
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    
    # Ensure output directory exists
    output_path.mkdir(parents=True, exist_ok=True)
    
    results = []
    
    # Process all PDF files
    for pdf_file in input_path.glob("*.pdf"):
        output_file = output_path / f"{pdf_file.stem}.md"
        
        try:
            result = converter.convert_document(pdf_file, output_file)
            results.append({
                "input": str(pdf_file),
                "output": str(output_file),
                "success": True,
                "size": len(result)
            })
            
        except Exception as e:
            results.append({
                "input": str(pdf_file),
                "success": False,
                "error": str(e)
            })
    
    # Save results
    with open(output_path / "batch_results.json", 'w') as f:
        json.dump(results, f, indent=2)
    
    return results
```

## Integration Examples

### Flask Web Application

```python
from flask import Flask, request, jsonify
from src.converters import SmartConverter
from pathlib import Path
import tempfile

app = Flask(__name__)
converter = SmartConverter()

@app.route('/convert', methods=['POST'])
def convert_document():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    with tempfile.NamedTemporaryFile(suffix='.pdf') as temp_input:
        file.save(temp_input.name)
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md') as temp_output:
            try:
                result = converter.convert_document(
                    Path(temp_input.name),
                    Path(temp_output.name)
                )
                
                return jsonify({
                    'success': True,
                    'markdown': result,
                    'info': converter.get_conversion_info()
                })
                
            except Exception as e:
                return jsonify({
                    'success': False,
                    'error': str(e)
                }), 500

if __name__ == '__main__':
    app.run(debug=True)
```

### Jupyter Notebook Integration

```python
# Cell 1: Setup
from src.converters import SmartConverter
from src.utils import Config, setup_logger
from pathlib import Path
import IPython.display as display

# Cell 2: Initialize
config = Config(extract_images=True, log_level="INFO")
converter = SmartConverter(config=config)
logger = setup_logger(__name__)

# Cell 3: Convert and Display
def convert_and_display(pdf_path: str):
    input_file = Path(pdf_path)
    output_file = Path("output") / f"{input_file.stem}.md"
    
    # Convert
    result = converter.convert_document(input_file, output_file)
    
    # Display results
    print(f"Conversion completed: {len(result)} characters")
    
    # Show first 500 characters
    print("\\nMarkdown Preview:")
    display.Markdown(result[:500] + "..." if len(result) > 500 else result)
    
    return result

# Cell 4: Usage
result = convert_and_display("sample_documents/document.pdf")
```

This API documentation provides comprehensive coverage of all classes, methods, and usage patterns in the Marker Document Converter project.
