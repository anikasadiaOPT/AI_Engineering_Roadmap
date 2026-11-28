# reverse a name using a loop only, no slicing. "Rahim" gives "mihaR"
name = "Rahim"
reversed_name = ""
for char in name:
    reversed_name = char + reversed_name
print(reversed_name)