# Lab 4 — Object-Oriented Programming and NumPy (Q7–Q8)

This guide introduces the ideas from the beginning. Q7 teaches how Python models real-world things using classes. Q8 teaches how NumPy stores and calculates tables of marks efficiently.

## Visual learning map

**Q7 — Object-oriented design:** specialized library items inherit common features from a parent class.

```mermaid
flowchart TD
    A[LibraryItem parent class] --> B[Book]
    A --> C[Magazine]
    A --> D[Journal]
    A --> E[Shared issue and return behaviour]
    B --> F[Book-specific details]
    C --> G[Magazine-specific details]
    D --> H[Journal-specific details]
```

**Q8 — NumPy marks analysis:** rows represent students and columns represent subjects.

```mermaid
flowchart LR
    A[Marks as 2D NumPy array] --> B[Sum each row]
    B --> C[Student totals]
    A --> D[Mean each row]
    D --> E[Student averages]
    A --> F[Compare selected columns]
    F --> G[Percentage improvement]
```


## Q7 — Library management using classes, inheritance and polymorphism

### 1. What problem are we solving?

A library has books, magazines and journals. All of them have some common information:
- an ID,
- a title,
- whether the item is currently issued.

They also need common actions: display, issue and return. Instead of writing the same code three times, we create one parent class and let the more specific classes inherit from it.

### 2. Class and object — the basic idea

A **class** is a blueprint. An **object** is one actual item created from that blueprint.

Think of a class as a form/template and an object as one completed form.

~~~python
class Book:
    pass

my_book = Book()
~~~

- class starts a class definition.
- Book is the class name.
- my_book is an object (instance) of Book.
- pass means “no instructions here yet”.

### 3. Understand __init__ and self

~~~python
class LibraryItem:
    def __init__(self, item_id, title):
        self.item_id = item_id
        self.title = title
        self.issued = False
~~~

- __init__ runs automatically when a new object is created.
- self refers to the particular object being worked on.
- self.item_id stores the ID inside that object.
- issued starts as False because a newly added item is available.

For example, Book(101, "Python Programming") creates an object with ID 101 and that title.

### 4. Inheritance

Inheritance lets a child class reuse the attributes and methods of a parent class.

~~~python
class Book(LibraryItem):
    ...
~~~

Book inherits from LibraryItem. Magazine and Journal do the same. Therefore all three automatically have item_id, title, issued, issue() and return_item().

This avoids repeating common code.

### 5. Method overriding and polymorphism

Each child class defines its own display() method. This is called **method overriding**.

When the program runs:

~~~python
for item in items:
    item.display()
~~~

Python selects the correct display method based on the object's actual type. A Book displays as a Book; a Magazine displays as a Magazine. This is an example of **polymorphism**: one common method call can produce type-specific behaviour.

The child display methods call super().display() to reuse the parent's common display details. super() gives access to the parent-class implementation.

### 6. Issue and return logic

Each object stores its own issued status.

- If issued is False, issue() changes it to True.
- If issued is already True, the program reports that it is already issued.
- If issued is True, return_item() changes it to False.
- If it is already False, the program reports that it was not issued.

This is an example of object state: an object's data can change when its methods are called.

### 7. Sample interaction

~~~text
1. Display Items
2. Issue Item
3. Return Item
4. Exit
Enter choice: 2
Enter Item ID: 101
"Python Programming" issued successfully.
~~~

Trying to issue ID 101 again reports that it is already issued. Returning it changes its state back to available.

### 8. Common mistakes and complexity

- Forgetting self in an instance method.
- Writing a child class without putting the parent class in parentheses.
- Confusing overriding (same method name redefined in a child) with overloading.
- Forgetting to update the issued flag after a successful operation.
- The list search in find_item() takes O(n) time for n library items. Displaying all items also takes O(n).

---

## Q8 — Student marks analysis using NumPy

### 1. What is NumPy?

NumPy means Numerical Python. It is a Python library for working with arrays of numbers.

A normal Python list can store values, but NumPy arrays make numerical calculations on entire groups of values convenient and efficient.

Install it once:

~~~bash
python -m pip install numpy
~~~

Import it in a program:

~~~python
import numpy as np
~~~

np is simply a short nickname for numpy.

### 2. Understand the marks table

The program has five students and four subjects. Each row represents one student; each column represents one subject.

For example, the first mid-semester row:

~~~text
[65, 70, 68, 72]
~~~

means S1 scored 65 in Mathematics, 70 in Physics, 68 in Chemistry and 72 in English.

The mid and end arrays have the same shape: 5 rows × 4 columns.

### 3. What is an array's shape?

~~~python
mid.shape
~~~

returns (5, 4). This means 5 rows and 4 columns.

- axis=1 means move across each row. For this marks table, it calculates one total or average per student.
- axis=0 means move down the rows. It calculates one result per subject across all students.

### 4. Totals and averages

~~~python
mid_total = np.sum(mid, axis=1)
mid_avg = np.mean(mid, axis=1)
~~~

For S1:
- Mid total = 65 + 70 + 68 + 72 = 275
- Mid average = 275 / 4 = 68.75

The same calculation is applied to every student row at once. This is called **vectorization**.

### 5. Percentage improvement

The formula is:

**Percentage change = (new value − old value) / old value × 100**

For S1:
- Mid total = 275
- End total = 305
- Improvement = (305 − 275) / 275 × 100 = 10.91%

A positive result means the total increased. A negative result means it decreased.

The program also calculates each student's percentage change separately for each subject, then averages those percentages across the class. This is the mean of individual percentage changes, not the percentage change of class-wide subject totals.

### 6. Sample result for S1

~~~text
Mid-semester total: 275
End-semester total: 305
Mid-semester average: 68.75
End-semester average: 76.25
Percentage improvement: 10.91%
~~~

### 7. Complexity

For an array with r rows and c columns, sums, means and element-wise percentage calculations take O(rc) time. The arrays store O(rc) values.

---

## Viva preparation — with answers

1. **What is a class?** A blueprint that defines the data and behaviour of objects.
2. **What is an object?** A particular instance created from a class.
3. **What is __init__?** A special method that initializes a new object.
4. **What is self?** A reference to the current object.
5. **What is inheritance?** A child class reuses features of a parent class.
6. **What is method overriding?** A child class provides its own version of an inherited method.
7. **What is polymorphism?** The same method call can behave differently for different object types.
8. **What does super() do?** It accesses a method or behaviour from the parent class.
9. **What is NumPy?** A library for numerical computing with arrays.
10. **What is vectorization?** Applying an operation to an entire array without writing an explicit Python loop for each element.
11. **What does shape return?** The dimensions of an array.
12. **What does axis=1 mean here?** Calculate across columns for each student row.
13. **What does axis=0 mean here?** Calculate down student rows for each subject column.
14. **What does a positive percentage improvement mean?** The later mark is greater than the earlier mark.

## How to run

~~~bash
python "Lab 4/1-library.py"
python "Lab 4/8-student-marks.py"
~~~

Q7 uses only the Python standard library. Q8 requires NumPy.
