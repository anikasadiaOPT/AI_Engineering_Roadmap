def get_int(prompt, low,high):
    while True:
        text = input(prompt).strip()
        try:
            num = int(text)
        except ValueError:
            print(f"'{text}' is not a valid whole number. Please try again.")
            continue
        if num < low or num > high:
            print(f"{num} is out of range. Please enter a number between {low} and {high}.")
            continue
        return num

def get_float(prompt , low = 0.01):
    while True:
        text = input(prompt).strip()
        try:
            num = float(text)
        except ValueError:
            print(f"'{text}' is not a valid number. Please try again.")
            continue

        if num < low:
            print(f"{num} is out of range. Please enter a number greater than or equal to {low}.")
            continue
        return num