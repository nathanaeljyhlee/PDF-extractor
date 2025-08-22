import os
import pikepdf
from tkinter import Tk, filedialog

def extract_last_page(input_pdf):
    # Build output path
    folder, filename = os.path.split(input_pdf)
    name, ext = os.path.splitext(filename)
    output_pdf = os.path.join(folder, f"{name}_last_page{ext}")

    # Extract last page
    with pikepdf.open(input_pdf) as pdf:
        last_page_num = len(pdf.pages) - 1
        new_pdf = pikepdf.Pdf.new()
        new_pdf.pages.append(pdf.pages[last_page_num])
        new_pdf.save(output_pdf)

    print(f"✅ Last page saved to: {output_pdf}")

if __name__ == "__main__":
    # Hide root window
    root = Tk()
    root.withdraw()

    # Open file picker
    input_pdf = filedialog.askopenfilename(
        title="Select a PDF file",
        filetypes=[("PDF files", "*.pdf")]
    )

    if input_pdf:
        extract_last_page(input_pdf)
    else:
        print("⚠️ No file selected.")
