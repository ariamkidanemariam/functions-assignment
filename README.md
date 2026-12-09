# Student Report Generator

A simple Python program that collects student marks, calculates the average, assigns a letter grade, and generates a student report.

## Features

- Collects the student's name.
- Accepts marks for Backend, Frontend, and Design.
- Calculates the average across the three subjects.
- Assigns a letter grade based on the average.
- Generates a report containing the student's marks, average, and grade.

## Project Structure

```text
functions-assignment/
└── report_generator.py
```

## How It Works

The program is organised around three functions:

| Function | Description |
|---|---|
| `average()` | Calculates the average of the three subject marks. |
| `grade_range()` | Assigns a letter grade based on the calculated average. |
| `student_report()` | Creates a dictionary containing the student's information and results. |

The main script collects user input, calls the functions, and prints the generated report.

## Grading Scale

| Average | Grade |
|---|---|
| 80–100 | A |
| 70–79 | B |
| 60–69 | C |
| 50–59 | D |
| Below 50 | F |

## Requirements

- Python 3

No external libraries are required.

## Getting Started

Clone the repository:

```bash
git clone https://github.com/ariamkidanemariam/functions-assignment.git
```

Navigate into the project directory:

```bash
cd functions-assignment
```

Run the program:

```bash
python3 report_generator.py
```

Enter the student's name and marks when prompted.

## Example

```text
Enter student name: Alex
Enter Backend marks: 85
Enter Frontend marks: 78
Enter Design marks: 90

{'Name': 'Alex', 'Backend': 85, 'Frontend': 78, 'Design': 90,
 'Average': 84.33333333333333, 'Grade': 'A'}
```

## Possible Improvements

- Validate user input and ensure marks are within the accepted range.
- Handle empty names and invalid entries.
- Improve grade boundaries to handle decimal averages correctly.
- Add unit tests for the calculation and grading functions.
- Separate application logic from user input and output.

## Technologies

- Python 3

## Learning Objectives

This project explores Python functions, conditional statements, arithmetic operations, user input, and basic data organisation.
