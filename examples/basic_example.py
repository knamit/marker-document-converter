#!/usr/bin/env python3
"""
Example: Basic PDF to Markdown Conversion

This example shows the simplest way to use the smart converter.
"""

import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.converters import SmartConverter
from src.utils import setup_logger


def main():
    """Basic conversion example."""
    # Set up logging
    setup_logger(level="INFO")
    
    # Create smart converter
    converter = SmartConverter()
    
    # Show available methods
    info = converter.get_conversion_info()
    print(f"Available conversion methods: {info['available_methods']}")
    
    # Convert a document (replace with your file path)
    input_file = "sample_documents/OFFERLETTER.pdf"
    output_file = "output/basic_example.md"
    
    if Path(input_file).exists():
        print(f"\\nConverting: {input_file}")
        result = converter.convert_document(input_file, output_file)
        
        if result:
            print(f"✅ Success! Output saved to: {output_file}")
        else:
            print("❌ Conversion failed")
    else:
        print(f"❌ Input file not found: {input_file}")
        print("💡 Update the input_file path to point to your PDF")


if __name__ == "__main__":
    main()
