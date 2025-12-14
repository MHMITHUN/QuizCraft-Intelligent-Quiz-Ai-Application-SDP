from docx import Document
import json

# Load the document
doc = Document('SWE Quizcraft Report.docx')

print("=" * 80)
print("QUIZCRAFT REPORT STRUCTURE ANALYSIS")
print("=" * 80)

# Extract document structure
structure = {
    "sections": [],
    "tables": [],
    "images": [],
    "styles_used": set()
}

current_section = None
section_counter = 0

print("\n### DOCUMENT OUTLINE ###\n")

for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if not text:
        continue
    
    style_name = para.style.name
    structure["styles_used"].add(style_name)
    
    # Print headings
    if 'Heading' in style_name or 'Title' in style_name:
        level = style_name.replace('Heading ', '').replace('Title', '0')
        indent = "  " * (int(level[0]) if level[0].isdigit() else 0)
        print(f"{indent}[{style_name}] {text}")
        
        structure["sections"].append({
            "level": level,
            "title": text,
            "style": style_name,
            "paragraph_index": i
        })
    elif len(text) > 100 and i < 50:
        # Print first few paragraphs to understand content
        print(f"  [Content Preview] {text[:80]}...")

# Analyze tables
print("\n### TABLES FOUND ###\n")
for i, table in enumerate(doc.tables):
    print(f"Table {i+1}: {len(table.rows)} rows x {len(table.columns)} columns")
    structure["tables"].append({
        "index": i,
        "rows": len(table.rows),
        "columns": len(table.columns)
    })
    
    # Print first row (usually headers)
    if table.rows:
        headers = [cell.text.strip() for cell in table.rows[0].cells]
        print(f"  Headers: {headers}")

# Check for images
print("\n### IMAGES/SHAPES ###\n")
from docx.oxml.table import CT_Tbl
from docx.oxml.text.paragraph import CT_P
from docx.table import _Cell, Table
from docx.text.paragraph import Paragraph

image_count = 0
for rel in doc.part.rels.values():
    if "image" in rel.target_ref:
        image_count += 1
        print(f"Image {image_count}: {rel.target_ref}")
        structure["images"].append(rel.target_ref)

print(f"\nTotal Images: {image_count}")

# Document properties
print("\n### DOCUMENT PROPERTIES ###\n")
print(f"Total Paragraphs: {len(doc.paragraphs)}")
print(f"Total Tables: {len(doc.tables)}")
print(f"Total Sections: {len(doc.sections)}")
print(f"Unique Styles Used: {len(structure['styles_used'])}")
print(f"Styles: {', '.join(sorted(structure['styles_used']))}")

# Save structure to JSON
with open('report_structure.json', 'w', encoding='utf-8') as f:
    structure["styles_used"] = list(structure["styles_used"])
    json.dump(structure, f, indent=2, ensure_ascii=False)

print("\n" + "=" * 80)
print("Structure saved to report_structure.json")
print("=" * 80)
