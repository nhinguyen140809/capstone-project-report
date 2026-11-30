# LaTeX forms for the design

Copy a form and replace the library system with the real content. The examples assume a
requirement `fr:remind` (members are reminded of due books) and `nfr:save-time` (saving a loan
takes a limited time). Cite identifiers with `\ref`. Table captions go above the table.

## Contents

- [One decision in its own passage](#one-decision-in-its-own-passage)
- [Many options with benefits and costs](#many-options-with-benefits-and-costs)
- [Table of smaller decisions](#table-of-smaller-decisions)
- [Modules](#modules)
- [Traceability of functional requirements](#traceability-of-functional-requirements)
- [Realization of non-functional requirements](#realization-of-non-functional-requirements)

## One decision in its own passage

```latex
\subsection{When Reminders Are Sent}
\label{sec:sd-reminders}

A member is reminded before a book is due (\ref{fr:remind}), so the system has to decide when
it sends the message. The choice must keep saving a loan fast (\ref{nfr:save-time}) and send
each reminder on its day. Table~\ref{tab:sd-reminder-options} compares the two options that the
team considered.

\begin{table}[H]
    \centering
    \caption{Options for sending loan reminders.}
    \label{tab:sd-reminder-options}
    \begin{tabularx}{\linewidth}{|p{0.30\linewidth}|X|X|}
        \hline
        \textbf{Criterion} & \textbf{While the loan is saved} & \textbf{Daily job (chosen)} \\
        \hline
        Saving a loan stays fast & No: it waits for the mail server & Yes \\ \hline
        A reminder arrives on its day & No: the day is not yet reached & Yes, once the job runs \\ \hline
    \end{tabularx}
\end{table}

The team chose the daily job because only it can send a message on a later day without slowing
the librarian down. In exchange, a job that fails delays every reminder of that day, so each run
is recorded and a missed run is repeated at the next start. The prototype does not send
reminders yet.
```

## Many options with benefits and costs

Use one row for each option when there are many options or the criteria differ in kind. The
chosen row has a cost like the others.

```latex
\begin{table}[H]
    \centering
    \caption{Ways of identifying a book.}
    \label{tab:sd-book-id-options}
    \begin{tabularx}{\linewidth}{|p{0.22\linewidth}|X|X|}
        \hline
        \textbf{Option} & \textbf{Benefits} & \textbf{Costs or risks} \\
        \hline
        ISBN & Printed on most books & Two copies share it; old books have none \\ \hline
        Own number (chosen) & Names one copy & A label has to be printed for each copy \\ \hline
    \end{tabularx}
\end{table}
```

## Table of smaller decisions

```latex
\begingroup\setstretch{1.15}\small
\begin{longtable}{|p{0.20\linewidth}|p{0.19\linewidth}|p{0.25\linewidth}|p{0.21\linewidth}|}
    \caption{Further design decisions.}
    \label{tab:sd-decisions} \\
    \hline
    \textbf{Question and drivers} & \textbf{Options} & \textbf{Decision and reason} & \textbf{Trade-off} \\
    \hline
    \endfirsthead
    \hline
    \textbf{Question and drivers} & \textbf{Options} & \textbf{Decision and reason} & \textbf{Trade-off} \\
    \hline
    \endhead
    How are books searched? (\ref{fr:search}) & Database search; separate search server & Database search, because the catalog is small and no further service has to run & Misspelled words are not found \\ \hline
\end{longtable}
\endgroup
```

## Modules

```latex
\begingroup\setstretch{1.15}
\begin{longtable}{|p{0.22\linewidth}|p{0.50\linewidth}|p{0.18\linewidth}|}
    \caption{Modules and their responsibilities.}
    \label{tab:sd-modules} \\
    \hline
    \textbf{Module} & \textbf{Responsibility} & \textbf{Requirements} \\
    \hline
    \endfirsthead
    \hline
    \textbf{Module} & \textbf{Responsibility} & \textbf{Requirements} \\
    \hline
    \endhead
    Loans & Records loans and returns and decides when a book is overdue & \ref{fr:lend}, \ref{fr:remind} \\ \hline
\end{longtable}
\endgroup
```

## Traceability of functional requirements

```latex
\begingroup\setstretch{1.15}
\begin{longtable}{|p{0.11\linewidth}|p{0.13\linewidth}|p{0.22\linewidth}|p{0.40\linewidth}|}
    \caption{From the functional requirements to the design.}
    \label{tab:sd-trace} \\
    \hline
    \textbf{FR} & \textbf{Use cases} & \textbf{Modules} & \textbf{Design elements} \\
    \hline
    \endfirsthead
    \hline
    \textbf{FR} & \textbf{Use cases} & \textbf{Modules} & \textbf{Design elements} \\
    \hline
    \endhead
    \ref{fr:remind} & \ref{uc:lend} & Loans & Section~\ref{sec:sd-reminders} \\ \hline
\end{longtable}
\endgroup
```

## Realization of non-functional requirements

```latex
\begingroup\setstretch{1.15}
\begin{longtable}{|p{0.13\linewidth}|p{0.47\linewidth}|p{0.30\linewidth}|}
    \caption{Realization of the non-functional requirements.}
    \label{tab:sd-nfr} \\
    \hline
    \textbf{NFR} & \textbf{Realized by} & \textbf{Verified by} \\
    \hline
    \endfirsthead
    \hline
    \textbf{NFR} & \textbf{Realized by} & \textbf{Verified by} \\
    \hline
    \endhead
    \ref{nfr:save-time} & Reminders are sent by a daily job (Section~\ref{sec:sd-reminders}) & Load test of saving a loan \\ \hline
\end{longtable}
\endgroup
```
