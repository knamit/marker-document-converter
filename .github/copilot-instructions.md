<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

# Copilot Instructions for Marker Document Converter Project

## Project Context
This is a Python project for exploring and using Marker to convert documents (especially PDFs) to Markdown format. The project focuses on document processing, machine learning models, and file conversion workflows.

## Code Style and Preferences
- Use clear, descriptive variable and function names
- Include comprehensive docstrings for all functions and classes
- Add type hints where appropriate
- Follow PEP 8 style guidelines
- Include error handling for file operations and API calls
- Use pathlib.Path for file system operations when possible

## Key Libraries and Technologies
- **Marker**: Primary document conversion library
- **PyMuPDF**: PDF processing
- **Torch/Transformers**: Machine learning models
- **Pillow**: Image processing
- **OpenCV**: Computer vision tasks
- **Pydantic**: Data validation

## Project-Specific Guidelines
- Always include proper error handling for document processing
- Provide user-friendly progress indicators for long-running operations
- Create modular functions that can be easily tested and reused
- Include examples and usage documentation in code comments
- Handle different document formats gracefully
- Optimize for both single document and batch processing workflows

## Common Patterns
- Use try-except blocks for file operations and model loading
- Validate input paths and create output directories as needed
- Provide informative logging and status messages
- Handle memory management for large documents
- Include metadata extraction when available

## Testing Considerations
- Test with various PDF formats and complexities
- Include edge cases for empty files, corrupted documents
- Validate output quality and formatting
- Test batch processing with multiple files
- Consider performance with large documents
