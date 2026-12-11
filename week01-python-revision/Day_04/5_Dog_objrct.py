# Create 3 Dog objects, put them in a list, and print the oldest one's name.
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} says woof!")

dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)
dog3 = Dog("Bella", 2)
dogs = [dog1, dog2, dog3]
oldest_dog = max(dogs, key = lambda dog: dog.age)
print(f"The oldest dog is {oldest_dog.name}")