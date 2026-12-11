class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __str__(self):
        return f"Point({self.x},{self.y})"

point = Point(int(input("Enter x coordinate: ")), int(input("Enter y coordinate: ")))
print(point)