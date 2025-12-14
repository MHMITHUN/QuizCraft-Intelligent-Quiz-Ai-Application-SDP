import re

file_path = "QuizCraft_SDP_Complete_Report.tex"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Define the missing content
missing_block = r"""

\section{Flow of the Project}

The QuizCraft project follows a defined technological flow, beginning with content ingestion and culminating in quiz storage and intelligent retrieval.

\subsection{Content Ingestion \& Extraction}

\begin{itemize}[noitemsep]
    \item The user uploads content (Text, PDF, or Image) via the mobile interface.
    \item For file uploads, the system uses parsers (\texttt{pdf-parse}) or Optical Character Recognition (OCR) (\texttt{Tesseract.js}) to extract the clean, readable text.
\end{itemize}

\subsection{AI Processing \& Quiz Generation}

\begin{itemize}[noitemsep]
    \item The extracted text, along with user-specified parameters (difficulty, type, question count), is sent to the Google Gemini API.
    \item Gemini processes the content and generates a structured JSON object containing the questions, answer options, and detailed explanations.
\end{itemize}

\subsection{Data Persistence \& Embedding Indexing}

\begin{itemize}[noitemsep]
    \item The generated quiz and its questions are saved to the MongoDB Atlas database.
    \item Concurrently, each question is passed to the \texttt{gemini-embedding-001} model to create a vector (numerical representation) of its semantic meaning.
    \item This vector, along with key metadata, is indexed using MongoDB Atlas Vector Search to facilitate rapid semantic retrieval.
\end{itemize}

\subsection{Retrieval \& Assessment}

\begin{itemize}[noitemsep]
    \item The user takes the quiz, and their responses are recorded in the \texttt{quiz\_histories} collection.
    \item When searching, the user's query is also converted to a vector, which is used to perform a cosine similarity search against the indexed question vectors to find highly relevant material.
\end{itemize}

\clearpage
\chapter{BACKGROUND}

\section{Existing System Analysis}

\subsection{Traditional Manual Quiz Platforms}

These platforms require educators to manually create each question, option, and explanation. Examples include Google Forms, Kahoot (manual mode), and Quizlet's traditional flashcard mode.

\textbf{Limitations:}
\begin{itemize}[noitemsep]
    \item Time-intensive content creation
    \item No automatic content extraction from documents
    \item Limited semantic search capabilities
    \item Requires significant manual effort for large question banks
\end{itemize}

\subsection{Semi-automated Quiz Generators}

Some existing tools attempt to automate quiz generation using basic algorithms or simple NLP techniques. However, these often produce low-quality questions that lack depth and pedagogical value.

\textbf{Limitations:}
\begin{itemize}[noitemsep]
    \item Poor question quality and relevance
    \item Lack of detailed explanations
    \item Limited to specific content formats
    \item No personalization based on learner needs
\end{itemize}

\subsection{Enterprise Learning Management Systems (LMS)}

Platforms like Moodle, Canvas, and Blackboard offer quiz modules but focus primarily on delivery rather than intelligent content generation.

\textbf{Limitations:}
\begin{itemize}[noitemsep]
    \item Expensive licensing fees
    \item Complex setup and maintenance
    \item Limited mobile experience
    \item No AI-powered generation or semantic search
\end{itemize}

\section{Supporting Literatures}

The design and development of QuizCraft are grounded in several key areas of academic and industry literature:

\subsection{Generative AI in Education}

"""

# Find Objectives section
obj_idx = content.find(r"\section{Objectives}")
if obj_idx != -1:
    # Find the next \end{enumerate} after Objectives
    end_enum_idx = content.find(r"\end{enumerate}", obj_idx)
    if end_enum_idx != -1:
        start_idx = end_enum_idx + len(r"\end{enumerate}")
        
        # Find end anchor
        end_anchor = r"The foundation of QuizCraft relies on the advancements"
        end_idx = content.find(end_anchor)
        
        if end_idx != -1:
            # Construct new content
            # We replace everything between start_idx and end_idx
            # But wait, end_idx is where "The foundation..." starts.
            # We want to insert BEFORE it.
            # And we want to keep "The foundation..."
            
            # Check if there is content between start_idx and end_idx that we are overwriting?
            # Currently, it contains "\n\n\begin{itemize}...\item Expensive..." (The corrupted part).
            # We want to overwrite that.
            
            new_content = content[:start_idx] + missing_block + content[end_idx:]
            
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(new_content)
            print("Successfully restored missing content.")
        else:
            print("Error: End anchor not found.")
    else:
        print("Error: Could not find end of enumerate after Objectives.")
else:
    print("Error: Objectives section not found.")
