# Marker Document Converter

A professional Python project for converting PDF documents to Markdown format using multiple conversion methods with intelligent fallback support.

## 🚀 Features

- **Multiple Conversion Methods**: Marker-based AI conversion with PyMuPDF fallback
- **Smart Fallback System**: Automatically switches between methods for maximum reliability
- **Professional Architecture**: Clean, modular design with abstract base classes
- **Comprehensive Error Handling**: Robust error management and validation
- **Image Extraction**: Supports extracting and saving embedded images
- **CLI Interface**: Easy-to-use command-line interface with detailed options
- **Configuration Management**: Flexible configuration system for different use cases
- **Extensive Logging**: Detailed logging for debugging and monitoring
- **Apple Silicon Support**: Special handling for M1/M2 Mac compatibility issues

## What is Marker?

Marker is a powerful document conversion tool that can convert PDFs and other documents to Markdown with exceptional quality. It's particularly good at:

- 📄 Converting complex PDF layouts
- 📊 Handling tables and figures
- 🧮 Processing mathematical equations
- 📑 Managing multi-column text
- 🎨 Preserving formatting and structure

## 📁 Project Structure

```
marker/
├── src/
│   ├── __init__.py
│   ├── converters/
│   │   ├── __init__.py
│   │   ├── base_converter.py      # Abstract base class
│   │   ├── marker_converter.py    # AI-powered conversion
│   │   ├── fallback_converter.py  # Reliable PyMuPDF conversion
│   │   └── smart_converter.py     # Intelligent multi-method converter
│   └── utils/
│       ├── __init__.py
│       ├── logger.py              # Logging utilities
│       ├── validator.py           # Input validation
│       └── config.py              # Configuration management
├── examples/
│   ├── basic_example.py           # Simple usage example
│   └── advanced_example.py        # Advanced features demo
├── tests/
│   ├── __init__.py
│   └── test_converters.py         # Comprehensive test suite
├── docs/
│   └── API.md                     # API documentation
├── sample_documents/              # Test documents
├── output/                        # Conversion outputs
├── pdf_converter.py               # Main CLI application
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## 🛠 Installation

### Prerequisites

- Python 3.8 or higher
- pip or conda package manager

### Install Dependencies

```bash
# Install all dependencies
pip install -r requirements.txt

# Or using conda
conda install --file requirements.txt -c conda-forge
```

### Verify Installation

```bash
python test_installation.py
```

## 🏃‍♂️ Quick Start

### Command Line Usage

```bash
# Basic conversion
python pdf_converter.py sample_documents/document.pdf

# Convert to specific output file
python pdf_converter.py sample_documents/document.pdf -o output/my_document.md

# Force fallback method (more reliable)
python pdf_converter.py sample_documents/document.pdf --force-fallback

# Enable debug logging
python pdf_converter.py sample_documents/document.pdf --debug
```

### Python API Usage

```python
from src.converters import SmartConverter
from pathlib import Path

# Initialize converter
converter = SmartConverter()

# Convert document
result = converter.convert_document(
    input_path=Path("document.pdf"),
    output_path=Path("output/document.md")
)

print(f"Conversion completed: {len(result)} characters")
```

## 📚 Usage Examples

### Basic Example

```python
from src.converters import SmartConverter
from src.utils import setup_logger
from pathlib import Path

# Setup logging
logger = setup_logger(__name__)

def convert_single_document():
    """Convert a single PDF to Markdown."""
    # Initialize converter
    converter = SmartConverter()
    
    # Check availability
    if not converter.is_available():
        logger.error("No conversion methods available!")
        return
    
    # Convert document
    input_file = Path("sample_documents/19-JUN-2025.PDF")
    output_file = Path("output/converted_document.md")
    
    try:
        result = converter.convert_document(input_file, output_file)
        logger.info(f"✅ Conversion successful: {len(result)} characters")
        
        # Display conversion info
        info = converter.get_conversion_info()
        logger.info(f"Used method: {info.get('last_method', 'unknown')}")
        
    except Exception as e:
        logger.error(f"❌ Conversion failed: {e}")

if __name__ == "__main__":
    convert_single_document()
```

### Advanced Configuration

```python
from src.converters import SmartConverter
from src.utils import Config, setup_logger
from pathlib import Path

def advanced_conversion():
    """Advanced conversion with custom configuration."""
    # Setup custom configuration
    config = Config(
        force_cpu=True,
        extract_images=True,
        log_level="DEBUG"
    )
    
    # Setup logger with config
    logger = setup_logger(__name__, level=config.log_level)
    
    # Initialize converter with config
    converter = SmartConverter(config=config)
    
    # Convert document
    input_file = Path("sample_documents/document.pdf")
    output_file = Path("output/document.md")
    
    try:
        result = converter.convert_document(input_file, output_file)
        logger.info(f"✅ Conversion successful!")
        
        # Get conversion details
        info = converter.get_conversion_info()
        logger.info(f"Conversion method: {info['last_method']}")
        
        return result
        
    except Exception as e:
        logger.error(f"❌ Conversion failed: {e}")
        raise

if __name__ == "__main__":
    advanced_conversion()
```

## 🔧 Configuration

The project uses a flexible configuration system:

```python
from src.utils import Config

# Default configuration
config = Config()

# Custom configuration
config = Config(
    force_cpu=True,          # Force CPU-only mode
    force_fallback=True,     # Force fallback converter
    extract_images=True,     # Extract embedded images
    log_level="DEBUG",       # Logging level
    output_format="markdown" # Output format
)

# Update configuration
updated_config = config.update(force_cpu=False)
```

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
python -m pytest tests/ -v

# Or run test file directly
python tests/test_converters.py

# Run with coverage
python -m pytest tests/ --cov=src --cov-report=html
```

## 🔍 Troubleshooting

### Common Issues

1. **SDPA Errors on Apple Silicon**
   ```bash
   # Set environment variables before running
   export PYTORCH_ENABLE_MPS_FALLBACK=1
   export FORCE_CPU=1
   python pdf_converter.py document.pdf
   ```

2. **Memory Issues with Large Documents**
   ```bash
   # Force CPU mode to reduce memory usage
   python pdf_converter.py document.pdf --force-cpu
   ```

3. **Conversion Quality Issues**
   ```bash
   # Use fallback method for better reliability
   python pdf_converter.py document.pdf --force-fallback
   ```

### Debug Mode

Enable detailed logging:

```bash
python pdf_converter.py document.pdf --debug
```

Or in Python:

```python
from src.utils import setup_logger
logger = setup_logger(__name__, level="DEBUG")
```

## 🏗 Architecture

### Converter Hierarchy

```
BaseConverter (Abstract)
├── MarkerConverter (AI-powered)
├── FallbackConverter (PyMuPDF-based)
└── SmartConverter (Multi-method with fallback)
```

### Key Components

- **BaseConverter**: Abstract base class defining the converter interface
- **MarkerConverter**: Advanced AI-powered conversion using the Marker library
- **FallbackConverter**: Reliable conversion using PyMuPDF library
- **SmartConverter**: Intelligent converter that tries multiple methods
- **Config**: Centralized configuration management
- **Logger**: Comprehensive logging utilities
- **Validator**: Input validation and path handling

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Marker](https://github.com/VikParuchuri/marker) - Advanced PDF to Markdown conversion
- [PyMuPDF](https://pymupdf.readthedocs.io/) - Reliable PDF processing
- [PyTorch](https://pytorch.org/) - Machine learning framework

## 📈 Performance Notes

- **Marker**: High-quality conversion with AI models, slower but more accurate
- **PyMuPDF**: Fast and reliable, good for simple documents
- **Smart Converter**: Best of both worlds with automatic fallback

## 🔮 Future Enhancements

- [ ] Support for additional document formats (DOCX, PPTX)
- [ ] Web interface for easy document conversion
- [ ] Batch processing with progress bars
- [ ] OCR support for scanned documents
- [ ] Custom styling and formatting options
- [ ] Integration with cloud storage services

---

**Happy Converting! 🎉**

For questions, issues, or contributions, please visit the [GitHub repository](https://github.com/namitkhurana/marker-document-converter).
