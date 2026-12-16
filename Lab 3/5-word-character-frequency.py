'''
Question 5: Count the frequency of words and characters in a text string.
'''

text = input("Enter a text string: ")

words = text.lower().split()
word_frequency = {}

for word in words:
    if word in word_frequency:
        word_frequency[word] += 1
    else:
        word_frequency[word] = 1

character_frequency = {}
for char in text.lower():
    if not char.isspace():
        if char in character_frequency:
            character_frequency[char] += 1
        else:
            character_frequency[char] = 1

print("\nWord Frequency:")
for word, count in word_frequency.items():
    print(word, ":", count)

print("\nCharacter Frequency:")
for char, count in character_frequency.items():
    print(char, ":", count)
