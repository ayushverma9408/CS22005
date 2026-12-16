"""
Q4: Store student details in tuples and analyse course enrolments
using set operations.
"""

students = []
course_sets = []


def read_count(prompt):
    """Read a non-negative whole-number count."""
    try:
        count = int(input(prompt))
        if count < 0:
            print("Please enter zero or a positive number.")
            return None
        return count
    except ValueError:
        print("Please enter a valid whole number.")
        return None


def input_students():
    n = read_count("Enter number of students: ")
    if n is None:
        return False

    for i in range(n):
        print(f"\nEnter details of Student {i + 1}")
        roll = input("Enter Roll No: ").strip()
        name = input("Enter Name: ").strip()
        students.append((roll, name))

        m = read_count("Enter number of courses: ")
        if m is None:
            m = 0

        courses = set()
        for j in range(m):
            course = input(f"Enter course {j + 1}: ").strip()
            if course:
                courses.add(course)

        course_sets.append(courses)

    return True


def display_students():
    if not students:
        print("\nNo student records to display.")
        return

    print("\nStudent Details")
    for i, student in enumerate(students):
        print(f"\nStudent {i + 1}: {student}")
        print("Courses:", sorted(course_sets[i]))


def find_union():
    all_courses = set()
    for courses in course_sets:
        all_courses.update(courses)
    print("\nAll Courses (Union):", sorted(all_courses))


def find_common():
    if not course_sets:
        print("\nNo student data entered.")
        return

    common = set.intersection(*course_sets)
    print("\nCommon Courses among all students:", sorted(common))

    print("\nPairwise Common Courses:")
    for i in range(len(students)):
        for j in range(i + 1, len(students)):
            common_pair = course_sets[i].intersection(course_sets[j])
            print(f"{students[i][1]} and {students[j][1]}: {sorted(common_pair)}")


def find_unique():
    if not students:
        print("\nNo student data entered.")
        return

    print("\nCourses unique to each student:")
    for i in range(len(students)):
        other_courses = set()
        for j in range(len(students)):
            if i != j:
                other_courses.update(course_sets[j])

        unique = course_sets[i] - other_courses
        print(f"{students[i][1]}: {sorted(unique)}")


def main():
    if input_students():
        display_students()
        find_union()
        find_common()
        find_unique()


if __name__ == "__main__":
    main()
