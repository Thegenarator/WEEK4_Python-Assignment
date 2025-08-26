import os
import pdfplumber
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def read_and_modify_pdf():
    try:
        filename = input("Enter the PDF filename (e.g., file.pdf): ")

        if not os.path.exists(filename):
            print("❌ Error: File not found.")
            return

        # Try reading PDF with pdfplumber
        text = ""
        with pdfplumber.open(filename) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"

        if not text.strip():
            print("❌ No readable text found in the PDF.")
            return

        modified_text = text.upper()

        new_filename = f"modified_{os.path.basename(filename).replace('.pdf', '')}.pdf"
        c = canvas.Canvas(new_filename, pagesize=letter)

        # Basic line wrapping (not perfect, but works for demonstration)
        y = 750
        for line in modified_text.split('\n'):
            c.drawString(72, y, line[:100])  # limit line length
            y -= 15
            if y < 72:
                c.showPage()
                y = 750

        c.save()

        print(f"✅ Modified PDF saved as: {new_filename}")

    except Exception as e:
        print(f"❌ Unexpected error: {e}")

# Run it
read_and_modify_pdf()
