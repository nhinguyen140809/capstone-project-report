# LaTeX forms for requirements

Copy a form and replace the library system with the real content. Identifiers are created with
`\defid` and cited with `\ref`, never typed. Table captions go above the table.

## Contents

- [Stakeholders and needs](#stakeholders-and-needs)
- [Functional requirements](#functional-requirements)
- [Non-functional requirements](#non-functional-requirements)
- [Use case specification](#use-case-specification)
- [Use case list](#use-case-list)
- [Traceability](#traceability)

## Stakeholders and needs

```latex
\subsection{Stakeholders and Their Needs}
\paragraph{Librarian.} A staff member who lends books and keeps the catalog correct. Their
needs are:
\begin{itemize}
    \item to find the loan record of a reader while the reader waits;
    \item to correct the catalog without help from the operator.
\end{itemize}
```

## Functional requirements

```latex
\begingroup\setstretch{1.15}
\begin{longtable}{|p{0.09\linewidth}|p{0.15\linewidth}|p{0.40\linewidth}|p{0.09\linewidth}|p{0.11\linewidth}|}
    \caption{Functional requirements.}
    \label{tab:fr} \\
    \hline
    \textbf{ID} & \textbf{Group} & \textbf{Requirement} & \textbf{Prio.} & \textbf{Status} \\
    \hline
    \endfirsthead
    \hline
    \textbf{ID} & \textbf{Group} & \textbf{Requirement} & \textbf{Prio.} & \textbf{Status} \\
    \hline
    \endhead
    \defid{fr}{import} & Catalog & A librarian can import books from a CSV or XLSX file. & Must & Planned \\ \hline
\end{longtable}
\endgroup
```

## Non-functional requirements

```latex
\begingroup\setstretch{1.15}\small
\begin{longtable}{|p{0.09\linewidth}|p{0.16\linewidth}|p{0.34\linewidth}|p{0.15\linewidth}|p{0.11\linewidth}|}
    \caption{Non-functional requirements.}
    \label{tab:nfr} \\
    \hline
    \textbf{ID} & \textbf{Category} & \textbf{Requirement} & \textbf{Verification} & \textbf{Status} \\
    \hline
    \endfirsthead
    \hline
    \textbf{ID} & \textbf{Category} & \textbf{Requirement} & \textbf{Verification} & \textbf{Status} \\
    \hline
    \endhead
    \defid{nfr}{search-time} & Performance & A search shows its first page of results within 2 s in 95\% of requests with 50 users at the same time. & Test & Planned \\ \hline
\end{longtable}
\endgroup
```

## Use case specification

`styles/preamble/macros/usecase-table.tex` defines the `usecase` environment. Its first argument is the name, its
second the key: the table is labeled `tab:<key>`. If the branch has no such file, say so
instead of inventing another environment.

```latex
\begin{usecase}{Import books}{uc-import}
    \addrow{Use-case ID}{\defid{uc}{import}}
    \addrow{Actor}{Librarian}
    \addrow{Description}{The librarian adds many books to the catalog from one file.}
    \addrow{Related requirements}{\ref{fr:import}}
    \addrow{Preconditions}{The librarian is logged in.}
    \addrow{Trigger}{The librarian chooses a file to import.}
    \addmulrow{Normal flow}{
        \item The librarian uploads the file.
        \item The system checks every row and shows the number of valid and invalid rows.
        \item The librarian confirms, and the system adds the valid rows to the catalog.
    }
    \addmulrow{Alternative flows}{
        \item[3a.] The librarian corrects the file and uploads it again.
    }
    \addmulrow{Exception flows}{
        \item[2e.] The file is neither CSV nor XLSX: the system rejects it and names both types.
    }
    \addrow{Postconditions}{The confirmed books are in the catalog.}
\end{usecase}
```

## Use case list

```latex
\begin{table}[H]
    \centering
    \caption{Main use cases.}
    \label{tab:uc-list}
    \begin{tabularx}{\linewidth}{|l|X|l|l|l|}
        \hline
        \textbf{ID} & \textbf{Use case} & \textbf{Actor} & \textbf{Requirements} & \textbf{Spec.} \\
        \hline
        \ref{uc:import} & Import books & Librarian & \ref{fr:import} & Table~\ref{tab:uc-import} \\
        \hline
    \end{tabularx}
\end{table}
```

## Traceability

```latex
\begingroup\setstretch{1.15}
\begin{longtable}{|p{0.12\linewidth}|p{0.15\linewidth}|p{0.55\linewidth}|}
    \caption{Traceability from the functional requirements to the use cases and design elements.}
    \label{tab:trace} \\
    \hline
    \textbf{FR} & \textbf{Use cases} & \textbf{Design elements} \\
    \hline
    \endfirsthead
    \hline
    \textbf{FR} & \textbf{Use cases} & \textbf{Design elements} \\
    \hline
    \endhead
    \ref{fr:import} & \ref{uc:import} & Table~\ref{tab:nfr} \\ \hline
\end{longtable}
\endgroup
```
