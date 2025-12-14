import fitz  # PyMuPDF

# Open the PDF
pdf_path = "SWE Quizcraft report.pdf"
doc = fitz.open(pdf_path)

print("="*100)
print("DETAILED PAGE-BY-PAGE ANALYSIS - FIGURES AND CAPTIONS")
print("="*100)

# Pages with images based on extraction
image_pages = [4, 9, 10, 11, 16, 17, 18]

for page_num in image_pages:
    print(f"\n{'='*100}")
    print(f"PAGE {page_num}")
    print(f"{'='*100}")
    
    page = doc[page_num - 1]  # 0-indexed
    text = page.get_text()
    
    # Print the text content
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    for line in lines:
        print(line)
    
    images = page.get_images()
    print(f"\n[Images on this page: {len(images)}]")

doc.close()

print("\n" + "="*100)
print("ANALYSIS COMPLETE")
print("="*100)
