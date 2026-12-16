# Lab 10 — GUI, Web Scraping, XML and Data Cleaning

This lab contains Questions 19–24. It introduces desktop interfaces, HTTP requests, HTML parsing, CSV, XML and tabular data cleaning.

## Program index

| Question | File | Task |
|---|---|---|
| 19 | [19.py](19.py) | Build a library-management GUI backed by SQLite |
| 20 | [20.py](20.py) | Retrieve news-page content and extract headlines/links |
| 21 | [21.py](21.py) | Extract book information from a practice catalogue and save CSV |
| 22 | [22.py](22.py) and [22.xml](22.xml) | Read student records from XML |
| 23 | [23.py](23.py) | Create an XML document containing student records |
| 24 | [24.py](24.py) | Clean tabular data with Pandas |

## Dependencies and setup

```bash
python -m pip install requests beautifulsoup4 pandas
```

For the plotting and other labs, install the repository's full dependency list using the root `requirements.txt`.

Tkinter, SQLite, CSV and ElementTree are part of Python's standard library in typical desktop Python installations. Tkinter availability depends on the Python distribution.

Run from the repository root:

```bash
python "Lab 10/19.py"
python "Lab 10/20.py"
python "Lab 10/21.py"
python "Lab 10/22.py"
python "Lab 10/23.py"
python "Lab 10/24.py"
```

Q22 reads the accompanying `22.xml` file from this folder. Q20 and Q21 need an internet connection. Websites can change their HTML or block automated requests, so a successful run today does not guarantee the same result forever.

## Q19 — Tkinter GUI with SQLite

A **GUI (Graphical User Interface)** lets a user interact through windows and controls rather than typing every command in a terminal.

Tkinter building blocks:

- `Tk()` creates the main application window.
- `Label` displays text.
- `Entry` accepts user input.
- `Button` triggers a callback function.
- `mainloop()` keeps the window responsive and processes events.

SQLite stores the library records persistently. The GUI is the front end; the database is the storage layer. When explaining the program, trace one user action from button click to callback, SQL statement and refreshed display.

## Q20 — News-page scraping

Web scraping means extracting selected information from a web page.

Typical flow:

1. Send an HTTP GET request using Requests.
2. Check the response status with `raise_for_status()`.
3. Parse the returned HTML with BeautifulSoup.
4. Find the relevant heading or anchor elements.
5. Extract visible text and link destinations.

A URL is an address; an HTTP response contains a status code, headers and (often) a body. A successful HTTP response does not guarantee that the page structure is the one the program expects.

## Q21 — Book catalogue and CSV

This exercise extracts fields from book listing cards and writes the records to a CSV file.

- HTML elements describe the structure of a page.
- CSS selectors help locate repeated cards and their child elements.
- A Python dictionary can represent one book.
- The `csv` module writes rows to a comma-separated file.

CSV is convenient for tabular data, but it does not preserve nested structure or rich data types like a database.

## Q22 — Read XML with ElementTree

XML stores structured data using nested tags. For example:

```xml
<students>
    <student>
        <name>Anu</name>
        <roll>11</roll>
    </student>
</students>
```

The root element is `students`; each `student` element is a child. ElementTree parses the document into an element tree, after which code can search for child tags and read their text.

The input file must exist and be well-formed XML. A missing file and malformed XML are different errors.

## Q23 — Write XML with ElementTree

The reverse operation is to create elements, attach them to a root, add child fields and write the tree to disk. XML is useful when hierarchical structure matters.

A good XML document has one root element and properly nested, closed tags. ElementTree handles escaping special characters in text when serializing.

## Q24 — Data cleaning with Pandas

A Pandas **DataFrame** is a two-dimensional labelled table. Data cleaning makes raw values more consistent and useful.

Common operations include:

- `isna()` to detect missing values.
- `dropna()` to remove rows or columns with missing data.
- `fillna()` to replace missing values.
- `drop_duplicates()` to remove repeated rows.
- Type conversion to make a column numeric or categorical as required.

Do not automatically delete every row containing a missing value: first decide what the missing value means and whether removal or replacement is appropriate.

## Responsible web scraping

Only access public pages in ways permitted by the website. Respect terms, robots guidance and rate limits. Avoid collecting private or restricted information, and do not send excessive requests.

## Common mistakes

- Forgetting to check an HTTP response before parsing it.
- Assuming a website's HTML selectors will never change.
- Confusing a relative link with a complete URL.
- Using the wrong XML tag name or forgetting that a tag may have no text.
- Assuming missing values are always empty strings; Pandas may represent them as `NaN`.
- Saving output in an unexpected working directory.

## Viva preparation

1. What is the difference between GUI and CLI?
2. What is an event callback in Tkinter?
3. What does `mainloop()` do?
4. What is an HTTP GET request?
5. What does an HTTP status code indicate?
6. What is the role of BeautifulSoup?
7. Differentiate HTML and XML.
8. What is the root element in XML?
9. What is the difference between parsing XML and creating XML?
10. What is CSV and where is it useful?
11. What is a Pandas DataFrame?
12. Differentiate `dropna()` and `fillna()`.
13. Why should duplicate rows be checked during data cleaning?
14. Why can web scraping programs stop working when a website changes?
