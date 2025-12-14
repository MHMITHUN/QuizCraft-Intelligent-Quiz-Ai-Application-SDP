from docx import Document

# Load the document
doc = Document('SWE Quizcraft Report.docx')

print("=" * 100)
print("DETAILED REPORT CONTENT EXTRACTION")
print("=" * 100)

# Extract ALL text content with structure
for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text:
        style = para.style.name
        
        # Determine if it's a heading
        if 'Heading' in style or 'Title' in style:
            level = style.replace('Heading ', '').replace('Title', '0')
            if level.isdigit():
                level_num = int(level)
                prefix = "#" * (level_num + 1)
            else:
                prefix = "#"
            print(f"\n{prefix} {text}")
        else:
            # Regular text
            if len(text) > 20:  # Skip very short lines
                print(f"{text}")

# Extract table contents
print("\n\n" + "=" * 100)
print("TABLES CONTENT")
print("=" * 100)

for table_num, table in enumerate(doc.tables, 1):
    print(f"\n### Table {table_num} ###")
    for row_num, row in enumerate(table.rows):
        row_data = [cell.text.strip() for cell in row.cells]
        print(" | ".join(row_data))
        if row_num == 0:
            print("-" * 80)

print("\n" + "=" * 100)
