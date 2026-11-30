# # A user types a sentence. Ignore case and punctuation, then print each word with its count, most frequent first, and finally the top 3.

# Input: "The cat and the dog and the bird"
# the: 3 | and: 2 | cat: 1 ...

msg = input("Enter a sentence: ")
msg = msg.lower()
# Remove punctuation
msg = ''.join(char for char in msg if char.isalnum() or char.isspace())
words = msg.split()
print(msg)
print(words)
word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print("Word count:", word_count)

# Sort the dictionary by value in descending order
sorted_word_count = dict(sorted(word_count.items(), key = lambda item: item[1], reverse = True))
print("Sorted word count:", sorted_word_count)

