# Lab 3 — Strings and File Handling (Q5–Q6)

This guide begins with the basic idea of a string and a text file. You will learn how to count repeated items and how to read student records from a file.

## What you will learn

- What strings and characters are.
- How to split a sentence into words.
- How dictionaries and Counter store frequencies.
- How to open, read and append to text files.
- How to validate data before calculating with it.

## Visual learning map

**Q5 — Frequency counting:** text is normalized, split into words, and counted.

```mermaid
flowchart LR
    A[Input sentence] --> B[Normalize text]
    B --> C[Split into words]
    C --> D[Count words with Counter]
    B --> E[Count non-whitespace characters]
    D --> F[Display frequencies]
    E --> F
```

**Q6 — File processing:** read student data, calculate results, and write a separate output file.

```mermaid
flowchart TD
    A[students input file] --> B[Open and read lines]
    B --> C[Split and validate fields]
    C --> D[Calculate total and grade]
    D --> E[Write results file]
    E --> F[Close files automatically]
```


---

## Q5 — Word and character frequency

### 1. Understand the problem

A **string** is text stored in a Python variable. For example, "Hello Python" is a string.

**Frequency** means the number of times something occurs.

For the text "cat dog cat":
- The word cat occurs 2 times.
- The word dog occurs 1 time.
- The character c occurs 2 times.

Word frequency and character frequency are different calculations: one counts complete words, while the other counts individual characters.

### 2. Understand the Python steps

1. input() reads a line typed by the user.
2. lower() converts letters to lowercase so "Cat" and "cat" are counted together.
3. split() separates text into words using whitespace.
4. strip(string.punctuation) removes punctuation from the beginning and end of each word.
5. Counter counts how often each word or character appears.
6. isspace() identifies spaces, tabs and newline characters; these are ignored in the character count.
7. sorted() makes the printed order predictable.

The program counts punctuation as characters, but strips surrounding punctuation when counting words.

### 3. Sample run

Input:
~~~text
Enter a text string: Cat, dog cat!
~~~

Output:
~~~text
Word Frequency:
cat : 2
dog : 1

Character Frequency:
'!' : 1
',' : 1
'a' : 2
'c' : 2
'd' : 1
'g' : 1
'o' : 1
't' : 2
~~~

### 4. Complexity

For a text containing L characters, counting takes **O(L)** expected time. The frequency dictionaries use space proportional to the number of distinct words and characters.

### 5. Common mistakes

- Forgetting lower(): "Cat" and "cat" would be treated as different words.
- Counting characters when the question asks for words, or vice versa.
- Forgetting that split() uses whitespace by default.
- Assuming punctuation is automatically removed by split(); it is not.

---

## Q6 — Read student marks from a file and write results

### 1. Understand the problem

Instead of typing each student's marks while the program runs, we keep the data in a text file. The program reads one line at a time, calculates total and average, assigns a grade, and writes the result into another file.

A sample input line looks like this:

~~~text
CS0016,Dolphy Sharma,97,88,92
~~~

The commas separate five fields: roll number, name and three subject marks.

### 2. Understand file handling

A file stores information even after a program closes.

- Open mode **r** means read an existing file.
- Open mode **w** means write from the beginning and replace existing content.
- Open mode **a** means append new content at the end without deleting earlier content.
- A with statement closes the file automatically when its block finishes.

This program uses pathlib to build file paths relative to the Python script itself. Therefore it can find students.txt even if you start the program from another folder.

### 3. Step-by-step algorithm

1. Check whether students.txt exists.
2. Open it for reading.
3. Read each line and split it at commas.
4. Check that there are exactly five fields.
5. Convert the three marks from text to integers.
6. Check that every mark is between 0 and 100.
7. Calculate total = mark1 + mark2 + mark3.
8. Calculate average = total / 3.
9. Select the grade using the given average bands.
10. Append the formatted result to results.txt.

### 4. Grade bands used

| Average | Grade |
|---:|---|
| 90 or above | A+ |
| 80 to below 90 | A |
| 70 to below 80 | B |
| 60 to below 70 | C |
| 50 to below 60 | D |
| Below 50 | F |

These are the grade bands implemented for this experiment; use the exact bands prescribed by your instructor if they differ.

### 5. Sample calculation

For marks 97, 88 and 92:

- Total = 97 + 88 + 92 = 277
- Average = 277 / 3 = 92.33
- Grade = A+

Sample output line:

~~~text
Roll No: CS0016, Name: Dolphy Sharma, Total: 277, Average: 92.33, Grade: A+
~~~

The repository's sample input file contains several student rows, so the program prints one result for each valid row.

### 6. Important file behaviour

- The program appends to results.txt. Running it again adds another copy of the results; it does not clear the old output.
- If an input row is malformed or contains a non-integer/out-of-range mark, that row is skipped with a message.
- The program does not silently treat invalid marks as zero.
- Keep students.txt beside the Python program in the Lab 3 folder.

### 7. Complexity

If there are n student rows and each row has a fixed number of fields, processing is **O(n)** time. The program stores the formatted results before appending them, using space proportional to the output size.

---

## Viva preparation — with answers

1. **What is a string?** A sequence of characters.
2. **What is frequency?** The number of times an item occurs.
3. **What does lower() do?** Converts alphabetic characters to lowercase.
4. **What does split() do?** Breaks a string into a list of smaller strings.
5. **What does strip() do?** Removes selected characters or whitespace from the beginning and end of a string.
6. **What is a dictionary?** A key-value data structure.
7. **What is Counter?** A dictionary-like tool from collections that counts occurrences.
8. **What does open(..., "r") mean?** Open a file for reading.
9. **Difference between w and a?** w replaces file content; a adds content at the end.
10. **Why use with open()?** It automatically closes the file after the block.
11. **What does int("45") do?** Converts the string "45" into integer 45.
12. **Why validate marks?** To avoid calculating results from malformed or impossible values.
13. **Why use pathlib?** It builds file paths in a clear, platform-independent way.

## How to run

From the repository root:

~~~bash
python "Lab 3/5-word-character-frequency.py"
python "Lab 3/6-student-marks-file.py"
~~~

Input and output files are stored beside the Q6 Python file. The input data file students.txt is already included.
