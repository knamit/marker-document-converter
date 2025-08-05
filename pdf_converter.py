#!/usr/bin/env python3
"""
PDF to Markdown Converter CLI

Smart document conversion with automatic fallback capabilities.
"""

import sys
import argparse
import logging
from pathlib import Path
from typing import Optional

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.converters import SmartConverter, MarkerConverter, FallbackConverter
from src.utils import setup_logger, validate_pdf, validate_output_path, Config


def create_parser() -> argparse.ArgumentParser:
    """Create command line argument parser."""
    parser = argparse.ArgumentParser(
        description="Smart PDF to Markdown converter with automatic fallback",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s document.pdf                    # Convert with smart method selection
  %(prog)s document.pdf -o output.md       # Specify output file
  %(prog)s document.pdf --force-fallback   # Use fallback converter only
  %(prog)s document.pdf --force-cpu        # Force CPU-only mode
  %(prog)s --info                          # Show available conversion methods
  %(prog)s --batch folder/ -o output/      # Batch convert (if available)

Methods:
  Smart Converter: Tries Marker first, falls back to PyMuPDF automatically
  Marker: AI-powered conversion (may have compatibility issues)
  Fallback: PyMuPDF-based conversion (always reliable)
        """
    )
    
    # Input/Output arguments
    parser.add_argument(
        "input", 
        nargs='?',
        help="Path to input PDF file or directory (for batch mode)"
    )
    parser.add_argument(
        "-o", "--output", 
        help="Output path for Markdown file or directory"
    )
    
    # Conversion method selection
    method_group = parser.add_mutually_exclusive_group()
    method_group.add_argument(
        "--smart", 
        action="store_true", 
        default=True,
        help="Use smart converter (default)"
    )
    method_group.add_argument(
        "--marker-only", 
        action="store_true",
        help="Use Marker converter only (may fail on some systems)"
    )
    method_group.add_argument(
        "--fallback-only", 
        action="store_true",
        help="Use fallback converter only (PyMuPDF)"
    )
    
    # Compatibility aliases and force options
    parser.add_argument(
        "--force-fallback", 
        action="store_true",
        help="Force fallback converter (alias for --fallback-only)"
    )
    parser.add_argument(
        "--force-cpu", 
        action="store_true",
        help="Force CPU-only mode for Marker (alias for --cpu-only)"
    )
    
    # Marker-specific options
    parser.add_argument(
        "--cpu-only", 
        action="store_true",
        help="Force CPU-only mode for Marker (compatibility)"
    )
    
    # Information and debugging
    parser.add_argument(
        "--info", 
        action="store_true",
        help="Show available conversion methods and exit"
    )
    parser.add_argument(
        "-v", "--verbose", 
        action="store_true",
        help="Enable verbose logging"
    )
    parser.add_argument(
        "--debug", 
        action="store_true",
        help="Enable debug logging"
    )
    
    # Batch processing
    parser.add_argument(
        "--batch", 
        action="store_true",
        help="Enable batch processing mode"
    )
    
    return parser


def show_conversion_info():
    """Display information about available conversion methods."""
    print("\\n📊 PDF to Markdown Converter - Available Methods")
    print("=" * 60)
    
    try:
        smart_converter = SmartConverter()
        info = smart_converter.get_conversion_info()
        
        print(f"\\n🧠 Smart Converter Status:")
        print(f"   Total methods: {info['total_methods']}")
        print(f"   Available methods: {info['available_methods']}")
        print(f"   Has Marker: {'✅' if info['has_marker'] else '❌'}")
        print(f"   Has Fallback: {'✅' if info['has_fallback'] else '❌'}")
        
        print(f"\\n🔧 Available Conversion Methods:")
        for method in info['methods']:
            status = "✅" if method['available'] else "❌"
            print(f"   {status} {method['name']}")
            print(f"      {method['description']}")
            
        recommended = info.get('recommended')
        if recommended:
            print(f"\\n🎯 Recommended: {recommended['name']}")
            
    except Exception as e:
        print(f"❌ Error checking conversion methods: {e}")
        
    print(f"\\n💡 Usage Tips:")
    print(f"   • Use smart converter for best results with automatic fallback")
    print(f"   • Use fallback converter for guaranteed compatibility")
    print(f"   • Enable verbose mode (-v) for detailed progress information")


def convert_single_file(
    input_path: Path, 
    output_path: Optional[Path], 
    converter_type: str,
    cpu_only: bool = False
) -> bool:
    """
    Convert a single PDF file.
    
    Args:
        input_path: Path to input PDF
        output_path: Optional output path
        converter_type: Type of converter to use
        cpu_only: Force CPU-only mode for Marker
        
    Returns:
        True if conversion succeeded, False otherwise
    """
    try:
        # Validate input
        input_path = validate_pdf(input_path)
        
        # Set default output path if not provided
        if not output_path:
            output_path = input_path.with_suffix('.md')
        else:
            output_path = validate_output_path(output_path)
        
        # Create appropriate converter
        if converter_type == "smart":
            config = Config(force_cpu=cpu_only)
            converter = SmartConverter(config=config)
            result = converter.convert_document(input_path, output_path)
        elif converter_type == "marker":
            config = Config(force_cpu=cpu_only)
            converter = MarkerConverter(config=config)
            result = converter.convert_document(input_path, output_path)
        elif converter_type == "fallback":
            converter = FallbackConverter()
            result = converter.convert_document(input_path, output_path)
        else:
            raise ValueError(f"Unknown converter type: {converter_type}")
        
        if result:
            print(f"\\n🎉 Success! Document converted to Markdown.")
            print(f"📄 Input: {input_path}")
            print(f"📄 Output: {output_path}")
            return True
        else:
            print(f"\\n❌ Conversion failed.")
            return False
            
    except Exception as e:
        print(f"\\n❌ Error: {e}")
        return False


def main():
    """Main CLI function."""
    parser = create_parser()
    args = parser.parse_args()
    
    # Set up logging
    log_level = "DEBUG" if args.debug else ("INFO" if not args.verbose else "INFO")
    setup_logger(level=log_level)
    
    # Show information and exit
    if args.info:
        show_conversion_info()
        return
    
    # Validate input argument
    if not args.input:
        parser.print_help()
        print("\\n💡 Use --info to see available conversion methods")
        return
    
    input_path = Path(args.input)
    output_path = Path(args.output) if args.output else None
    
    # Determine converter type
    if args.marker_only:
        converter_type = "marker"
    elif args.fallback_only or args.force_fallback:
        converter_type = "fallback"
    else:
        converter_type = "smart"  # default
    
    # Determine CPU mode
    cpu_only = args.cpu_only or args.force_cpu
    
    # Handle batch processing
    if args.batch or input_path.is_dir():
        print("❌ Batch processing not implemented in this version")
        print("💡 Process files individually for now")
        sys.exit(1)
    
    # Convert single file
    success = convert_single_file(
        input_path, 
        output_path, 
        converter_type,
        cpu_only=cpu_only
    )
    
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()
