"""
Fix all LaTeX formatting issues in the QuizCraft report
"""

# Read the corrupted file
with open("QuizCraft_SDP_Complete_Report_BACKUP.tex", "r", encoding="utf-8") as f:
    content = f.read()

# Fix 1: enumitem package typo
content = content.replace("\\usepackage{enum item}", "\\usepackage{enumitem}")

# Fix 2: Add placeins package if not present
if "\\usepackage{placeins}" not in content:
    content = content.replace(
        "\\usepackage{setspace}",
        "\\usepackage{setspace}\n\\usepackage{placeins}  % For \\FloatBarrier"
    )

# Fix 3: Add widow/orphan control if not present  
if "\\widowpenalty" not in content:
    geometry_end = content.find("}")
    # Find the geometry closing brace
    geo_start = content.find("\\geometry{")
    if geo_start != -1:
        geo_end = content.find("}", geo_start)
        insert_pos = geo_end + 2  # After the closing brace and newline
        
        widow_control = """\n% Prevent orphans and widows (single lines at top/bottom of page)
\\widowpenalty=10000
\\clubpenalty=10000

% Better spacing for lists
\\setlist{itemsep=3pt, topsep=6pt, partopsep=0pt, parsep=0pt}
"""
        content = content[:insert_pos] + widow_control + content[insert_pos:]

# Fix 4: Change enumerate labels to avoid confusion with section numbers
# Objectives section
content = content.replace(
    "\\section{Objectives}\r\n\r\nThe primary objectives of this project are:\r\n\r\n\\begin{enumerate}[noitemsep]",
    "\\section{Objectives}\r\n\r\nThe primary objectives of this project are:\r\n\r\n\\begin{enumerate}[label=(\\roman*), leftmargin=*, itemsep=4pt]"
)

# Sprint Structure
content = content.replace(
    "\\textbf{Sprint Structure:}\r\n\\begin{enumerate}[noitemsep]",
    "\\textbf{Sprint Structure:}\r\n\\begin{enumerate}[label=(\\alph*), leftmargin=*]"
)

# Algorithm steps
content = content.replace(
    "\\textbf{Algorithm for Quiz Generation and Vector Search Indexing:}\r\n\r\n\\begin{enumerate}[noitemsep]",
    "\\textbf{Algorithm for Quiz Generation and Vector Search Indexing:}\r\n\r\n\\begin{enumerate}[label=Step \\arabic*:, leftmargin=*, itemsep=4pt]"
)

# Functional Requirements
content = content.replace(
    "\\subsection{Functional Requirements}\r\n\r\n\\begin{enumerate}[noitemsep]",
    "\\subsection{Functional Requirements}\r\n\r\n\\begin{enumerate}[label=FR-\\arabic*:, leftmargin=*, itemsep=4pt]"
)

# Non-functional Requirements
content = content.replace(
    "\\subsection{Non-functional Requirements}\r\n\r\n\\begin{enumerate}[noitemsep]",
    "\\subsection{Non-functional Requirements}\r\n\r\n\\begin{enumerate}[label=NFR-\\arabic*:, leftmargin=*, itemsep=4pt]"
)

# Fix 5: Add clearpage before major chapters
content = content.replace(
    "\\end{itemize}\r\n\r\n\\chapter{BACKGROUND}",
    "\\end{itemize}\r\n\r\n\\clearpage  % Start new chapter on fresh page\r\n\r\n\\chapter{BACKGROUND}"
)

content = content.replace(
    "\\end{enumerate}\r\n\r\n\\chapter{IMPLEMENTATION}",
    "\\end{enumerate}\r\n\r\n\\clearpage  % Start new chapter on fresh page\r\n\r\n\\chapter{IMPLEMENTATION}"
)

# Fix 6: Add FloatBarrier after figure groups to prevent them from floating too far
# After ER diagram group
content = content.replace(
    "\\label{fig:dbschema}\r\n\\end{figure}\r\n\r\n\\section{Features",
    "\\label{fig:dbschema}\r\n\\end{figure}\r\n\r\n\\FloatBarrier  % Keep figures in this section\r\n\r\n\\section{Features"
)

# Write the fixed content
with open("QuizCraft_SDP_Complete_Report.tex", "w", encoding="utf-8") as f:
    f.write(content)

print("✓ Fixed enumitem package typo")
print("✓ Added widow/orphan control")
print("✓ Added better list spacing")
print("✓ Changed enumerate labels to avoid confusion:")
print("  - Objectives: (i), (ii), (iii)")
print("  - Sprint: (a), (b), (c)")  
print("  - Algorithm: Step 1:, Step 2:")
print("  - Functional Req: FR-1:, FR-2:")
print("  - Non-functional: NFR-1:, NFR-2:")
print("✓ Added clearpage directives for better page breaks")
print("✓ Added FloatBarrier to keep figures organized")
print("\nLaTeX report successfully formatted!")
print(f"Output: QuizCraft_SDP_Complete_Report.tex")
