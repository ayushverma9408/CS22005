# Lab 10 — GUI, Web Scraping, XML and Data Cleaning

This lab contains Questions 19–24. It introduces desktop interfaces, HTTP requests, HTML parsing, CSV files, XML documents and tabular data cleaning.

## Program index

| Question | File(s) | Main concept |
|---|---|---|
| 19 | [19.py](19.py) | Tkinter GUI connected to an SQLite library database |
| 20 | [20.py](20.py) | Extract news headlines and links from a web page |
| 21 | [21.py](21.py) | Scrape book details and save them in a CSV file |
| 22 | [22.py](22.py), [22.xml](22.xml) | Read student records from XML |
| 23 | [23.py](23.py) | Create, update and write student records as XML |
| 24 | [24.py](24.py) | Clean missing and duplicate values using Pandas |

---

## 1. Setup and execution

### Install external libraries

Run this once in a terminal:

```bash
python -m pip install requests beautifulsoup4 pandas
```

The following modules are included with normal Python installations:

- `tkinter`: GUI toolkit (some Linux installations require a separate OS package).
- `sqlite3`: SQLite database interface.
- `csv`: CSV file reading and writing.
- `xml.etree.ElementTree`: XML parsing and generation.
- `pathlib`: file and folder paths.

### Run the programs

From the repository root:

```bash
python "Lab 10/19.py"
python "Lab 10/20.py"
python "Lab 10/21.py"
python "Lab 10/22.py"
python "Lab 10/23.py"
python "Lab 10/24.py"
```

Q19 opens a desktop window. Q20 and Q21 need an internet connection. Q22 reads the supplied `22.xml` file. Q23 creates `students_updated.xml`, and Q24 creates `cleaned_data.csv`. Generated files are placed beside their Python scripts.

---

## Visual learning map

Lab 10 combines several independent workflows. Follow the path for the question you are studying.

```mermaid
flowchart TD
    A[Q19: Tkinter window] --> B[User clicks button]
    B --> C[Python callback]
    C --> D[(SQLite database)]
    E[Q20-Q21: Website URL] --> F[Requests downloads HTML]
    F --> G[BeautifulSoup parses HTML]
    G --> H[Extract headlines or book details]
    H --> I[Display results or save CSV]
    J[Q22: Existing XML] --> K[ElementTree parses]
    K --> L[Read student elements]
    M[Q23: Python data] --> N[ElementTree builds XML]
    N --> O[Write XML file]
    P[Q24: Raw table] --> Q[Pandas DataFrame]
    Q --> R[Fill missing values]
    R --> S[Remove duplicates]
    S --> T[Cleaned dataset]
```


## Q19 — Library Management System using Tkinter and SQLite

### What are Tkinter and GUI?

A **GUI (Graphical User Interface)** allows a person to interact with a program using windows, buttons, labels and text boxes. Tkinter is Python's standard GUI toolkit.

| Tkinter component | Purpose in this program |
|---|---|
| `Tk()` | Creates the main window |
| `Label` | Displays text such as “Book ID” |
| `Entry` | Accepts the user's input |
| `Button` | Runs a function when clicked |
| `Text` | Displays multiple lines of book records |
| `mainloop()` | Waits for and processes GUI events |

A button's `command=add_book` connects the button to a **callback function**. Notice that we write `add_book`, not `add_book()`: Tkinter must receive the function to call later.

### What is SQLite?

SQLite is a lightweight relational database. It stores data in tables and keeps the data after the Python program closes.

The `books` table has four columns:

| Column | Meaning |
|---|---|
| `bid` | Book ID; primary key |
| `title` | Book title |
| `author` | Author name |
| `status` | Available or Issued |

A **primary key** uniquely identifies a row. Therefore, two books cannot have the same `bid`.

### Program flow

1. Connect to `library.db` and create the table if it does not exist.
2. Create the Tkinter window and input controls.
3. When Add Book is clicked, validate the ID/title/author and execute an SQL `INSERT`.
4. Issue and Return buttons execute conditional SQL `UPDATE` statements.
5. Search uses `SELECT` to find one book; Show All uses `SELECT` to retrieve every book.
6. `commit()` saves database changes.
7. The window-close handler closes the database connection.

The question mark placeholders in SQL, for example `WHERE bid = ?`, are **parameterized queries**. They keep user input separate from SQL command text and help prevent SQL injection.

### Example interaction

Suppose you enter:

- Book ID: `101`
- Book Title: `Python Basics`
- Author: `A. Sharma`

After clicking Add Book, the database stores the row with status `Available`. Clicking Issue Book for ID 101 changes the status to `Issued`. Clicking Return Book changes it back to `Available`.

### Important concepts

- `execute()`: runs an SQL statement.
- `fetchone()`: retrieves one matching row.
- `fetchall()`: retrieves all matching rows.
- `rowcount`: reports how many rows an UPDATE or DELETE affected.
- `commit()`: saves a transaction.
- `IntegrityError`: commonly occurs when a primary-key value is duplicated.

**Common mistakes:** forgetting to commit, using string concatenation to build SQL, assuming an ID exists, or not closing the database connection.

---

## Q20 — Extract news headlines using Requests and BeautifulSoup

### Understand the two libraries

- **Requests** sends HTTP requests and receives responses from web servers.
- **BeautifulSoup** parses HTML so Python can search for tags and extract their text or attributes.

### Step-by-step flow

1. Store the web page address in `url`.
2. `requests.get()` sends an HTTP GET request.
3. `timeout=15` prevents the program from waiting indefinitely.
4. `raise_for_status()` raises an error for unsuccessful HTTP status codes.
5. `BeautifulSoup(response.text, "html.parser")` converts the HTML text into a searchable structure.
6. `find_all(["h1", "h2", "h3"])` finds heading tags.
7. `get_text(" ", strip=True)` extracts readable heading text.
8. `find("a", href=True)` looks for a link inside the heading.
9. `urljoin()` converts relative links into complete URLs.

### Relative URL vs absolute URL

A relative link such as `/news/example` needs the website's base address. An absolute URL already contains the full address, such as `https://example.com/news/example`.

The program uses `urljoin()` to handle both cases.

### Why might the output change?

News websites frequently redesign their HTML. Some headlines may not be inside the heading tags selected by the program, and some headings may not contain links. The script therefore handles missing links and repeated headline text.

**Important:** a website can block automated requests or change its layout. Use public pages responsibly, follow the site's terms and rate limits, and do not send excessive requests.

---

## Q21 — Scrape a book catalogue and save a CSV file

This exercise uses the practice website `books.toscrape.com`.

### What is CSV?

CSV means **Comma-Separated Values**. It stores tabular data as rows and columns in a plain-text file. It can be opened in spreadsheet applications.

Example:

```csv
Product Name,Price
A Light in the Attic,£51.77
Tipping the Velvet,£53.74
```

### Step-by-step flow

1. Requests downloads the catalogue page.
2. BeautifulSoup parses the HTML.
3. `find_all("article", class_="product_pod")` locates the book cards.
4. `select_one("h3 a")` locates the title link.
5. The title is read from its `title` attribute.
6. `select_one(".price_color")` locates the price.
7. The CSV writer writes a header followed by one row per book.

The `with` statement automatically closes the CSV file, even if an error occurs while writing.

### Why use `newline=""` and `encoding="utf-8"`?

- `newline=""` lets the CSV module manage line endings correctly.
- UTF-8 supports a wide range of characters and symbols.

The exercise scrapes the first catalogue page only. It does not automatically visit every page.

---

## Q22 — Read XML using ElementTree

### What is XML?

XML stands for **Extensible Markup Language**. It stores structured information using tags. Tags can be nested to represent parent-child relationships.

The supplied `22.xml` has this structure:

```xml
<students>
    <student>
        <roll>CS22001</roll>
        <name>Aarav Sharma</name>
        <dept>CSE</dept>
    </student>
</students>
```

- `students` is the root element.
- Each `student` is a child of the root.
- `roll`, `name` and `dept` are child elements of a student.

### Important ElementTree functions

| Function | Purpose |
|---|---|
| `ET.parse(path)` | Reads and parses an XML file |
| `tree.getroot()` | Returns the root element |
| `root.findall("student")` | Finds all student child elements |
| `student.findtext("name")` | Gets the text inside the name element |

### Expected output for the supplied XML

```text
Root element: students

Student records:
Roll: CS22001
Name: Aarav Sharma
Department: CSE

Roll: CS22002
Name: Diya Das
Department: CSE

Roll: CS22003
Name: Rohan Bora
Department: ECE
```

The program handles two different problems separately: a missing file (`FileNotFoundError`) and malformed XML (`ET.ParseError`).

---

## Q23 — Create and update an XML document

Q22 reads an existing XML document. Q23 demonstrates the reverse process: creating an XML tree in Python and writing it to a file.

### Step-by-step flow

1. `ET.Element("students")` creates the root element.
2. The user enters the number of students.
3. `ET.SubElement(root, "student")` creates a student element under the root.
4. More `SubElement` calls create the roll, name and department fields.
5. The program searches for the student whose roll number is `102`.
6. If found, its name is changed to `Rahul Kumar`.
7. `ET.ElementTree(root)` wraps the root in an XML tree.
8. `ET.indent()` formats the XML with indentation.
9. `tree.write()` saves the XML declaration and document to `students_updated.xml`.

### Important observation

The update to `Rahul Kumar` is a demonstration condition for roll number 102. If no entered student has that roll number, the program still creates the XML file and reports that no name was changed.

An XML document must have exactly one root element, and its tags must be properly nested. ElementTree handles the required escaping when it writes text values.

---

## Q24 — Data cleaning using Pandas

### What is Pandas?

Pandas is a Python library for working with structured data. Its main two-dimensional data structure is the **DataFrame**, which looks like a table with labelled rows and columns.

### Data-cleaning operations used

| Operation | Meaning |
|---|---|
| `pd.DataFrame(data)` | Creates a DataFrame from the dictionary |
| `fillna(value)` | Replaces missing values |
| `mean()` | Calculates the arithmetic mean |
| `drop_duplicates()` | Removes completely repeated rows |
| `round()` | Rounds numeric values |
| `astype(int)` | Converts a column to integer type |
| `to_csv()` | Saves the DataFrame as a CSV file |

Pandas commonly represents missing numeric values as `NaN` (Not a Number). In this program, missing ages and marks are replaced with the mean of their respective columns.

### Understand the duplicate-removal order

The program fills missing values **before** calling `drop_duplicates()`. This matters: after the missing values in the two Rahul rows are replaced with the same column means, those rows become identical. `drop_duplicates()` then keeps only one of them.

### Expected cleaned table

The original data has:

- Age values 19 and 20, so the missing age is filled with their mean: 19.666...
- Marks values 85 and 92, so missing marks are filled with their mean: 88.5.
- The two Rahul rows become identical after filling and one is removed.
- The age values are rounded and converted to integers.

The cleaned rows are therefore:

| Name | Age | Marks |
|---|---:|---:|
| Ayush | 19 | 85.0 |
| Rahul | 20 | 88.5 |
| Priya | 20 | 92.0 |

**Important:** replacing missing values with a mean is one possible strategy, not a universal rule. The correct choice depends on what the missing data means and the task's requirements.

---

## Common mistakes across Lab 10

1. Forgetting to install Requests, BeautifulSoup or Pandas.
2. Forgetting `raise_for_status()` and then trying to parse an error page.
3. Assuming a website's HTML structure never changes.
4. Treating a relative URL as if it were a complete URL.
5. Using the wrong XML tag name or assuming every tag contains text.
6. Forgetting that XML must have one root element.
7. Assuming `NaN` is the same as an empty string.
8. Removing duplicate rows before deciding how missing values should be handled.
9. Saving files to the current working directory when the script is run from another folder.

---

## Viva preparation — Questions with answers

### Q19: Tkinter and SQLite

**1. What is Tkinter?**  
Tkinter is Python's standard library for creating graphical user interfaces.

**2. What is a widget?**  
A widget is a GUI element such as a Label, Entry, Button or Text box.

**3. What is an event-driven program?**  
It is a program whose execution responds to events such as button clicks, key presses or window actions.

**4. What is a callback function?**  
A callback is a function passed to a widget and called when a particular event occurs.

**5. What does `mainloop()` do?**  
It starts Tkinter's event loop and keeps the window responsive until it is closed.

**6. What is SQLite?**  
SQLite is a lightweight relational database engine that stores data in a local database file.

**7. What is a primary key?**  
A primary key uniquely identifies each row in a table and cannot contain duplicate values.

**8. Why are question-mark placeholders used in SQL?**  
They bind values separately from the SQL statement, improving safety and handling values correctly.

**9. What is the difference between `fetchone()` and `fetchall()`?**  
`fetchone()` returns one row; `fetchall()` returns all remaining matching rows.

**10. Why is `commit()` required?**  
It saves the changes made by the current database transaction.

### Q20–Q21: Web scraping and CSV

**11. What is web scraping?**  
It is the process of extracting selected information from web pages.

**12. What is the purpose of Requests?**  
Requests sends HTTP requests and provides the server's response to Python.

**13. What does `raise_for_status()` do?**  
It raises an HTTP error for unsuccessful response status codes.

**14. What is BeautifulSoup used for?**  
It parses HTML or XML and makes it easier to search for tags and extract their content.

**15. What is the difference between HTML and XML?**  
HTML describes the structure and presentation of web content using predefined tags; XML is a markup format for storing and transporting structured data using user-defined tags.

**16. What is a CSS selector?**  
It is a pattern used to select HTML elements based on tag, class, ID or relationships.

**17. What is a CSV file?**  
A CSV file stores tabular data as text, with values separated by delimiters such as commas.

### Q22–Q23: XML

**18. What is a root element?**  
It is the single top-level element that contains all other elements in an XML document.

**19. What is parsing?**  
Parsing means reading structured text and converting it into a structure that a program can navigate.

**20. Differentiate `find()`, `findall()` and `findtext()`.**  
`find()` returns the first matching element, `findall()` returns all matching elements, and `findtext()` returns the text of the first matching element.

**21. What is the difference between parsing and writing XML?**  
Parsing reads an existing XML document into a tree; writing serializes a tree into an XML file.

**22. Why should an XML document have one root element?**  
A well-formed XML document must have one document element that contains all other elements.

### Q24: Pandas

**23. What is a DataFrame?**  
A DataFrame is a two-dimensional labelled data structure with rows and columns.

**24. What is NaN?**  
NaN is a special value commonly used by Pandas to represent missing numeric data.

**25. Differentiate `fillna()` and `dropna()`.**  
`fillna()` replaces missing values; `dropna()` removes rows or columns containing missing values.

**26. What does `drop_duplicates()` do?**  
It removes repeated rows, keeping one occurrence by default.

**27. Why might mean imputation be unsuitable?**  
The mean can be affected by outliers and may not represent the missing value appropriately. The strategy should depend on the data.

**28. What does `astype(int)` do?**  
It converts values in a Series or DataFrame column to integer type, provided the values can be converted.

---

## Final checklist

- [ ] Install the external libraries.
- [ ] Run Q19 on a computer with Tkinter available.
- [ ] Run Q20 and Q21 with an internet connection.
- [ ] Keep `22.xml` in the same folder as `22.py`.
- [ ] Run Q23 and inspect `students_updated.xml`.
- [ ] Run Q24 and inspect `cleaned_data.csv`.
- [ ] Practise explaining each program's input, processing and output.
