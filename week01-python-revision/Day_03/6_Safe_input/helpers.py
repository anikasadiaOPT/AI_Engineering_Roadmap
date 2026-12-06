#Safe input helper. Every app you build needs this. Write get_int(prompt, low, high) that keeps asking until the user enters a whole number between low and high.

#It must handle letters, empty input, decimals and out-of-range numbers without crashing.
#Test: get_int("Age: ", 1, 100) rejects abc, "", 4.5, 0 and 150, and accepts 25.
#Put it in its own file and import it from the other problems.

def get_int(prompt,low,high):
    while True:
        text = input(prompt).strip()
        try:
            number = int(text)
        except ValueError:
            print(f"'{text}' is not a valid whole number. Please try again.")
            continue
        if number < low or number > high:
            print(f"{number} is out of range. Please enter a number between {low} and {high}.")
            continue
        return number
    