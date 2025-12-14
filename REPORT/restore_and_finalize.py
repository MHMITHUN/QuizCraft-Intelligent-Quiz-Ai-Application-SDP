import re

# 1. Read Backup (Source of Chapters 1-3)
with open("QuizCraft_SDP_Complete_Report_BACKUP.tex", "r", encoding="utf-8") as f:
    backup_content = f.read()

# Extract Chapters 1-3 from backup
# Find start of document
doc_start_backup = backup_content.find(r"\begin{document}")
# Find start of Chapter 4
chap4_start_backup = backup_content.find(r"\chapter{IMPLEMENTATION}")

if chap4_start_backup == -1:
    print("Error: Could not find Chapter 4 in backup")
    exit(1)

chapters_1_3 = backup_content[doc_start_backup:chap4_start_backup]

# 2. Apply Formatting Fixes to Chapters 1-3 (same as fix_formatting.py)
# Fix enumitem typo (if present in this chunk)
chapters_1_3 = chapters_1_3.replace("\\usepackage{enum item}", "\\usepackage{enumitem}")

# Fix Objectives list
chapters_1_3 = chapters_1_3.replace(
    "\\section{Objectives}\n\n The primary objectives of this project are:\n\n\\begin{enumerate}[noitemsep]",
    "\\section{Objectives}\n\n The primary objectives of this project are:\n\n\\begin{enumerate}[label=(\\roman*), leftmargin=*, itemsep=4pt]"
)
# Try with \r\n just in case
chapters_1_3 = chapters_1_3.replace(
    "\\section{Objectives}\r\n\r\nThe primary objectives of this project are:\r\n\r\n\\begin{enumerate}[noitemsep]",
    "\\section{Objectives}\r\n\r\nThe primary objectives of this project are:\r\n\r\n\\begin{enumerate}[label=(\\roman*), leftmargin=*, itemsep=4pt]"
)

# Fix Sprint Structure
chapters_1_3 = chapters_1_3.replace(
    "\\textbf{Sprint Structure:}\n\\begin{enumerate}[noitemsep]",
    "\\textbf{Sprint Structure:}\n\\begin{enumerate}[label=(\\alph*), leftmargin=*]"
)
chapters_1_3 = chapters_1_3.replace(
    "\\textbf{Sprint Structure:}\r\n\\begin{enumerate}[noitemsep]",
    "\\textbf{Sprint Structure:}\r\n\\begin{enumerate}[label=(\\alph*), leftmargin=*]"
)

# Fix Algorithm steps
chapters_1_3 = chapters_1_3.replace(
    "\\textbf{Algorithm for Quiz Generation and Vector Search Indexing:}\n\n\\begin{enumerate}[noitemsep]",
    "\\textbf{Algorithm for Quiz Generation and Vector Search Indexing:}\n\n\\begin{enumerate}[label=Step \\arabic*:, leftmargin=*, itemsep=4pt]"
)
chapters_1_3 = chapters_1_3.replace(
    "\\textbf{Algorithm for Quiz Generation and Vector Search Indexing:}\r\n\r\n\\begin{enumerate}[noitemsep]",
    "\\textbf{Algorithm for Quiz Generation and Vector Search Indexing:}\r\n\r\n\\begin{enumerate}[label=Step \\arabic*:, leftmargin=*, itemsep=4pt]"
)

# Fix 1.3.4 Retrieval & Assessment (Restore content)
missing_content = r"""\subsection{Retrieval \& Assessment}

\begin{itemize}[noitemsep]
    \item The user takes the quiz, and their responses are recorded in the \texttt{quiz\_histories} collection.
    \item When searching, the user's query is also converted to a vector, which is used to perform a cosine similarity search against the indexed question vectors to find highly relevant material.
\end{itemize}
"""
# Regex to find the empty section
# It might look like \subsection{Retrieval & Assessment}\s*\subsection{...}
# We need to escape backslashes in the replacement string for re.sub
replacement_str = missing_content.replace("\\", "\\\\") + r"\n\n\\subsection"
chapters_1_3 = re.sub(
    r"\\subsection\{Retrieval & Assessment\}\s*\\subsection",
    replacement_str,
    chapters_1_3
)

# Add clearpage before Background
chapters_1_3 = chapters_1_3.replace(
    "\\chapter{BACKGROUND}",
    "\\clearpage\n\\chapter{BACKGROUND}"
)

# 3. Read Current File (Source of Preamble and Chapter 4+)
with open("QuizCraft_SDP_Complete_Report.tex", "r", encoding="utf-8") as f:
    current_content = f.read()

# Extract Preamble
doc_start_current = current_content.find(r"\begin{document}")
preamble = current_content[:doc_start_current]

# Extract Chapter 4 onwards
# We need to find where Chapter 4 starts in the CURRENT file.
# Note: In the current file, Chapter 4 might be the FIRST thing after \begin{document} because of the deletion.
# So we can just take everything from \begin{document} onwards?
# No, the current file has \begin{document} ... \section{Back-End} ...
# It seems "Chapter 4" header might be missing or I missed it.
# Let's check if \chapter{IMPLEMENTATION} exists in current file.
chap4_start_current = current_content.find(r"\chapter{IMPLEMENTATION}")

if chap4_start_current == -1:
    # If header is missing, maybe it starts with \section{Back-End}?
    # We need to reconstruct the Chapter 4 header.
    # But wait, the figure grids I inserted were for Chapter 4.
    # They were inserted "after section header".
    # Let's assume the current file content is mostly Chapter 4+.
    # We will take everything after \begin{document} (excluding title page if it's there, but current file has title page).
    # Wait, current file has Title Page (lines 107-113 in Step 239).
    # Then line 116 is \section{Back-End}.
    # So Chapter 4 header is MISSING in current file too!
    # I need to add `\chapter{IMPLEMENTATION}` and `\section{Interface Design}` (which was missing).
    
    # Let's extract everything from `\section{Back-End}` onwards.
    backend_start = current_content.find(r"\section{Back-End}")
    chapters_4_plus = current_content[backend_start:]
    
    # We need to reconstruct the start of Chapter 4
    # Chapter 4 Start:
    # \chapter{IMPLEMENTATION}
    # \section{Interface Design}
    # [The Figure Grids]
    # \section{Back-End}
    
    # I need to get the Figure Grids from the current file.
    # They are likely at the end or somewhere.
    # In Step 239, they were at lines 849+.
    # But I ran `fix_misplaced_grids.py` which moved them.
    # Let's find them.
    grid_start = current_content.find(r"\begin{figure}[H]")
    # There might be multiple figures. We want the ones with label `fig:ui_grid_1`.
    grid_1_start = current_content.find(r"\label{fig:ui_grid_1}")
    if grid_1_start != -1:
        # Find the start of this figure block
        # It's tricky to find the exact start backwards.
        # But `fix_misplaced_grids.py` inserted them "after section header".
        # If I can't find them easily, I will RE-GENERATE them.
        pass
    
    # Let's just RE-GENERATE the Chapter 4 start and grids.
    # And take the rest (Back-End onwards) from current file.
    
    grid_content = r"""
\chapter{IMPLEMENTATION}

This chapter details the technical execution of the QuizCraft project, covering the client-side user interface (Front-End), the server-side logic and data management (Back-End), and the major functional components (Modules) developed to achieve the stated objectives.

\section{Interface Design}

The user interface was designed to be intuitive, responsive, and accessible. The following figures demonstrate the key screens of the application.

\begin{figure}[H]
    \centering
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_16_1.jpeg}
        \caption{Welcome Screen}
        \label{fig:welcome}
    \end{subfigure}
    \hfill
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_16_2.jpeg}
        \caption{Sign Up}
        \label{fig:signup}
    \end{subfigure}
    \hfill
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_16_3.jpeg}
        \caption{Admin Dashboard}
        \label{fig:admin_dash}
    \end{subfigure}
    
    \vspace{1em}
    
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_16_4.jpeg}
        \caption{Subscription}
        \label{fig:sub}
    \end{subfigure}
    \hfill
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_16_5.jpeg}
        \caption{Generate Quiz}
        \label{fig:gen_quiz}
    \end{subfigure}
    \hfill
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_16_6.jpeg}
        \caption{Teacher Home}
        \label{fig:teacher}
    \end{subfigure}
    \caption{User Interface - Authentication and Core Features}
    \label{fig:ui_grid_1}
\end{figure}

\clearpage

\begin{figure}[H]
    \centering
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_17_1.jpeg}
        \caption{Student Home}
        \label{fig:student}
    \end{subfigure}
    \hfill
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_17_2.jpeg}
        \caption{Leaderboard}
        \label{fig:leaderboard}
    \end{subfigure}
    \hfill
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_17_3.jpeg}
        \caption{Quiz Taking}
        \label{fig:quiz_taking}
    \end{subfigure}
    
    \vspace{1em}
    
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_18_1.jpeg}
        \caption{Analytics Dashboard}
        \label{fig:analytics}
    \end{subfigure}
    \hfill
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_18_2.jpeg}
        \caption{Results Screen}
        \label{fig:results}
    \end{subfigure}
    \hfill
    \begin{subfigure}[b]{0.32\textwidth}
        \centering
        \includegraphics[width=\textwidth]{figure_18_3.jpeg}
        \caption{Performance Charts}
        \label{fig:charts}
    \end{subfigure}
    \caption{User Interface - Student Features and Analytics}
    \label{fig:ui_grid_2}
\end{figure}
"""
    chapters_4_plus = grid_content + "\n\n" + chapters_4_plus

else:
    # If Chapter 4 header exists, we just take it.
    chapters_4_plus = current_content[chap4_start_current:]


# 4. Combine Everything
final_document = preamble + chapters_1_3 + "\n\n\\clearpage\n\n" + chapters_4_plus

# Ensure \end{document} is at the very end and only once
final_document = final_document.replace("\\end{document}", "")
final_document += "\n\\end{document}"

# Write Final File
with open("QuizCraft_SDP_Complete_Report.tex", "w", encoding="utf-8") as f:
    f.write(final_document)

print("Successfully restored Chapters 1-3, applied fixes, and merged with Chapter 4 grids.")
