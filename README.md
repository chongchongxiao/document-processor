# Document Processor

A specialized agent for handling PDF, Word, and PowerPoint documents with advanced processing capabilities.

## Features

- **PDF Processing**: Extract text, tables, and metadata from PDF documents
- **Word Documents**: Read, edit, and convert DOCX files  
- **PowerPoint**: Extract content from PPTX presentations
- **Format Conversion**: Convert between PDF, DOCX, PPTX formats
- **OCR Support**: Extract text from scanned documents
- **Watermarking**: Add text watermarks to documents
- **Batch Processing**: Handle multiple documents simultaneously

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage
```python
from document_processor import DocumentProcessor

# Initialize processor
processor = DocumentProcessor()

# Process a document
result = processor.process_file("document.pdf", action="extract_text")
```

### Agent Integration
This project is designed to work as an OpenClaw agent skill for automated document processing workflows.

## Supported Formats

- **PDF**: `.pdf`
- **Word**: `.docx`, `.doc`  
- **PowerPoint**: `.pptx`, `.ppt`
- **Excel**: `.xlsx`, `.xls` (basic support)

## Dependencies

- python-docx: Word document processing
- PyPDF2: PDF manipulation  
- python-pptx: PowerPoint processing
- pdfplumber: Advanced PDF text extraction
- LibreOffice: Format conversion (system dependency)

## License

MIT License