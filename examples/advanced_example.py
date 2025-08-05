#!/usr/bin/env python3
"""
Example: Advanced Converter Usage

This example demonstrates advanced features and error handling.
"""

import sys
import logging
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.converters import SmartConverter, MarkerConverter, FallbackConverter
from src.utils import setup_logger, Config


def demonstrate_smart_converter():
    """Demonstrate smart converter with automatic fallback."""
    print("\\n🧠 Smart Converter Demo")
    print("-" * 40)
    
    converter = SmartConverter()
    
    # Show detailed information
    info = converter.get_conversion_info()
    print(f"Total methods: {info['total_methods']}")
    print(f"Available methods: {info['available_methods']}")
    
    for method in info['methods']:
        status = "✅" if method['available'] else "❌"
        print(f"  {status} {method['name']}: {method['description']}")
    
    # Try conversion with fallback
    input_file = "sample_documents/19-JUN-2025.PDF"
    if Path(input_file).exists():
        output_file = "output/advanced_smart.md"
        print(f"\\nConverting: {input_file}")
        
        result = converter.convert_document(input_file, output_file)
        if result:
            print(f"✅ Smart conversion successful!")
            print(f"📄 Output: {output_file}")
        else:
            print("❌ Smart conversion failed")


def demonstrate_individual_converters():
    """Demonstrate individual converter usage."""
    print("\\n🔧 Individual Converter Demo")
    print("-" * 40)
    
    input_file = "sample_documents/19-JUN-2025.PDF"
    if not Path(input_file).exists():
        print(f"❌ Input file not found: {input_file}")
        return
    
    # Try Marker converter
    print("\\n1. Marker Converter (with SDPA fixes)")
    try:
        config = Config(force_cpu=False)
        marker_converter = MarkerConverter(config=config)
        if marker_converter.is_available():
            result = marker_converter.convert_document(input_file, "output/advanced_marker.md")
            if result:
                print("✅ Marker conversion successful!")
            else:
                print("❌ Marker conversion failed (likely SDPA issue)")
        else:
            print("❌ Marker not available")
    except Exception as e:
        print(f"❌ Marker error: {e}")
    
    # Try Marker CPU-only
    print("\\n2. Marker Converter (CPU-only mode)")
    try:
        config = Config(force_cpu=True)
        marker_cpu = MarkerConverter(config=config)
        if marker_cpu.is_available():
            result = marker_cpu.convert_document(input_file, "output/advanced_marker_cpu.md")
            if result:
                print("✅ Marker CPU conversion successful!")
            else:
                print("❌ Marker CPU conversion failed")
        else:
            print("❌ Marker not available")
    except Exception as e:
        print(f"❌ Marker CPU error: {e}")
    
    # Try Fallback converter
    print("\\n3. Fallback Converter (PyMuPDF)")
    try:
        fallback_converter = FallbackConverter()
        result = fallback_converter.convert_document(input_file, "output/advanced_fallback.md")
        if result:
            print("✅ Fallback conversion successful!")
        else:
            print("❌ Fallback conversion failed")
    except Exception as e:
        print(f"❌ Fallback error: {e}")


def demonstrate_configuration():
    """Demonstrate configuration usage."""
    print("\\n⚙️ Configuration Demo")
    print("-" * 40)
    
    # Create custom configuration
    config = Config(
        force_fallback=False,
        extract_images=True,
        log_level="DEBUG"
    )
    
    print(f"Configuration settings:")
    for key, value in config.to_dict().items():
        print(f"  {key}: {value}")
    
    # Create updated config
    updated_config = config.update(force_cpu=True)
    print(f"\\nUpdated config (force_cpu=True):")
    for key, value in updated_config.to_dict().items():
        print(f"  {key}: {value}")
    
    # Create config from dictionary
    config_dict = {"force_cpu": True, "log_level": "ERROR"}
    dict_config = Config.from_dict(config_dict)
    print(f"\\nConfig from dictionary:")
    print(f"  Force CPU: {dict_config.force_cpu}")
    print(f"  Log Level: {dict_config.log_level}")


def main():
    """Run advanced examples."""
    # Set up logging
    setup_logger(level="INFO")
    
    print("🎯 PDF to Markdown Converter - Advanced Examples")
    print("=" * 60)
    
    try:
        demonstrate_smart_converter()
        demonstrate_individual_converters()
        demonstrate_configuration()
        
        print("\\n🎉 Advanced examples completed!")
        print("\\n💡 Tips:")
        print("   • Smart converter automatically handles compatibility issues")
        print("   • Fallback converter is most reliable for production use")
        print("   • Use configuration for customizing behavior")
        
    except Exception as e:
        print(f"\\n❌ Error in examples: {e}")
        logging.exception("Full error details:")


if __name__ == "__main__":
    main()
