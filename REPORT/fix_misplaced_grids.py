import re

# Read the file
with open("QuizCraft_SDP_Complete_Report.tex", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Remove the misplaced grids from the top (Preamble area)
# The grids start with \begin{figure}[H] and end with \end{figure}
# We know they are at the top, likely between line 7 and 107 based on previous view.
# We can use a regex to find them and remove them if they appear before \begin{document}

document_start = content.find(r"\begin{document}")
preamble = content[:document_start]
body = content[document_start:]

# Regex for the specific grids we added
grid_regex = re.compile(r"\\begin\{figure\}\[H\].*?\\label\{fig:ui_grid_2\}\s*\\end\{figure\}", re.DOTALL)

# Remove from preamble
new_preamble = grid_regex.sub("", preamble)

# 2. Insert grids correctly in Chapter 4
# We need the grid content again
grid_content = r"""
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

# Find insertion point in body
# Look for "Interface Design" or "IMPLEMENTATION"
insert_idx = body.find(r"\section{Interface Design}")
if insert_idx == -1:
    insert_idx = body.find(r"\chapter{IMPLEMENTATION}")
    if insert_idx != -1:
        insert_idx += len(r"\chapter{IMPLEMENTATION}") + 50 # Add some buffer

if insert_idx != -1:
    # Insert after the section header
    newline_idx = body.find("\n", insert_idx) + 1
    new_body = body[:newline_idx] + "\n" + grid_content + "\n" + body[newline_idx:]
else:
    # Fallback: Append to end (should not happen)
    new_body = body + "\n" + grid_content

# 3. Verify and Fix 1.3.4 Retrieval & Assessment
# Check if the content is there
retrieval_section = r"\subsection{Retrieval & Assessment}"
if retrieval_section in new_body:
    # Check if it's followed by "The user takes the quiz..."
    # If not, replace it
    start_idx = new_body.find(retrieval_section)
    next_section_idx = new_body.find(r"\subsection{", start_idx + 1)
    
    section_content = new_body[start_idx:next_section_idx]
    
    if "The user takes the quiz" not in section_content:
        missing_content = r"""\subsection{Retrieval & Assessment}

\begin{itemize}[noitemsep]
    \item The user takes the quiz, and their responses are recorded in the \texttt{quiz\_histories} collection.
    \item When searching, the user's query is also converted to a vector, which is used to perform a cosine similarity search against the indexed question vectors to find highly relevant material.
\end{itemize}

"""
        # Replace the empty section header with the full content
        new_body = new_body.replace(retrieval_section, missing_content, 1)

# Reassemble
final_content = new_preamble + new_body

# Clean up multiple blank lines
final_content = re.sub(r'\n{3,}', '\n\n', final_content)

with open("QuizCraft_SDP_Complete_Report.tex", "w", encoding="utf-8") as f:
    f.write(final_content)

print("Fixed misplaced grids and verified 1.3.4 content.")
