"""
Q1: Calculate the factorial of a number and check whether it is prime.
"""


def factorial(n):
    """Return n! for a non-negative integer n."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def is_prime(n):
    """Return True when n is prime; otherwise return False."""
    if n <= 1:
        return False

    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def main():
    try:
        n = int(input("Enter a non-negative integer: "))
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

    if n < 0:
        print("Factorial is not defined for negative integers.")
        return

    print(f"The factorial of {n} is: {factorial(n)}")
    if is_prime(n):
        print(f"{n} is a prime number.")
    else:
        print(f"{n} is not a prime number.")


if __name__ == "__main__":
    main()
