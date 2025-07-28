# PDF Outline Extractor

A robust solution for extracting structured outlines (titles and headings) from PDF documents for the Adobe Hackathon Challenge 1A.

Team Details:

1. [Akash Tripathi](https://www.linkedin.com/in/akashtripathi122004/)
2. [Arihant Yadav](https://www.linkedin.com/in/arihant-yadav-07a7a5289/)
3. [Nilanjan Mitra](https://www.linkedin.com/in/nilanjanbmitra/)

## Approach

### Modular Heading Detection

The system uses a modular approach for accurate heading detection:

1. **Text Extraction**

   - Extracts text with positional metadata
   - Processes PDF documents efficiently

2. **Font Analysis**

   - Analyzes font sizes and styles
   - Detects bold and italic text

3. **Hierarchical Classification**
   - Classifies headings into H1, H2, H3 levels
   - Maintains document structure

### Title Extraction Strategy

Multi-layered approach for robust title detection:

1. **PDF Metadata**: First checks document metadata for title field
2. **Position-Based**: Analyzes top portion of first page for large, isolated text
3. **Content Analysis**: Evaluates text for title-like characteristics
4. **Fallback**: Uses filename as last resort

### Performance Optimizations

- Efficient text extraction with PyMuPDF
- OCR with Tesseract for complex fonts
- Single-pass processing for large documents
- Optimized data structures for fast lookups
- Memory-efficient handling of large PDFs
- Containerization for consistent environments

## Models and Libraries Used

- **PyMuPDF (1.23.14)**: Core PDF processing library
- **TesseractOCR with pytesseract (0.3.10)**: OCR Library and API
- **Python Standard Library**: json, re, time, statistics, pathlib, collections
- **No external AI models**: Completely rule-based approach for reliability

## Build and Run Instructions

### Docker Build

```bash
docker build --platform linux/amd64 -t pdf-processor .
```

### Docker Run

```bash
docker run --rm -v $(pwd)/input:/app/input -v $(pwd)/output:/app/output --network none pdf-processor
```

### Local Development

You need to have the following installed:

1. [uv](https://docs.astral.sh/uv/)
2. [python](https://www.python.org/)
3. [tesseract](https://github.com/tesseract-ocr/tesseract?tab=readme-ov-file#installing-tesseract)

For installing dependencies and running the project:

```bash
uv run poe setup
uv run poe start
```

## Performance Results

Test PDF: `/sample_dataset/pdfs/document.pdf`
Number of Pages: 65
Processing Time: 9.93s
Memory Usage: 232.86MB

## Key Features

1. Robust Detection: Handles various PDF layouts and formatting styles
2. Fast Processing: Well under 10-second constraint for 50-page documents
3. Hierarchical Classification: Proper H1/H2/H3 level assignment
4. Error Handling: Graceful handling of malformed PDFs
5. Offline Operation: No network dependencies
6. Docker Support: Containerized for consistent environments

Output Format (schema listed under `sample_dataset/schema/output_schema.json`)

```json
{
  "title": "Document Title",
  "outline": [
    {
      "level": "H1",
      "text": "Main Heading",
      "page": 1
    },
    {
      "level": "H2",
      "text": "Sub Heading",
      "page": 2
    }
  ]
}
```

## Constraints Compliance

✅ Execution time: ≤ 10 seconds for 50-page PDF
✅ Model size: N/A (rule-based approach)
✅ Network: No internet access required
✅ Runtime: CPU-only on AMD64 architecture
✅ Memory: < 16GB RAM usage

## Future Enhancements

Multi-language support for international documents
Machine learning integration for improved accuracy
Support for additional document formats
Advanced layout analysis for complex documents
