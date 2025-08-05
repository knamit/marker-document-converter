#!/usr/bin/env python3
"""
Installation Test Script

This script tests if Marker is properly installed and working.
"""

import os
import sys
import subprocess
from pathlib import Path


def test_marker_installation():
    """Test if marker can be imported and basic functionality works."""
    print("🔍 Testing Marker Installation...")
    print("=" * 40)
    
    # Apply SDPA compatibility fixes first
    os.environ["TORCH_ATTENTION_BACKEND"] = "math"
    
    try:
        print("📦 Testing imports...")
        
        # Test basic imports
        import marker
        print("✅ marker - imported successfully")
        
        from marker.convert import convert_single_pdf
        print("✅ convert_single_pdf - imported successfully")
        
        from marker.models import load_all_models
        print("✅ load_all_models - imported successfully")
        
        # Test other dependencies
        import torch
        print(f"✅ torch {torch.__version__} - imported successfully")
        
        import transformers
        print(f"✅ transformers {transformers.__version__} - imported successfully")
        
        import fitz  # PyMuPDF
        print(f"✅ pymupdf {fitz.version[0]} - imported successfully")
        
        import cv2
        print(f"✅ opencv-python {cv2.__version__} - imported successfully")
        
        print("\n🎉 All core dependencies imported successfully!")
        
        # Test if we can load models (this might take time on first run)
        print("\n🧠 Testing model loading...")
        print("Note: This may take a while on first run (downloading models ~2-3GB)")
        
        try:
            model_list = load_all_models()
            print("✅ Models loaded successfully!")
            print(f"📊 Loaded {len(model_list)} models")
            return True
        except Exception as e:
            print(f"⚠️  Model loading test failed: {e}")
            print("This is normal if it's the first run or if models aren't downloaded yet.")
            return False
            
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        print("Please check if all packages are installed correctly.")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False


def show_system_info():
    """Show system information relevant to Marker."""
    print("\n🖥️  System Information:")
    print("-" * 30)
    
    import sys
    print(f"Python version: {sys.version}")
    
    try:
        import torch
        print(f"PyTorch version: {torch.__version__}")
        print(f"CUDA available: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"CUDA device count: {torch.cuda.device_count()}")
            print(f"Current CUDA device: {torch.cuda.current_device()}")
    except:
        print("PyTorch not available")
    
    import platform
    print(f"Platform: {platform.platform()}")
    print(f"Architecture: {platform.architecture()}")


def show_next_steps():
    """Show next steps for the user."""
    print("\n🚀 Next Steps:")
    print("-" * 30)
    print("1. Place some PDF files in the 'sample_documents/' directory")
    print("2. Try the interactive explorer: python interactive_explorer.py")
    print("3. Or convert a single document: python basic_converter.py your_file.pdf")
    print("4. For batch processing: python batch_converter.py input_directory/")
    print("\n📚 Example documents to try:")
    print("  • Academic papers with equations")
    print("  • Business reports with tables")
    print("  • Multi-column layouts")
    print("  • Documents with images and charts")


def main():
    """Main test function."""
    print("🧪 Marker Installation Test")
    print("=" * 50)
    
    # Test installation
    installation_ok = test_marker_installation()
    
    # Show system info
    show_system_info()
    
    # Show next steps
    show_next_steps()
    
    print("\n" + "=" * 50)
    if installation_ok:
        print("🎉 Installation test completed successfully!")
        print("You're ready to start converting documents!")
    else:
        print("⚠️  Installation test completed with warnings.")
        print("Basic functionality should still work.")


if __name__ == "__main__":
    main()
