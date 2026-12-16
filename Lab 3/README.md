# Lab 3 — Strings and File Handling

This teaching group contains Questions 5 and 6 from the compiled experiment sheet.

## Programs and data files

| Question | File | Purpose |
|---|---|---|
| 5 | `5-word-character-frequency.py` | Count word and character frequencies in a text string |
| 6 | `6-student-marks-file.py` | Read student marks, calculate total/average/grade and write results |
| 6 input | `students.txt` | Student records used by Question 6 |
| 6 output | `results.txt` | Output file appended by Question 6 |

## How to run

Question 5 can be run from the repository root:

```bash
python "Lab 3/5-word-character-frequency.py"
```

Question 6 opens `students.txt` and `results.txt` relative to the current working directory. Run it from inside the Lab 3 folder:

```bash
cd "Lab 3"
python 6-student-marks-file.py
```

## Concepts to understand

- `lower()` makes word and character counting case-insensitive.
- `split()` separates a string into words using whitespace.
- A dictionary stores each word or character alongside its frequency.
- File modes: `r` for reading and `a` for appending.
- `strip()` removes surrounding whitespace; `split(",")` separates comma-delimited fields.
- The grade in Question 6 is selected using the average-mark ranges in the program.

## Complexity notes

- Frequency counting takes O(L) expected time for a string of length L.
- Processing n student records takes O(n) time when each record contains a fixed number of fields.

## Important notes

- The input file must contain comma-separated fields in this order: roll number, name and three subject marks.
- Question 6 appends to `results.txt`; a new run adds output after previous results.
- Invalid records with a field count other than five are skipped. Marks are expected to be integers.
- Character counting ignores whitespace; word counting uses whitespace splitting.

## Viva preparation

1. What is the difference between word and character frequency?
2. Why is a dictionary suitable for frequency counting?
3. What is the difference between `r`, `w` and `a` file modes?
4. What is the purpose of `strip()` and `split()`?
5. What happens when a file is opened in append mode?
