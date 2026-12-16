from pathlib import Path
import xml.etree.ElementTree as ET

root = ET.Element("students")

try:
    n = int(input("Enter number of students: "))
    if n < 0:
        raise ValueError("Number of students cannot be negative.")
except ValueError as error:
    print("Invalid number:", error)
    raise SystemExit

for i in range(n):
    print(f"\nEnter details for student {i + 1}:")
    roll = input("Enter roll number: ").strip()
    name = input("Enter name: ").strip()
    dept = input("Enter department: ").strip()

    student = ET.SubElement(root, "student")
    ET.SubElement(student, "roll").text = roll
    ET.SubElement(student, "name").text = name
    ET.SubElement(student, "dept").text = dept

# Demonstrate updating the name of the student whose roll is 102.
updated = False
for student in root.findall("student"):
    if student.findtext("roll") == "102":
        student.find("name").text = "Rahul Kumar"
        updated = True

output_file = Path(__file__).with_name("students_updated.xml")
tree = ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write(output_file, encoding="utf-8", xml_declaration=True)

print("\nXML file created:", output_file.name)
if not updated:
    print("No student with roll number 102 was entered, so no name was changed.")

print("\nFinal student records:")
for student in root.findall("student"):
    print(
        student.findtext("roll", default=""),
        student.findtext("name", default=""),
        student.findtext("dept", default="")
    )
