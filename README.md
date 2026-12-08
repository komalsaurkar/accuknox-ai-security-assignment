
# AccuKnox AI Security Assignment

## Assignment 1 – Python Programming and Database

This repository contains Python programming tasks completed as part of the AccuKnox AI Security Engineer assignment.

### Task 1: Books API and SQLite
- Fetches book information using the Open Library API.
- Stores book records in an SQLite database.
- Retrieves and displays saved records.

### Task 2: Student Scores and Data Visualization
- Creates a local REST API using Flask with sample student scores.
- Fetches student records using Python Requests.
- Calculates the average student score.
- Generates a performance bar chart using Matplotlib.

### Task 3: CSV to SQLite
- Reads user information from a CSV file.
- Inserts user records into an SQLite database.
- Retrieves and verifies the inserted records.

## Technologies Used
- Python
- Flask
- REST API
- Requests
- SQLite
- CSV
- Matplotlib

## How to Run

Install dependencies:

```bash
pip install requests flask matplotlib numpy
```

Run the student API in one terminal:

```bash
python student_scores_api.py
```

Run the student score program in another terminal:

```bash
python task2_student_scores.py
```

Run the CSV to SQLite program:

```bash
python task3_csv_to_sqlite.py
```

## Note
The student scores are sample data served through a locally hosted Flask API.
