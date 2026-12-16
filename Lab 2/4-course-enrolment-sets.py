'''
Question 4: Analyse student course enrolments using set operations
and store student details in tuples.
'''

students = []
course_sets = []


def input_students():
    n = int(input("Enter number of students: "))

    for i in range(n):
        print(f"\nEnter details of Student {i + 1}")
        roll = input("Enter Roll No: ")
        name = input("Enter Name: ")
        students.append((roll, name))

        m = int(input("Enter number of courses: "))
        courses = set()

        for j in range(m):
            course = input(f"Enter course {j + 1}: ")
            courses.add(course)

        course_sets.append(courses)


def display_students():
    print("\nStudent Details")
    for i in range(len(students)):
        print(f"\nStudent {i + 1}: {students[i]}")
        print("Courses:", course_sets[i])


def find_union():
    all_courses = set()
    for courses in course_sets:
        all_courses = all_courses.union(courses)
    print("\nAll Courses (Union):", all_courses)


def find_common():
    if not course_sets:
        print("\nNo student data entered.")
        return

    common = set.intersection(*course_sets)
    print("\nCommon Courses among all students:", common)

    print("\nPairwise Common Courses:")
    for i in range(len(students)):
        for j in range(i + 1, len(students)):
            common_pair = course_sets[i].intersection(course_sets[j])
            print(f"{students[i][1]} and {students[j][1]}: {common_pair}")


def find_unique():
    print("\nCourses unique to each student:")
    for i in range(len(students)):
        other_courses = set()
        for j in range(len(students)):
            if i != j:
                other_courses.update(course_sets[j])

        unique = course_sets[i] - other_courses
        print(f"{students[i][1]}: {unique}")


input_students()
display_students()
find_union()
find_common()
find_unique()
