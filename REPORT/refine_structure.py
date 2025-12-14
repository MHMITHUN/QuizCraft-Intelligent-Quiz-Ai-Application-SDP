import re

file_path = "QuizCraft_SDP_Complete_Report.tex"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Insert Chapter 2 BACKGROUND
# Look for the start of the "Traditional Manual Quiz Platforms" section
# It is currently a \subsection
target = r"\subsection{Traditional Manual Quiz Platforms}"
replacement = r"\clearpage" + "\n" + r"\chapter{BACKGROUND}" + "\n\n" + r"\section{Existing System Analysis}" + "\n\n" + target

if target in content:
    content = content.replace(target, replacement)
    print("Inserted Chapter 2 BACKGROUND")
else:
    print("Error: Could not find target subsection")

# 2. Fix Spacing (Titles)
# Current: \titlespacing*{\chapter}{0pt}{50pt}{40pt}
# New: \titlespacing*{\chapter}{0pt}{-20pt}{20pt} (Less top space, less bottom space)
content = re.sub(
    r"\\titlespacing\*\{\\chapter\}\{0pt\}\{50pt\}\{40pt\}",
    r"\\titlespacing*{\\chapter}{0pt}{-20pt}{20pt}",
    content
)

# 3. Fix Spacing (TOC)
# Add \setlength{\cftbeforechapskip}{10pt} after \usepackage{tocloft}
if "\\usepackage{tocloft}" in content:
    content = content.replace(
        "\\usepackage{tocloft}",
        "\\usepackage{tocloft}\n\\setlength{\\cftbeforechapskip}{10pt}\n\\setlength{\\cftbeforesecskip}{3pt}"
    )

# 4. Fix Margins (Optional, but user asked for "best alignment")
# Let's reduce top margin slightly to 0.8in to reduce whitespace
content = re.sub(
    r"top=1in,",
    r"top=0.8in,",
    content
)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Refined structure and spacing.")
