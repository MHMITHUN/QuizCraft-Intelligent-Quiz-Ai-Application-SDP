file_path = "QuizCraft_SDP_Complete_Report.tex"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

# Define blocks based on analysis
# Indices are 0-based, so line 1 is index 0.
# Intro: 1-84 -> 0 to 84 (exclusive? No, 84 is included) -> 0 to 84
intro_block = lines[0:84]

# Flow: 189-222 -> 188 to 222
flow_block = lines[188:222]

# Background: 223-290 -> 222 to 290
background_block = lines[222:290]

# System Analysis: 291-End -> 290 to End
system_analysis_block = lines[290:]

# Construct new content
new_lines = intro_block + flow_block + background_block + system_analysis_block

with open(file_path, "w", encoding="utf-8") as f:
    f.writelines(new_lines)

print(f"Successfully reordered sections. Total lines: {len(new_lines)}")
