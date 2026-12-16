from pathlib import Path
import xml.etree.ElementTree as ET

xml_file = Path(__file__).with_name("22.xml")

try:
    tree = ET.parse(xml_file)
    root = tree.getroot()

    print("Root element:", root.tag)
    print("\nStudent records:")

    students = root.findall("student")

    if not students:
        print("No student records found.")

    for student in students:
        roll = student.findtext("roll", default="Not provided").strip()
        name = student.findtext("name", default="Not provided").strip()
        dept = student.findtext("dept", default="Not provided").strip()

        print("Roll:", roll)
        print("Name:", name)
        print("Department:", dept)
        print()

except FileNotFoundError:
    print("The input file 22.xml was not found beside this Python file.")
except ET.ParseError as error:
    print("The XML file is not well-formed:", error)
