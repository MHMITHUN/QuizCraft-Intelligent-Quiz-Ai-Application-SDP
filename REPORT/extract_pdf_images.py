import fitz  # PyMuPDF
import os
from pathlib import Path

# Open the PDF
pdf_path = "SWE Quizcraft report.pdf"
doc = fitz.open(pdf_path)

# Create images directory
images_dir = Path("extracted_images")
images_dir.mkdir(exist_ok=True)

print("=" * 80)
print("PDF ANALYSIS - QuizCraft Report")
print("=" * 80)
print(f"\nTotal Pages: {len(doc)}")
print(f"\nExtracting images to: {images_dir}")
print("\n" + "=" * 80)

# Track all images and their locations
image_list = []
image_count = 0

# Extract images from each page
for page_num in range(len(doc)):
    page = doc[page_num]
    image_list_page = page.get_images()
    
    if image_list_page:
        print(f"\n--- Page {page_num + 1} ---")
        print(f"Images found: {len(image_list_page)}")
    
    for img_index, img in enumerate(image_list_page):
        xref = img[0]
        image_count += 1
        
        # Extract the image
        base_image = doc.extract_image(xref)
        image_bytes = base_image["image"]
        image_ext = base_image["ext"]
        
        # Save the image
        image_filename = f"figure_{page_num+1}_{img_index+1}.{image_ext}"
        image_path = images_dir / image_filename
        
        with open(image_path, "wb") as img_file:
            img_file.write(image_bytes)
        
        print(f"  [{image_count}] Saved: {image_filename} ({len(image_bytes)} bytes)")
        
        image_list.append({
            "page": page_num + 1,
            "filename": image_filename,
            "size": len(image_bytes)
        })

print("\n" + "=" * 80)
print(f"EXTRACTION COMPLETE")
print(f"Total images extracted: {image_count}")
print("=" * 80)

# Also extract text structure to understand figure captions
print("\n\nEXTRACTING TEXT STRUCTURE FOR FIGURE IDENTIFICATION...\n")

for page_num in range(min(len(doc), 50)):  # First 50 pages
    page = doc[page_num]
    text = page.get_text()
    
    # Look for figure and table references
    lines = text.split('\n')
    for i, line in enumerate(lines):
        line_lower = line.lower().strip()
        if 'figure' in line_lower or 'fig.' in line_lower or 'table' in line_lower:
            if len(line.strip()) > 0 and len(line.strip()) < 150:
                print(f"Page {page_num+1}: {line.strip()}")

doc.close()

print("\n" + "=" * 80)
print("Done! Check the 'extracted_images' folder for all figures.")
print("=" * 80)
