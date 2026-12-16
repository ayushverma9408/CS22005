"""
Q2: Generate the Fibonacci series using a recursive user-defined function.
"""

from functools import lru_cache


@lru_cache(maxsize=None)
def fib(n):
    """Return the Fibonacci number at zero-based position n."""
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)


def main():
    try:
        terms = int(input("Enter the number of terms: "))
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

    if terms < 0:
        print("The number of terms cannot be negative.")
        return

    print("Fibonacci series:")
    for i in range(terms):
        print(fib(i), end=" ")
    print()


if __name__ == "__main__":
    main()
