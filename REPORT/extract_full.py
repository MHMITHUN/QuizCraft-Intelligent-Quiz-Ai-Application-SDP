from docx import Document
import sys

# Set UTF-8 encoding for console output
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')

# Load the document
doc = Document('SWE Quizcraft Report.docx')

output_lines = []
output_lines.append("=" * 100)
output_lines.append("QUIZCRAFT REPORT - FULL CONTENT EXTRACTION")
output_lines.append("=" * 100)
output_lines.append("")

# Extract ALL text content
current_chapter = ""
for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if not text:
        continue
    
    style = para.style.name
    
    # Format based on style
    if 'Title' in style:
        output_lines.append(f"\n{'='*100}")
        output_lines.append(f"TITLE: {text}")
        output_lines.append(f"{'='*100}\n")
    elif 'Heading 2' in style:
        output_lines.append(f"\n\n## {text}")
        output_lines.append("=" * 80)
        current_chapter = text
    elif 'Heading 3' in style:
        output_lines.append(f"\n### {text}")
        output_lines.append("-" * 60)
    elif 'Heading 4' in style:
        output_lines.append(f"\n#### {text}")
    elif 'Heading 5' in style:
        output_lines.append(f"\n##### {text}")
    else:
        output_lines.append(text)

# Save to file with UTF-8 encoding
with open('report_full_content.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(output_lines))

print("Content successfully saved to report_full_content.txt")
print(f"Total paragraphs extracted: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")
