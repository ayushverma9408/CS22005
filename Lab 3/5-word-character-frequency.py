"""
Q5: Count word and character frequencies in a text string.
Word counting ignores surrounding punctuation and letter case.
Character counting ignores whitespace but includes punctuation.
"""

from collections import Counter
import string


def main():
    text = input("Enter a text string: ")
    lower_text = text.lower()

    # Remove punctuation from the beginning/end of each word.
    words = [
        word.strip(string.punctuation)
        for word in lower_text.split()
    ]
    words = [word for word in words if word]

    word_frequency = Counter(words)
    character_frequency = Counter(
        char for char in lower_text if not char.isspace()
    )

    print("\nWord Frequency:")
    for word, count in sorted(word_frequency.items()):
        print(word, ":", count)

    print("\nCharacter Frequency:")
    for char, count in sorted(character_frequency.items()):
        print(repr(char), ":", count)


if __name__ == "__main__":
    main()
