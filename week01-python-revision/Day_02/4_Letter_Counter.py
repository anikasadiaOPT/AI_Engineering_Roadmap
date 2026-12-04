# Letter counter: count how often each letter appears in "banana" using a dict.

word = "banana"
letter_count = {}
for letter in word:
    if letter in letter_count:
        letter_count[letter] += 1
    else:
        letter_count[letter] = 1

print("Letter count:", letter_count)

