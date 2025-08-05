# Sample Documents Directory

This directory is where you should place your PDF documents for testing and conversion.

## Supported Formats

Currently, Marker primarily supports:
- ✅ **PDF files** (.pdf) - Best support
- ✅ Text-based PDFs work best
- ✅ Scanned PDFs (OCR will be applied)

## What Works Well

Marker excels at converting:

📄 **Academic Papers**
- Research papers with complex formatting
- Mathematical equations and formulas
- Multi-column layouts
- References and citations

📊 **Business Documents**
- Reports with tables and charts
- Presentations converted to PDF
- Financial statements
- Technical documentation

🖼️ **Complex Layouts**
- Documents with images and figures
- Multi-column text
- Headers and footers
- Mixed content types

## Test Documents

To test Marker, try placing these types of documents here:

1. **Simple PDF** - Start with a basic text document
2. **Academic Paper** - Try a research paper with equations
3. **Business Report** - Test with tables and charts
4. **Multi-column Layout** - Test newspaper-style layouts

## How to Use

Once you have documents in this directory:

1. **Single Document:**
   ```bash
   python basic_converter.py sample_documents/your_file.pdf
   ```

2. **All Documents:**
   ```bash
   python batch_converter.py sample_documents/
   ```

3. **Interactive Mode:**
   ```bash
   python interactive_explorer.py
   ```

## Tips for Best Results

- 📋 Use high-quality PDFs when possible
- 📝 Text-based PDFs convert faster than scanned images
- 🔍 Check that text is selectable in your PDF
- 💾 Ensure you have enough disk space for output files
- ⏱️ First conversion may take longer (model download)

---

Place your PDF files here and start converting! 🚀
