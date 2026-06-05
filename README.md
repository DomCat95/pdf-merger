# PDF Merger

> Merges images (JPG, PNG) and PDFs into a single PDF document, with a double click.

## The problem
You often need to merge a mix of formats into one PDF: phone photos, JPEG scans, existing PDF pages. Doing it by hand with online tools means uploading confidential files to third-party servers, one at a time. Inconvenient and insecure.

## The solution
A Python script that grabs **all** image and PDF files from an `input/` folder, sorts them by name, and merges them into a single `output.pdf`. Images are converted to PDF pages on the fly; existing PDFs are appended page by page.

Everything runs **locally**: no file ever leaves your machine.

## How it works
1. Drop the files to merge into the `input/` folder
2. Run the script (or the compiled executable)
3. Find the result in `output.pdf`

Page order follows the alphabetical order of filenames — so naming them `01_`, `02_`, `03_`... puts you in control of the sequence.

## Features
- Handles mixed `.jpg`, `.jpeg`, `.png` and `.pdf`
- Automatic conversion of transparent images (RGBA → RGB)
- Error handling: a corrupted file is skipped, it won't break the run
- Can be compiled into a **standalone executable** with PyInstaller (no Python needed on the target PC)

## 🛠️ Tech Stack
`Python` · `Pillow` · `pypdf` · `PyInstaller`

## ▶️ Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run
python merge_pdf.py
```

## 📦 Build the executable

```bash
pip install pyinstaller
pyinstaller --onefile merge_pdf.py
```

The executable lands in the `dist/` folder. Create an `input/` folder next to it, drop your files, and run.

## 📁 Structure

```
pdf-merger/
├── merge_pdf.py
├── requirements.txt
├── input/            ← your files here
└── output.pdf        ← result (generated)
```

---
*Made by Domenico Catalano*
