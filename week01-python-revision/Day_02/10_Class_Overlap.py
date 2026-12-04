python_class = ["Rahim", "Karim", "Sadia", "Nabil", "Tania", "Rahim"]
data_class   = ["Sadia", "Tania", "Imran", "Mou", "Nabil", "Imran"]

py = set(python_class)
da = set(data_class)
print(py)
print(da)

duplicates = (py & da)
print(duplicates)

differences = (py - da)
print(differences)

onlyInData = (da - py)
print(onlyInData)

combinations = (py | da)
print(combinations)

symmetric_difference = (py ^ da)
print(symmetric_difference)

def show(label, names):
    text = ", ".join(sorted(names)) or "(none)"
    print(f"{label}: {text}")
    print(f" Count: {len(names)}")

show("Both classes", duplicates)
show("Only Python", differences)
show("Only Data", onlyInData)
show("Either class", combinations)
show("Exactly one class", symmetric_difference)



print(len(combinations) == len(differences) + len(onlyInData) + len(duplicates))   # True


def read_names(prompt):
    raw = input(prompt)
    return {n.strip().lower() for n in raw.split(",") if n.strip()}

def show(label, name):
    text = ", ".join(n.title() for n in sorted(name)) or "(none)" 
    print(f"{label}: {text}")
    print(f" Count: {len(name)}")


def analyze(py, da):
    both, only_py, only_da = py & da, py - da, da - py
    show("Both classes", both)
    show("Only Python", only_py)
    show("Only Data", only_da)
    show("Either class", py | da)
    show("Exactly one class", py ^ da)
    print("Check:", len(py | da) == len(only_py) + len(only_da) + len(both))

py = read_names("Python class names (comma separated): ")
da = read_names("Data class names (comma separated): ")
analyze(py, da)