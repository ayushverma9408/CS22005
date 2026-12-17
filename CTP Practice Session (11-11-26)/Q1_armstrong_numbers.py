# Q1. Armstrong Numbers
# Print every Armstrong number from 1 to 10000 and count them.

def is_armstrong(n):
    if n < 0:
        return False

    digits = str(n)
    power = len(digits)
    total = 0

    for digit in digits:
        total += int(digit) ** power

    return total == n


armstrong_numbers = []

for num in range(1, 10001):
    if is_armstrong(num):
        armstrong_numbers.append(num)

print("Armstrong numbers from 1 to 10000:")
print(*armstrong_numbers, sep=", ")
print("Total count:", len(armstrong_numbers))
