"""
Validation utilities for input/output paths and files.
"""

from pathlib import Path
from typing import Union


def validate_pdf(file_path: Union[str, Path]) -> Path:
    """
    Validate that a file is a readable PDF.
    
    Args:
        file_path: Path to PDF file
        
    Returns:
        Path object for the validated file
        
    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If file is not a PDF
    """
    file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if not file_path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")
    
    if file_path.suffix.lower() != '.pdf':
        raise ValueError(f"File is not a PDF: {file_path}")
    
    return file_path


def validate_output_path(output_path: Union[str, Path]) -> Path:
    """
    Validate and prepare output path.
    
    Args:
        output_path: Desired output path
        
    Returns:
        Path object for the validated output path
        
    Raises:
        ValueError: If path is invalid
    """
    output_path = Path(output_path)
    
    # Create parent directories if they don't exist
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Ensure .md extension
    if output_path.suffix.lower() != '.md':
        output_path = output_path.with_suffix('.md')
    
    return output_path


def get_default_output_path(input_path: Union[str, Path], output_dir: Union[str, Path] = None) -> Path:
    """
    Generate default output path for a given input file.
    
    Args:
        input_path: Input PDF file path
        output_dir: Optional output directory (defaults to input file directory)
        
    Returns:
        Default output path with .md extension
    """
    input_path = Path(input_path)
    
    if output_dir:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        return output_dir / f"{input_path.stem}.md"
    else:
        return input_path.with_suffix('.md')


def ensure_directory(path: Union[str, Path]) -> Path:
    """
    Ensure a directory exists, creating it if necessary.
    
    Args:
        path: Directory path
        
    Returns:
        Path object for the directory
    """
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    return path
