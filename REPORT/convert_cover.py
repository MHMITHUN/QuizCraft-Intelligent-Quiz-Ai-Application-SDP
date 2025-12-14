"""
Convert DOCX cover to PDF for LaTeX inclusion
"""
import subprocess
import os
import sys

# Try using LibreOffice/Word CLI if available
docx_path = r"m:\Program all\QuizCraft SDP\REPORT\SWE COVER.docx"
pdf_path = r"m:\Program all\QuizCraft SDP\REPORT\SWE_COVER.pdf"

# Try using soffice (LibreOffice) command line
try:
    # Check if LibreOffice is available
    result = subprocess.run(
        ['soffice', '--headless', '--convert-to', 'pdf', '--outdir', 
         r'm:\Program all\QuizCraft SDP\REPORT', docx_path],
        capture_output=True,
        text=True,
        timeout=30
    )
    
    if result.returncode == 0:
        # Rename output
        generated_pdf = r"m:\Program all\QuizCraft SDP\REPORT\SWE COVER.pdf"
        if os.path.exists(generated_pdf):
            if os.path.exists(pdf_path):
                os.remove(pdf_path)
            os.rename(generated_pdf, pdf_path)
        print(f"Successfully converted to {pdf_path}")
    else:
        print(f"LibreOffice conversion failed: {result.stderr}")
        raise Exception("Conversion failed")
        
except Exception as e:
    print(f"LibreOffice method failed: {e}")
    print("\nPlease convert 'SWE COVER.docx' to PDF manually:")
    print("1. Open 'SWE COVER.docx' in Word/LibreOffice")
    print("2. Save as 'SWE_COVER.pdf' in the same folder")
    print("3. Then re-run the LaTeX compile")
    sys.exit(1)
