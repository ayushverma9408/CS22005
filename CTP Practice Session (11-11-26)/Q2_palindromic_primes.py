# Q2. Palindromic Primes
# Print every number below 200 that is both prime and a palindrome.

def is_prime(n):
    if n < 2:
        return False

    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1

    return True


def is_palindrome(n):
    text = str(n)
    return text == text[::-1]


answers = []

for num in range(200):
    if is_prime(num) and is_palindrome(num):
        answers.append(num)

print("Palindromic primes below 200:")
print(*answers, sep=", ")
print("Total count:", len(answers))
