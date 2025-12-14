import re

file_path = "QuizCraft_SDP_Complete_Report.tex"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

with open("structure.txt", "w", encoding="utf-8") as f:
    f.write(f"Total lines: {len(lines)}\n")
    for i, line in enumerate(lines):
        if line.strip().startswith("\\chapter") or line.strip().startswith("\\section") or line.strip().startswith("\\subsection"):
            f.write(f"{i+1}: {line.strip()}\n")
