"""
Q6: Read student marks from students.txt, calculate total, average
and grade, then append the results to results.txt.

Each input row must contain:
roll_number,name,mark1,mark2,mark3
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT_FILE = HERE / "students.txt"
OUTPUT_FILE = HERE / "results.txt"


def calculate_grade(average):
    """Convert an average mark into the assignment's grade band."""
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"


def process_record(line, line_number):
    """Validate one CSV-like row and return its formatted result."""
    fields = [field.strip() for field in line.strip().split(",")]

    if len(fields) != 5:
        raise ValueError("expected roll number, name and three marks")

    roll, name = fields[0], fields[1]
    if not roll or not name:
        raise ValueError("roll number and name cannot be empty")

    try:
        marks = [int(value) for value in fields[2:]]
    except ValueError:
        raise ValueError("marks must be whole numbers")

    if any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("each mark must be between 0 and 100")

    total = sum(marks)
    average = total / len(marks)
    grade = calculate_grade(average)

    return (
        f"Roll No: {roll}, Name: {name}, Total: {total}, "
        f"Average: {average:.2f}, Grade: {grade}"
    )


def main():
    if not INPUT_FILE.exists():
        print(f"Input file not found: {INPUT_FILE}")
        return

    results = []
    with INPUT_FILE.open("r", encoding="utf-8") as source:
        for line_number, line in enumerate(source, start=1):
            if not line.strip():
                continue

            try:
                result = process_record(line, line_number)
            except ValueError as error:
                print(f"Skipping line {line_number}: {error}")
                continue

            results.append(result)
            print(result)

    with OUTPUT_FILE.open("a", encoding="utf-8") as output:
        for result in results:
            output.write(result + "\n")

    print(f"\n{len(results)} result(s) appended to {OUTPUT_FILE.name}.")


if __name__ == "__main__":
    main()
