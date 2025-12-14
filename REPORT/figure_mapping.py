# Figure Mapping Based on PDF Extraction
# This maps extracted figures to their likely content based on page numbers and report structure

FIGURE_MAPPING = {
    # Page 4 - Early in the report (likely Introduction/Background)
    "figure_4_1.jpeg": {"caption": "QuizCraft Application Logo", "chapter": "Introduction", "label": "fig:logo"},
    "figure_4_2.jpeg": {"caption": "Technology Stack Overview", "chapter": "Introduction", "label": "fig:techstack"},
    
    # Page 9 - System Analysis & Design section (Use Case, Context Diagram)
    "figure_9_1.jpeg": {"caption": "Use Case Diagram", "chapter": "System Analysis", "label": "fig:usecase"},
    "figure_9_2.jpeg": {"caption": "Context Level Diagram (DFD-0)", "chapter": "System Analysis", "label": "fig:context"},
    
    # Page 10 - Continued diagrams
    "figure_10_1.jpeg": {"caption": "Entity-Relationship (ER) Diagram", "chapter": "System Analysis", "label": "fig:er"},
    
    # Page 11 - Algorithms/Flowcharts
    "figure_11_1.jpeg": {"caption": "Quiz Generation Flowchart", "chapter": "System Analysis", "label": "fig:flowchart"},
    "figure_11_2.jpeg": {"caption": "Vector Embedding Process", "chapter": "System Analysis", "label": "fig:embedding"},
    "figure_11_3.jpeg": {"caption": "User Authentication Flow", "chapter": "System Analysis", "label": "fig:authflow"},
    "figure_11_4.jpeg": {"caption": "Database Schema Overview", "chapter": "System Analysis", "label": "fig:dbschema"},
    
    # Pages 16-17 - User Manual / Interface Screenshots
    "figure_16_1.jpeg": {"caption": "Welcome/Onboarding Screen", "chapter": "User Manual", "label": "fig:welcome"},
    "figure_16_2.jpeg": {"caption": "Sign Up Screen", "chapter": "User Manual", "label": "fig:signup"},
    "figure_16_3.jpeg": {"caption": "Admin Dashboard", "chapter": "User Manual", "label": "fig:admindash"},
    "figure_16_4.jpeg": {"caption": "Subscription Screen", "chapter": "User Manual", "label": "fig:subscription"},
    "figure_16_5.jpeg": {"caption": "Generate Quiz Screen", "chapter": "User Manual", "label": "fig:genquiz"},
    "figure_16_6.jpeg": {"caption": "Teacher Home/Class View", "chapter": "User Manual", "label": "fig:teacherhome"},
    
    "figure_17_1.jpeg": {"caption": "Student Home", "chapter": "User Manual", "label": "fig:studenthome"},
    "figure_17_2.jpeg": {"caption": "Leaderboard Screen", "chapter": "User Manual", "label": "fig:leaderboard"},
    "figure_17_3.jpeg": {"caption": "Quiz Taking Interface", "chapter": "User Manual", "label": "fig:quiztaking"},
    
    # Page 18 - More screenshots
    "figure_18_1.jpeg": {"caption": "Analytics Dashboard", "chapter": "User Manual", "label": "fig:analytics"},
    "figure_18_2.jpeg": {"caption": "Results Screen", "chapter": "User Manual", "label": "fig:results"},
    "figure_18_3.jpeg": {"caption": "Performance Charts", "chapter": "User Manual", "label": "fig:charts"},
}

# Print the mapping
print("FIGURE MAPPING")
print("="*80)
for fig, info in FIGURE_MAPPING.items():
    print(f"{fig:25} -> {info['caption']:40} [{info['chapter']}]")

print("\n" + "="*80)
print(f"Total figures mapped: {len(FIGURE_MAPPING)}")
