"""
Q7: Library management using classes, inheritance and polymorphism.
"""


class LibraryItem:
    """Parent class containing features shared by all library items."""

    def __init__(self, item_id, title):
        self.item_id = item_id
        self.title = title
        self.issued = False

    def display(self):
        print(f"ID: {self.item_id} | Title: {self.title} | "
              f"Status: {'Issued' if self.issued else 'Available'}")

    def issue(self):
        if self.issued:
            print(f'"{self.title}" is already issued.')
        else:
            self.issued = True
            print(f'"{self.title}" issued successfully.')

    def return_item(self):
        if not self.issued:
            print(f'"{self.title}" was not issued.')
        else:
            self.issued = False
            print(f'"{self.title}" returned successfully.')


# Child classes inherit the common data and methods from LibraryItem.
class Book(LibraryItem):
    def display(self):
        print("Book:", end=" ")
        super().display()


class Magazine(LibraryItem):
    def display(self):
        print("Magazine:", end=" ")
        super().display()


class Journal(LibraryItem):
    def display(self):
        print("Journal:", end=" ")
        super().display()


def find_item(items, item_id):
    """Return the item with the requested ID, or None if it is absent."""
    for item in items:
        if item.item_id == item_id:
            return item
    return None


def main():
    items = [
        Book(101, "Python Programming"),
        Magazine(102, "Science Today"),
        Journal(103, "Computer Science Research"),
        Book(104, "Data Structures and Algorithms"),
        Journal(105, "Artificial Intelligence Journal"),
        Book(106, "Machine Learning Basics")
    ]

    while True:
        print("\n----- Library Management System -----")
        print("1. Display Items")
        print("2. Issue Item")
        print("3. Return Item")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            print("\nLibrary Items:")
            for item in items:
                # Python chooses the correct overridden display() method.
                item.display()

        elif choice in ("2", "3"):
            try:
                item_id = int(input("Enter Item ID: "))
            except ValueError:
                print("Item ID must be a whole number.")
                continue

            item = find_item(items, item_id)
            if item is None:
                print("Item not found.")
            elif choice == "2":
                item.issue()
            else:
                item.return_item()

        elif choice == "4":
            print("Program ended.")
            break

        else:
            print("Invalid choice. Enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
