#  Reverse lookup: swap keys and values of {"a": 1, "b": 2}
original_dict = {"a": 1, "b": 2}
reversed_dict = {value:key for key, value in original_dict.items()}

print("Original dictionary:", original_dict)
print("Reversed dictionary:", reversed_dict)