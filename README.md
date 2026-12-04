# AI Interview Assignment - Satyajit Priyadarshi

M.Tech CSE, IIIT Hyderabad

The full answers for all three assignments are in **[Satyajit_Priyadarshi_Assignment.pdf](Satyajit_Priyadarshi_Assignment.pdf)** (Word version: [Satyajit_Priyadarshi_Assignment.docx](Satyajit_Priyadarshi_Assignment.docx)).

## What is in this repo

| Folder / file | What it is |
|---|---|
| `Satyajit_Priyadarshi_Assignment.pdf` | All answers (Assignment 1, 2 and 3) |
| `code/task1_books_api.py` | Task 1: fetch books from Open Library API, save in SQLite, print them |
| `code/task2_scores_chart.py` | Task 2: fetch student scores from an API, find average, make bar chart |
| `code/task3_csv_to_sqlite.py` | Task 3: read users from CSV and insert into SQLite |
| `code/users.csv` | Sample CSV for Task 3 (has some wrong rows on purpose) |
| `code/scores_chart.png` | Chart made by Task 2 |
| `code/books.db`, `code/users.db` | SQLite databases made by Task 1 and Task 3 |
| `figures/` | Chatbot architecture figure (Assignment 2) and the script that draws it |

## Assignment 1

1. **API data to SQLite:** `code/task1_books_api.py`
2. **Scores average and bar chart:** `code/task2_scores_chart.py`
3. **CSV to SQLite:** `code/task3_csv_to_sqlite.py`
4. **Most complex Python code I have written:** [tool_agent.py](https://github.com/SATYAJIT2747/negotiate-then-solve-agentic/blob/main/agentic/src/agents/tool_agent.py) and [solver.py](https://github.com/SATYAJIT2747/negotiate-then-solve-agentic/blob/main/agentic/src/core/solver.py)
5. **Most complex database code I have written:** [pipeline/store.py](https://github.com/SATYAJIT2747/negotiate-then-solve-agentic/blob/main/agentic/src/pipeline/store.py) and [nts/state/store.py](https://github.com/SATYAJIT2747/negotiate-then-solve-agentic/blob/main/agentic/src/nts/state/store.py)

## Assignment 2

Self rating, LLM chatbot architecture and vector databases are answered in the PDF.

## Assignment 3

Project I am proud of: **Negotiate, Then Solve** - https://github.com/SATYAJIT2747/negotiate-then-solve-agentic

Why it is hard is explained in the PDF.

## How to run

```bash
pip install -r requirements.txt
cd code
python task1_books_api.py      # needs internet
python task2_scores_chart.py   # saves scores_chart.png
python task3_csv_to_sqlite.py
```
