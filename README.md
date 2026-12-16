# CS22005 — Python Programming Lab

> A structured collection of Python laboratory exercises, covering programming fundamentals, data structures, file handling, object-oriented programming, numerical computing, databases, web data, and visualization.

The original lab folders, question numbers and source programs are preserved. Each lab now has its own guide explaining its programs, concepts, dependencies, execution commands, complexity notes where useful, and viva preparation.

## Repository structure

```text
CS22005/
├── Lab 1/
│   ├── 1-prime-factorial.py
│   ├── 2-fibonacci.py
│   └── README.md
├── Lab 2/
│   ├── q1-l2.py
│   ├── q2-l2.py
│   └── README.md
├── Lab 3/
│   ├── q1-student-data.py
│   ├── q2-freq-str.py
│   ├── students.txt
│   ├── results.txt
│   └── README.md
├── Lab 4/
│   ├── 1-library.py
│   ├── 2-numpyA.py
│   ├── 2-numpyB.py
│   └── README.md
├── Lab 5/
│   ├── examdata.py       # empty placeholder
│   ├── statsA.py         # empty placeholder
│   ├── statsB.py
│   └── README.md
├── Lab 6/
│   ├── det_inv_adj.py
│   ├── eigen_val_vec.py
│   └── README.md
├── Lab 7/
│   ├── curve_fitting.py
│   ├── diff.py
│   ├── integral.py
│   └── README.md
├── Lab 8/
│   ├── minimize.py
│   └── README.md
├── Lab 9/
│   ├── 16.py
│   ├── 17.py
│   ├── 18.py
│   └── README.md
├── Lab 10/
│   ├── 19.py
│   ├── 20.py
│   ├── 21.py
│   ├── 22.py
│   ├── 23.py
│   ├── 24.py
│   └── README.md
├── Lab 11/
│   ├── 25.py
│   ├── 26.py
│   ├── 27.py
│   ├── 28.py
│   └── README.md
├── .gitignore
├── requirements.txt
└── README.md
```

> The tree above highlights the main source and documentation files. Some exercises generate output files or local SQLite databases when run.

## Lab index

| Lab | Questions / files | Topics |
|---|---|---|
| [Lab 1](Lab%201/README.md) | 1–2 | Functions, factorial, prime checking, recursion, Fibonacci |
| [Lab 2](Lab%202/README.md) | 1–2 | Tuples, sets, lists, dictionaries, student record management |
| [Lab 3](Lab%203/README.md) | 1–2 | Text files, student marks, grading, word and character frequency |
| [Lab 4](Lab%204/README.md) | 1–2 | OOP, inheritance, method overriding, NumPy arrays |
| [Lab 5](Lab%205/README.md) | A–B | Descriptive statistics: mean, median, standard deviation |
| [Lab 6](Lab%206/README.md) | — | Determinant, inverse, adjoint, eigenvalues and eigenvectors |
| [Lab 7](Lab%207/README.md) | — | Polynomial curve fitting, differentiation, integration |
| [Lab 8](Lab%208/README.md) | — | Numerical minimization with SciPy |
| [Lab 9](Lab%209/README.md) | 16–18 | SQLite, SQL queries, student and employee databases |
| [Lab 10](Lab%2010/README.md) | 19–24 | Tkinter, web scraping, CSV, XML, Pandas data cleaning |
| [Lab 11](Lab%2011/README.md) | 25–28 | Matplotlib, Seaborn, Plotly, data visualization |

## Requirements and setup

- Python 3.10 or later is recommended.
- The standard-library modules used include `sqlite3`, `tkinter`, `csv` and `xml.etree.ElementTree`.
- Third-party libraries are listed in `requirements.txt`.

Clone the repository:

```bash
git clone https://github.com/ayushverma9408/CS22005.git
cd CS22005
```

Install the third-party dependencies:

```bash
python -m pip install -r requirements.txt
```

Run an individual exercise from the repository root. For example:

```bash
python "Lab 1/1-prime-factorial.py"
python "Lab 4/1-library.py"
python "Lab 9/16.py"
python "Lab 11/25.py"
```

Some programs read or write files using relative paths. Check the relevant lab README and make sure the required input file is in the working directory.

## Notes before running

- **Lab 3:** Question 1 reads `students.txt` and appends results to `results.txt`. Repeated runs append additional output.
- **Lab 5:** `examdata.py` and `statsA.py` are empty placeholders in the current repository. They have been retained until their original question statements or intended contents are available.
- **Lab 7:** `diff.py` uses `scipy.misc.derivative`, which is unavailable in recent SciPy versions. It may need an updated implementation to run with a current SciPy installation.
- **Lab 9:** SQLite database files are created locally when the database programs run.
- **Lab 10:** The web-scraping programs need an internet connection and depend on the structure and availability of the target websites. Question 22 expects an XML input file named `22.xml`; make sure that file is available in the program's working directory.
- **Lab 10:** Tkinter requires a Python installation that includes the Tk GUI toolkit.

## Repository conventions

1. Keep each assignment question in its own source file.
2. Preserve the original lab and question numbering.
3. Keep supporting input files with the exercise that uses them.
4. Document third-party dependencies and special run instructions.
5. Keep generated databases, caches, virtual environments and editor files out of version control.
6. Improve code without silently changing the assignment's required behavior.

## .gitignore

Python bytecode, cache folders, virtual environments and common editor/OS files are excluded through `.gitignore`.

## Learning approach

Each lab README is intended to act as a compact study guide. Use it alongside the source code to understand the problem, trace the logic, run the program, and prepare for laboratory viva questions.
