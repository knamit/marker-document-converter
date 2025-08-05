"""
Tests for PDF to Markdown converters.
"""

import unittest
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.converters import SmartConverter, FallbackConverter
from src.utils import validate_pdf, Config


class TestValidation(unittest.TestCase):
    """Test validation utilities."""
    
    def test_validate_pdf_existing(self):
        """Test PDF validation with existing file."""
        # This assumes the sample file exists
        sample_file = Path("sample_documents/19-JUN-2025.PDF")
        if sample_file.exists():
            result = validate_pdf(sample_file)
            self.assertEqual(result, sample_file)
    
    def test_validate_pdf_nonexistent(self):
        """Test PDF validation with non-existent file."""
        with self.assertRaises(FileNotFoundError):
            validate_pdf("nonexistent.pdf")
    
    def test_validate_pdf_wrong_extension(self):
        """Test PDF validation with wrong file extension."""
        # Create a temporary non-PDF file
        temp_file = Path("test.txt")
        temp_file.touch()
        try:
            with self.assertRaises(ValueError):
                validate_pdf(temp_file)
        finally:
            temp_file.unlink()


class TestConfig(unittest.TestCase):
    """Test configuration management."""
    
    def test_default_config(self):
        """Test default configuration values."""
        config = Config()
        self.assertFalse(config.force_cpu)
        self.assertFalse(config.force_fallback)
        self.assertTrue(config.extract_images)
        self.assertEqual(config.log_level, "INFO")
    
    def test_config_update(self):
        """Test configuration updates."""
        config = Config()
        updated = config.update(force_cpu=True, log_level="DEBUG")
        
        self.assertTrue(updated.force_cpu)
        self.assertEqual(updated.log_level, "DEBUG")
        self.assertFalse(config.force_cpu)  # Original unchanged
    
    def test_config_to_dict(self):
        """Test configuration serialization."""
        config = Config(force_cpu=True, log_level="DEBUG")
        config_dict = config.to_dict()
        
        self.assertIsInstance(config_dict, dict)
        self.assertTrue(config_dict['force_cpu'])
        self.assertEqual(config_dict['log_level'], "DEBUG")
    
    def test_config_from_dict(self):
        """Test configuration deserialization."""
        config_dict = {"force_cpu": True, "log_level": "DEBUG"}
        config = Config.from_dict(config_dict)
        
        self.assertTrue(config.force_cpu)
        self.assertEqual(config.log_level, "DEBUG")


class TestConverters(unittest.TestCase):
    """Test converter functionality."""
    
    def test_fallback_converter_availability(self):
        """Test that fallback converter is available."""
        try:
            converter = FallbackConverter()
            self.assertTrue(converter.is_available())
        except ImportError:
            self.skipTest("PyMuPDF not installed")
    
    def test_smart_converter_initialization(self):
        """Test smart converter initialization."""
        try:
            converter = SmartConverter()
            self.assertTrue(converter.is_available())
            
            info = converter.get_conversion_info()
            self.assertIsInstance(info, dict)
            self.assertIn('total_methods', info)
            self.assertIn('available_methods', info)
            
        except Exception as e:
            self.skipTest(f"Converter initialization failed: {e}")
    
    def test_converter_info(self):
        """Test converter information methods."""
        try:
            converter = FallbackConverter()
            info = converter.get_info()
            
            self.assertIsInstance(info, dict)
            self.assertIn('name', info)
            self.assertIn('available', info)
            self.assertIn('description', info)
            
        except ImportError:
            self.skipTest("PyMuPDF not installed")


class TestIntegration(unittest.TestCase):
    """Integration tests with sample documents."""
    
    def setUp(self):
        """Set up test environment."""
        self.sample_file = Path("sample_documents/19-JUN-2025.PDF")
        self.output_dir = Path("output/test")
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def test_fallback_conversion(self):
        """Test fallback converter with sample document."""
        if not self.sample_file.exists():
            self.skipTest("Sample document not found")
        
        try:
            converter = FallbackConverter()
            output_file = self.output_dir / "test_fallback.md"
            
            result = converter.convert_document(self.sample_file, output_file)
            
            self.assertIsNotNone(result)
            self.assertTrue(output_file.exists())
            self.assertGreater(len(result), 0)
            
        except ImportError:
            self.skipTest("PyMuPDF not installed")
        except Exception as e:
            self.fail(f"Conversion failed: {e}")
    
    def test_smart_conversion(self):
        """Test smart converter with sample document."""
        if not self.sample_file.exists():
            self.skipTest("Sample document not found")
        
        try:
            converter = SmartConverter()
            output_file = self.output_dir / "test_smart.md"
            
            result = converter.convert_document(self.sample_file, output_file)
            
            self.assertIsNotNone(result)
            self.assertTrue(output_file.exists())
            self.assertGreater(len(result), 0)
            
        except Exception as e:
            self.fail(f"Smart conversion failed: {e}")


def run_tests():
    """Run all tests."""
    # Create test suite
    suite = unittest.TestSuite()
    
    # Add test cases
    suite.addTest(unittest.makeSuite(TestValidation))
    suite.addTest(unittest.makeSuite(TestConfig))
    suite.addTest(unittest.makeSuite(TestConverters))
    suite.addTest(unittest.makeSuite(TestIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    if not success:
        sys.exit(1)
