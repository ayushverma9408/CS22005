# Q3. Counting Words
# Ignore capital letters and punctuation, then use a dictionary for frequencies.

import re

text = (
    "The quick brown fox jumps over the lazy dog. "
    "The dog barks, the fox runs away! "
    "Quick thinking saves the fox."
)

# Extract alphabetic words only and convert them to lowercase.
words = re.findall(r"[a-zA-Z]+", text.lower())

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

total_words = len(words)
unique_words = len(frequency)
highest_frequency = max(frequency.values())

most_frequent = [
    word for word, count in frequency.items()
    if count == highest_frequency
]

twice_words = [
    word for word, count in frequency.items()
    if count == 2
]

longest_length = max(len(word) for word in frequency)
longest_words = [
    word for word in frequency
    if len(word) == longest_length
]

print("Total words:", total_words)
print("Unique words:", unique_words)

print("\nWord frequencies:")
for word, count in frequency.items():
    print(f"{word}: {count}")

print("\nMost frequent word(s):", ", ".join(most_frequent))
print("Words appearing exactly twice:", ", ".join(twice_words))
print("Longest word(s):", ", ".join(longest_words))
