# CS22005 — Python Programming Lab

> A structured collection of the Python Programming Laboratory experiments, organized in the original question order from the compiled 31-question experiment sheet.

The practicals were taught in smaller groups and later compiled into one document. This repository keeps that teaching-group structure while making the original question numbers explicit. Python experiments are kept as source files; Git/GitHub exercises are documented as practical workflows.

## Repository structure

```text
CS22005/
├── Lab 1/                         # Q1–Q2: Python fundamentals
├── Lab 2/                         # Q3–Q4: collections and student records
├── Lab 3/                         # Q5–Q6: strings and file handling
├── Lab 4/                         # Q7–Q8: OOP and NumPy student marks
├── Lab 5/                         # Q9–Q10: statistics and matrix operations
├── Lab 6/                         # Q11–Q12: matrix properties and eigenvalues
├── Lab 7/                         # Q13–Q14: differentiation, integration, curve fitting
├── Lab 8/                         # Q15: numerical optimization
├── Lab 9/                         # Q16–Q18: SQLite databases
├── Lab 10/                        # Q19–Q24: GUI, scraping, XML and Pandas
├── Lab 11/                        # Q25–Q28: data visualization
├── Lab 12/                        # Q29–Q31: Git and GitHub practicals
├── CTP Practice Session (11-11-26)/ # Separate CTP practice: Q1–Q6
├── requirements.txt
├── .gitignore
└── README.md
```

## Experiment index

| Teaching group | Original questions | Topics | Guide |
|---|---:|---|---|
| Lab 1 | 1–2 | Factorial, prime check, recursion, Fibonacci | [Lab 1](Lab%201/README.md) |
| Lab 2 | 3–4 | Student records, tuples, sets and course enrolments | [Lab 2](Lab%202/README.md) |
| Lab 3 | 5–6 | Word/character frequency and student marks file processing | [Lab 3](Lab%203/README.md) |
| Lab 4 | 7–8 | Library inheritance/polymorphism and NumPy marks analysis | [Lab 4](Lab%204/README.md) |
| Lab 5 | 9–10 | Statistics with/without NumPy and matrix operations with/without NumPy | [Lab 5](Lab%205/README.md) |
| Lab 6 | 11–12 | Determinant, inverse, rank, eigenvalues and eigenvectors | [Lab 6](Lab%206/README.md) |
| Lab 7 | 13–14 | Numerical differentiation, integration and polynomial curve fitting | [Lab 7](Lab%207/README.md) |
| Lab 8 | 15 | SciPy optimization | [Lab 8](Lab%208/README.md) |
| Lab 9 | 16–18 | Student/employee SQLite systems and salary reports | [Lab 9](Lab%209/README.md) |
| Lab 10 | 19–24 | Tkinter, web scraping, CSV, XML and Pandas | [Lab 10](Lab%2010/README.md) |
| Lab 11 | 25–28 | Matplotlib, Seaborn and Plotly | [Lab 11](Lab%2011/README.md) |
| Lab 12 | 29–31 | Git repository, clone/branch/merge, fork and pull request | [Lab 12](Lab%2012/README.md) |
| CTP Practice Session (11/11/26) | Q1–Q6 | Armstrong, palindromic primes, dictionaries, NumPy, SQLite and Matplotlib | [Practice guide](CTP%20Practice%20Session%20(11-11-26)/README.md) |

## Setup

- Python 3.10 or later is recommended.
- Standard-library modules used include `sqlite3`, `tkinter`, `csv` and `xml.etree.ElementTree`.
- Third-party packages are listed in `requirements.txt`.

Clone the repository:

```bash
git clone https://github.com/ayushverma9408/CS22005.git
cd CS22005
python -m pip install -r requirements.txt
```

Run an individual program from the repository root. For example:

```bash
python "Lab 1/1-prime-factorial.py"
python "Lab 2/3-student-record-management.py"
python "Lab 3/5-word-character-frequency.py"
python "Lab 4/8-student-marks.py"
python "Lab 5/9-statistics-numpy.py"
python "Lab 5/10-matrix-operations-numpy.py"
python "Lab 6/11-matrix-properties.py"
python "Lab 7/13-numerical-differentiation.py"
python "Lab 8/15-numerical-minimization.py"
python "Lab 9/16.py"
python "Lab 11/25.py"
```

See each lab README for the complete file list, concepts, dependencies, run commands and viva preparation.

## Notes and known requirements

- **Lab 3:** Question 6 reads `students.txt` and appends results to `results.txt` using paths relative to the Python file. It can be run from the repository root.
- **Lab 7:** Question 13's numerical differentiation program uses `scipy.differentiate.derivative`; the requirements file therefore specifies SciPy 1.15 or later.
- **Lab 9:** SQLite database files are created locally when the database programs run.
- **Lab 10:** web-scraping exercises require an internet connection and may be affected by changes to the target websites. Question 22 includes a sample `22.xml` input file in the Lab 10 folder.
- **Lab 10:** Tkinter requires a Python installation that includes the Tk GUI toolkit.
- **Lab 12:** the Git commands are practical examples. Replace placeholder repository URLs, branch names and file paths with those for the repository you are using.

## Repository conventions

1. Each Python experiment has its own source file.
2. Original question numbers are retained in filenames and lab indexes wherever practical.
3. Related experiments remain grouped as they were taught.
4. Supporting input files stay with the exercise that uses them.
5. Git/GitHub practicals are documented as workflows because their operations are performed through Git and GitHub, not by running a Python program.
6. Improvements should preserve the assignment's required behavior and clearly explain any assumptions.
7. The CTP Practice Session dated 11/11/26 is kept in its own folder after the regular labs; its Q1–Q6 numbering is independent and does not create a Lab 13.

## Learning approach

Use each lab README as a compact study guide alongside the program. Understand the problem, trace the logic, run it with sample input, and prepare the listed viva questions.
