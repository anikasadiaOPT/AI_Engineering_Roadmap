words = ["python", "api", "data", "model", "ai", "loss"]

nums = [1,2,3,4,5,6]
evens = []
for i in nums:
    if i % 2 == 0:
        evens.append(i)
# [  WHAT TO KEEP   for  ITEM  in  LIST   if  CONDITION  ]

evens = [i for i in nums if i% 2 == 0]

long_words = [w for w in words if len(w) > 3]

# dict comprehension { KEY : VALUE  for ITEM in LIST }
lengths ={w : len(w) for w in words}

# Task 3, uppercase words that start with a vowel
vowels = [w.upper() for w in words if w[0] in "aeiou"]

print("Evens:", evens)
print("Long words:", long_words)
print("Lengths:", lengths)
print("Vowels:", vowels)
