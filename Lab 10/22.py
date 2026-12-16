from pathlib import Path
import xml.etree.ElementTree as ET

xml_file = Path(__file__).with_name("22.xml")
tree = ET.parse(xml_file)
root = tree.getroot()

for student in root.findall("student"):
    roll = student.findtext("roll", default="")
    name = student.findtext("name", default="")
    dept = student.findtext("dept", default="")

    print("Roll:", roll)
    print("Name:", name)
    print("Department:", dept)
    print()
