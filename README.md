# PDF Last Page Extractor

A simple Python utility that extracts the last page from a PDF file and saves it as a separate PDF document.

## Features

- **GUI File Selection**: Uses a file picker dialog for easy PDF selection
- **Automatic Naming**: Saves the extracted page with `_last_page` suffix
- **Same Directory Output**: Saves the new PDF in the same folder as the original
- **Clean Interface**: No persistent GUI windows, just the file picker

## Requirements

- Python 3.6+
- `pikepdf` library
- `tkinter` (usually included with Python)

## Installation

1. Install the required dependency:
```bash
pip install pikepdf
```

2. Download or copy the script to your desired location.

## Usage

1. Run the script:
```bash
python pdf_extractor.py
```

2. A file picker dialog will open - select your PDF file

3. The last page will be extracted and saved in the same directory with `_last_page` added to the filename

### Example

If you select a file named `document.pdf`, the script will create `document_last_page.pdf` containing only the final page.

## How It Works

1. Opens a file selection dialog using tkinter
2. Uses pikepdf to read the selected PDF
3. Extracts the last page (index: `len(pages) - 1`)
4. Creates a new PDF with just that page
5. Saves it with an automatically generated filename

## Error Handling

- If no file is selected, the script will display a warning message
- The script handles PDF reading/writing through pikepdf's built-in error handling

## License

This script is provided as-is for educational and utility purposes.