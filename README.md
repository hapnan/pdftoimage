# PDF to Image Converter

A Python tool to convert PDF files to images (PNG, JPG, TIFF, PPM) with support for single or multiple file processing.

## Features

- ✅ Convert single or multiple PDF files
- ✅ Support for multiple image formats: PNG, JPG, TIFF, PPM
- ✅ Batch processing with wildcards
- ✅ Customizable DPI resolution
- ✅ Select specific page ranges to convert
- ✅ Automatic page numbering
- ✅ Error handling for corrupted PDFs

## Prerequisites

### 1. Install Poppler

**Windows:**
1. Download Poppler from: https://github.com/oschwartz10612/poppler-windows/releases/
2. Extract to a location (e.g., `C:\Program Files\poppler`)
3. Add `C:\Program Files\poppler\Library\bin` to your PATH environment variable

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install poppler-utils
```

**macOS:**
```bash
brew install poppler
```

### 2. Verify Poppler Installation

```bash
pdftoppm -h
```

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/pdftoimage.git
cd pdftoimage

# Install dependencies using uv
uv sync
```

## Usage

### Basic Examples

**Convert a single PDF to PNG:**
```bash
uv run python main.py example.pdf
```

**Convert to JPG format:**
```bash
uv run python main.py example.pdf -f jpg
```

**Convert multiple PDFs:**
```bash
uv run python main.py file1.pdf file2.pdf file3.pdf
```

**Convert all PDFs in current directory:**
```bash
uv run python main.py *.pdf
```

**Specify output directory:**
```bash
uv run python main.py example.pdf -o my_images
```

**High-quality conversion (300 DPI):**
```bash
uv run python main.py example.pdf --dpi 300
```

**Convert specific pages:**
```bash
# Convert only page 5
uv run python main.py example.pdf --first-page 5 --last-page 5

# Convert pages 1-3
uv run python main.py example.pdf --first-page 1 --last-page 3

# Convert from page 10 onwards
uv run python main.py example.pdf --first-page 10
```

### Command-Line Options

```
positional arguments:
  pdf_files             PDF file(s) to convert (supports wildcards)

options:
  -h, --help            Show this help message and exit
  -o, --output OUTPUT   Output directory for images (default: output)
  -f, --format {png,jpg,jpeg,ppm,tiff}
                        Output image format (default: png)
  --dpi DPI             Image resolution in DPI (default: 200)
  --first-page N        First page to convert (1-indexed)
  --last-page N         Last page to convert (1-indexed)
```

### Advanced Examples

**Convert multiple PDFs to TIFF with high DPI:**
```bash
uv run python main.py *.pdf -f tiff --dpi 300 -o high_quality
```

**Batch convert with specific naming:**
```bash
uv run python main.py invoice_*.pdf -f jpg -o invoices_images
```

**Convert only first 5 pages of multiple PDFs:**
```bash
uv run python main.py *.pdf --first-page 1 --last-page 5 -o preview
```

## Output Format

Images are saved with the following naming convention:
```
{pdf_filename}_page_{page_number}.{format}
```

Example:
- `document_page_001.png`
- `document_page_002.png`
- `document_page_003.png`

## Tech Stack

- **pdf2image** - PDF to image conversion library
- **Pillow** - Python Imaging Library for image processing
- **Poppler** - PDF rendering library (required system dependency)
- **uv** - Fast Python package installer

## Troubleshooting

**"Poppler is not installed" error:**
- Make sure Poppler is installed and added to your system PATH
- Run `pdftoppm -h` to verify installation

**Memory issues with large PDFs:**
- The tool uses output folders to optimize memory usage
- Consider converting one file at a time for very large PDFs

**Permission errors:**
- Ensure you have write permissions for the output directory
- Try running with administrator privileges if needed

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
