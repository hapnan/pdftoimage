import argparse
import sys
from pathlib import Path
from pdf2image import convert_from_path
from pdf2image.exceptions import (
    PDFInfoNotInstalledError,
    PDFPageCountError,
    PDFSyntaxError
)


def convert_pdf_to_images(pdf_path: Path, output_dir: Path, image_format: str = "png", dpi: int = 200, first_page: int = None, last_page: int = None):
    """
    Convert a single PDF file to images.
    
    Args:
        pdf_path: Path to the PDF file
        output_dir: Directory to save the converted images
        image_format: Output image format (png, jpg, ppm, tiff)
        dpi: Resolution of the output images (default: 200)
        first_page: First page to convert (1-indexed, optional)
        last_page: Last page to convert (1-indexed, optional)
    """
    try:
        print(f"Converting {pdf_path.name}...")
        
        # Convert PDF to images
        images = convert_from_path(
            pdf_path,
            dpi=dpi,
            output_folder=output_dir,
            fmt=image_format,
            first_page=first_page,
            last_page=last_page
        )
        
        # Save images with proper naming
        pdf_name = pdf_path.stem
        start_page = first_page if first_page else 1
        for i, image in enumerate(images, start=start_page):
            output_path = output_dir / f"{pdf_name}_page_{i:03d}.{image_format}"
            image.save(output_path, image_format.upper())
            print(f"  ✓ Saved: {output_path.name}")
        
        print(f"✓ Successfully converted {len(images)} page(s) from {pdf_path.name}\n")
        return True
        
    except PDFInfoNotInstalledError:
        print("ERROR: Poppler is not installed. Please install Poppler first.")
        print("Download from: https://github.com/oschwartz10612/poppler-windows/releases/")
        return False
    except PDFPageCountError:
        print(f"ERROR: Could not determine page count for {pdf_path.name}")
        return False
    except PDFSyntaxError:
        print(f"ERROR: PDF syntax error in {pdf_path.name}")
        return False
    except Exception as e:
        print(f"ERROR: Failed to convert {pdf_path.name}: {str(e)}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Convert PDF files to images",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert single PDF to PNG
  python main.py input.pdf -o output_folder
  
  # Convert multiple PDFs to JPG
  python main.py file1.pdf file2.pdf file3.pdf -f jpg
  
  # Convert all PDFs in a folder with high DPI
  python main.py *.pdf -f png --dpi 300
        """
    )
    
    parser.add_argument(
        "pdf_files",
        nargs="+",
        type=str,
        help="PDF file(s) to convert (supports wildcards)"
    )
    
    parser.add_argument(
        "-o", "--output",
        type=str,
        default="output",
        help="Output directory for images (default: output)"
    )
    
    parser.add_argument(
        "-f", "--format",
        type=str,
        choices=["png", "jpg", "jpeg", "ppm", "tiff"],
        default="png",
        help="Output image format (default: png)"
    )
    
    parser.add_argument(
        "--dpi",
        type=int,
        default=200,
        help="Image resolution in DPI (default: 200)"
    )
    
    parser.add_argument(
        "--first-page",
        type=int,
        default=None,
        help="First page to convert (1-indexed)"
    )
    
    parser.add_argument(
        "--last-page",
        type=int,
        default=None,
        help="Last page to convert (1-indexed)"
    )
    
    args = parser.parse_args()
    
    # Normalize format
    image_format = args.format.lower()
    if image_format == "jpeg":
        image_format = "jpg"
    
    # Create output directory
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Output directory: {output_dir.absolute()}\n")
    
    # Collect all PDF files
    pdf_files = []
    for pattern in args.pdf_files:
        path = Path(pattern)
        if path.is_file() and path.suffix.lower() == ".pdf":
            pdf_files.append(path)
        elif "*" in pattern or "?" in pattern:
            # Handle wildcards
            pdf_files.extend(Path(".").glob(pattern))
        else:
            print(f"Warning: {pattern} is not a valid PDF file")
    
    if not pdf_files:
        print("ERROR: No PDF files found")
        sys.exit(1)
    
    print(f"Found {len(pdf_files)} PDF file(s) to convert\n")
    print(f"Settings: Format={image_format.upper()}, DPI={args.dpi}\n")
    print("=" * 60)
    
    # Convert all PDFs
    success_count = 0
    for pdf_path in pdf_files:
        if convert_pdf_to_images(pdf_path, output_dir, image_format, args.dpi, args.first_page, args.last_page):
            success_count += 1
    
    # Summary
    print("=" * 60)
    print(f"\nConversion complete: {success_count}/{len(pdf_files)} file(s) successful")
    
    if success_count < len(pdf_files):
        sys.exit(1)


if __name__ == "__main__":
    main()
