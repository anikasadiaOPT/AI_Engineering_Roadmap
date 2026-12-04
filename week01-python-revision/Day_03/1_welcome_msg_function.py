# write greet(name, greeting="Hello"). Call it three ways: name only, name and greeting, and with keywords in reverse order.

def greet(name, greeting = "Hello"):
    print(f"{greeting}, {name}!")

greet("Alice")
greet("Bob", "Hi")
greet(greeting="Hey", name="Charlie")