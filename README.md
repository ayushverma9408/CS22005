# CS22005 — Python Programming Lab

> Python laboratory exercises, from programming fundamentals to numerical and scientific computing.

Programs are grouped by lab sheet. The original numbering is retained so each file can be matched with its corresponding coursework question.

## Repository layout

```text
CS22005/
├── Lab 1/       # Number problems and sequences
├── Lab 2/       # Basic Python exercises
├── Lab 3/       # Student data and string-frequency exercises
├── Lab 4/       # Library exercise and NumPy arrays
├── Lab 5/       # Exam data and statistics
├── Lab 6/       # Matrix operations and eigenvalues
├── Lab 7/       # Curve fitting, differentiation and integration
├── Lab 8/       # Numerical minimization
├── Lab 9/       # Exercises 16–18
├── Lab 10/      # Exercises 19–24
├── Lab 11/      # Exercises 25–28
├── .gitignore
└── README.md
```

## Topics covered

| Labs | Topics |
|---|---|
| 1–2 | Python fundamentals, number problems, sequences, functions and validation |
| 3–4 | Strings, files, student data, frequency counting, libraries and NumPy |
| 5 | Exam data and descriptive statistics |
| 6 | Determinants, inverse, adjoint, eigenvalues and eigenvectors |
| 7 | Curve fitting, differentiation and integration |
| 8 | Numerical minimization |
| 9–11 | Further coursework exercises (questions 16–28) |

## Setup

Python 3 is required. Clone the repository and run an exercise from the root directory:

```bash
python "Lab 1/1-prime-factorial.py"
```

Install NumPy for exercises that require it:

```bash
python -m pip install numpy
```

If an exercise uses another third-party package, install that dependency before running it.

## Repository conventions

- Keep each question in a separate `.py` file.
- Preserve the original lab/question numbering.
- Use descriptive filenames when the question has a clear topic.
- Keep input data beside the exercise that uses it.
- Do not commit virtual environments, `__pycache__`, `.pyc` files or editor-specific folders.
- Mention any non-standard dependency in the relevant lab notes.

## Coursework completeness note

A few tracked files are currently empty placeholders: `Lab 5/examdata.py` and `Lab 5/statsA.py`. They are listed here for visibility and should be completed or removed when their intended status is confirmed.

## Language and tools

- **Language:** Python 3
- **Libraries:** NumPy (and other packages where required)
