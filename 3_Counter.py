class Counter:
    def __init__(self, initial_value = 0):
        self.value = initial_value
    
    def increment(self):
        self.value +=1
    def reset(self):
        self.value = 0
    def get_value(self):
        return self.value

counter = Counter()
print(f"Initial Counter Value: {counter.get_value()}")
counter.increment()
print(f"Counter Value after increment: {counter.get_value()}")
counter.reset()
print(f"Counter Value after reset: {counter.get_value()}")