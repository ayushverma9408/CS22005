# Lab 10 — GUI, Web Scraping, XML and Data Cleaning

This teaching group contains Questions 19–24 and introduces several Python libraries and data formats.

## Programs and supporting files

| File | Question / task | Main concepts |
|---|---|---|
| `19.py` | Library management interface | Tkinter GUI, SQLite |
| `20.py` | Extract news headlines and links | HTTP requests, BeautifulSoup |
| `21.py` | Extract book information and save it to CSV | Web scraping, HTML parsing, CSV |
| `22.py` and `22.xml` | Read the sample student records from XML | XML parsing with ElementTree |
| `23.py` | Create an XML file containing student records | XML generation with ElementTree |
| `24.py` | Clean tabular data containing missing values | Pandas DataFrame, missing-value handling |

The sample XML input for Question 22 is included in this folder. The program locates it relative to its own source file, so it can be run from the repository root.

## Dependencies

```bash
python -m pip install requests beautifulsoup4 pandas
```

Tkinter, SQLite, CSV and ElementTree are part of the Python standard library on typical desktop Python installations. Tkinter availability can depend on how Python was installed.

## How to run

```bash
python "Lab 10/19.py"
python "Lab 10/20.py"
python "Lab 10/21.py"
python "Lab 10/22.py"
python "Lab 10/23.py"
python "Lab 10/24.py"
```

The web-scraping exercises require an internet connection and may be affected by changes to the target websites.

## Concepts to understand

- **Tkinter:** creates desktop windows, labels, entry fields and buttons.
- **Requests:** sends HTTP requests and retrieves web responses.
- **BeautifulSoup:** parses HTML and locates elements.
- **CSV:** stores tabular data in a plain-text format.
- **XML:** represents structured, nested data using elements and attributes.
- **ElementTree:** parses and constructs XML.
- **Pandas:** stores tabular data in DataFrames and supports cleaning operations.

## Safe and responsible scraping

Respect a website's terms, robots guidance and rate limits. Do not overload websites or collect personal or restricted information. Check HTTP response status before parsing a page.

## Viva preparation

1. What is the difference between a GUI and a command-line interface?
2. What is an HTTP response status code?
3. What is the role of BeautifulSoup?
4. Differentiate XML and CSV.
5. What is a Pandas DataFrame?
6. How can missing values be detected or filled?
