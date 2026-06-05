"""
PDF Merger
----------
Merges all image files (JPG, JPEG, PNG) and PDFs found in the `input/`
folder into a single PDF, sorted alphabetically by filename.

Images are converted into PDF pages via Pillow; existing PDFs are
appended page by page with pypdf.

Usage:
    1. Put the files to merge into the `input/` folder
    2. Run the script (or the compiled executable)
    3. Find the result in `output.pdf`

Author: Domenico Catalano
"""

import io
import sys
from pathlib import Path

from PIL import Image
from pypdf import PdfReader, PdfWriter

# Supported extensions
IMAGE_EXTS = {".jpg", ".jpeg", ".png"}
PDF_EXT = ".pdf"

# Output filename
OUTPUT_NAME = "output.pdf"


def get_base_dir() -> Path:
    """
    Return the folder where the script or executable lives.
    Works both when run directly (.py) and when frozen with PyInstaller.
    """
    if getattr(sys, "frozen", False):
        # Executable compiled with PyInstaller
        return Path(sys.executable).parent
    return Path(__file__).parent


def image_to_pdf_bytes(image_path: Path) -> bytes:
    """Convert an image into a single-page PDF and return its bytes."""
    with Image.open(image_path) as img:
        # PDFs don't support transparency/RGBA: convert to RGB
        if img.mode in ("RGBA", "P", "LA"):
            img = img.convert("RGB")
        buffer = io.BytesIO()
        img.save(buffer, format="PDF")
        return buffer.getvalue()


def collect_files(input_dir: Path) -> list[Path]:
    """Collect and sort supported files from the input folder."""
    files = [
        f for f in input_dir.iterdir()
        if f.is_file() and f.suffix.lower() in IMAGE_EXTS | {PDF_EXT}
    ]
    # Case-insensitive alphabetical sort
    return sorted(files, key=lambda f: f.name.lower())


def merge(files: list[Path], output_path: Path) -> int:
    """Merge files into the output PDF. Return the total number of pages."""
    writer = PdfWriter()
    total_pages = 0

    for file in files:
        ext = file.suffix.lower()
        try:
            if ext in IMAGE_EXTS:
                pdf_bytes = image_to_pdf_bytes(file)
                reader = PdfReader(io.BytesIO(pdf_bytes))
            elif ext == PDF_EXT:
                reader = PdfReader(str(file))
            else:
                continue

            for page in reader.pages:
                writer.add_page(page)
                total_pages += 1

            print(f"  [OK] {file.name}  (+{len(reader.pages)} pages)")

        except Exception as e:
            print(f"  [SKIP] {file.name}  ->  {e}")

    with open(output_path, "wb") as out:
        writer.write(out)

    return total_pages


def main() -> None:
    base_dir = get_base_dir()
    input_dir = base_dir / "input"
    output_path = base_dir / OUTPUT_NAME

    print("=" * 48)
    print("  PDF MERGER")
    print("=" * 48)

    if not input_dir.exists():
        input_dir.mkdir()
        print(f"\n'input/' folder created at:\n  {input_dir}")
        print("Add the files to merge and run again.")
        _pause_and_exit()
        return

    files = collect_files(input_dir)

    if not files:
        print(f"\nNo JPG/PNG/PDF files found in 'input/'.")
        _pause_and_exit()
        return

    print(f"\nFound {len(files)} files. Merging...\n")
    total = merge(files, output_path)

    print(f"\n{'-' * 48}")
    print(f"  Done: {total} pages -> {OUTPUT_NAME}")
    print(f"{'-' * 48}")
    _pause_and_exit()


def _pause_and_exit() -> None:
    """Final pause: useful when launching the executable by double-click."""
    if getattr(sys, "frozen", False):
        input("\nPress ENTER to close...")


if __name__ == "__main__":
    main()
