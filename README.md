# Python Functions and Lists Assessment

## Overview

This project contains two separate Python programs demonstrating functions, string handling, input validation, and list operations.

## Programs

### 1. Student Result Card Generator (`result_card_generator.py`)

Collects one student's name, digit-only roll number, and marks in five subjects. It validates marks from 0 to 100, formats the student's name, calculates the total and percentage, assigns a grade, and prints a formatted result card. If any subject mark is below 40, the overall grade and status are `Fail`, regardless of the percentage.

### 2. Class Marks Analyzer (`class_marks_analyzer.py`)

Collects the names and marks of all students in a class in two parallel lists. It validates each mark and reports the class average, highest and lowest marks (including all students tied at either value), pass and fail counts, students above the average, and marks sorted from highest to lowest.

## Python concepts used

- Defining and calling functions with `def`
- Parameters and `return` values
- Strings and string methods: `strip()`, `title()`, and `isdigit()`
- Input validation with `while`, `try`, and `except`
- Lists, `append()`, loops, and list comprehensions
- Built-in functions: `len()`, `sum()`, `max()`, `min()`, and `sorted()`
- F-strings and formatted numeric output
- Conditional statements and `all()`

## Project structure

```text
python-functions-lists-assessment/
├── result_card_generator.py
├── class_marks_analyzer.py
└── README.md
```

## Requirements

- Python 3.8 or newer
- No third-party packages are required.

## How to run

Open a terminal in the project folder and run each program separately:

```bash
python result_card_generator.py
```

```bash
python class_marks_analyzer.py
```

On some systems, use `python3` instead of `python`.

## Sample input and output

### Result Card Generator

**Sample input** (enter each value when prompted):

```text
Ayesha Khan
1025
85
92
78
88
81
```

**Sample output** (layout):

```text
==========================================
             STUDENT RESULT
==========================================
Name       : Ayesha Khan
Roll Number: 1025
------------------------------------------
English        :  85/100
Mathematics    :  92/100
Science        :  78/100
Computer       :  88/100
Urdu           :  81/100
------------------------------------------
Total      : 424/500
Percentage : 84.80%
Grade      : A
Status     : Pass
==========================================
```

### Class Marks Analyzer

**Sample input**:

```text
3
Ali
70
Sara
90
Hamza
40
```

**Sample output** (layout):

```text
CLASS MARKS REPORT
Number of students : 3
Class average      : 66.67
Highest mark       : 90 (Sara)
Lowest mark        : 40 (Hamza)
Students passed    : 2
Students failed    : 1

Students scoring above the class average:
- Ali
- Sara

Marks (highest to lowest):
90, 70, 40
```

## Unit Cases & Test Cases with Test Results

The following cases describe the expected behavior. Run the programs and enter the listed values to verify them.

| Test ID | Program | Test input / condition | Expected result |
|---|---|---|---|
| RC-01 | Result card | Marks `90, 80, 70, 60, 50` | Total 350, percentage 70.00%, grade B, Pass |
| RC-02 | Result card | Marks `100, 100, 100, 100, 100` | Percentage 100.00%, grade A+, Pass |
| RC-03 | Result card | Marks `100, 100, 100, 100, 39` | Grade Fail and status Fail despite high percentage |
| RC-04 | Result card | Enter `-1`, `101`, or text for a subject mark | Input is rejected and requested again |
| RC-05 | Result card | Enter `12A` as roll number | Roll number is rejected and requested again |
| CA-01 | Analyzer | Three students with marks `70, 90, 40` | Average 66.67; highest 90; lowest 40; 2 pass and 1 fail |
| CA-02 | Analyzer | Marks `50, 50, 50` | Average 50.00; all 3 pass; no student is above average |
| CA-03 | Analyzer | Marks `0, 100` | Average 50.00; sorted marks `100, 0`; 1 pass and 1 fail |
| CA-04 | Analyzer | Enter `-5`, `101`, or text for a mark | Input is rejected and requested again |
| CA-05 | Analyzer | Enter `0` for class size | Class size is rejected and requested again |

### Test result

- **Expected behavior:** The programs should satisfy the results described above.
- **Execution record:** Fill in the actual run date and outcome after testing on your computer or school lab machine.

| Test run date | Python version | Tests passed | Tests failed | Overall result |
|---|---|---:|---:|---|
| 2026-12-11 | 3.13.5 | 3 smoke tests | 0 | Passed (3 smoke tests) |

## Author Details

Replace the placeholders below with your own GitHub and contact details before submission.

- **Git UserName:** `YOUR_GITHUB_USERNAME`
- **Email:** `YOUR_EMAIL_ADDRESS`

## Submission checklist

- [ ] Push this folder to a GitHub repository named `python-functions-lists-assessment`.
- [ ] Confirm that both `.py` files and this `README.md` are in the repository root.
- [ ] Replace the author-detail placeholders.
- [ ] Run both programs and complete the test execution record.
- [ ] Submit the GitHub repository URL and the three requested files on the LMS.
