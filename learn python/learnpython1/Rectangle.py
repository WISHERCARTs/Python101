class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, mul):
        return Point(self.x * mul, self.y * mul)

class Rectangle(Point):
    def __init__(self, x, y, w, h):
        super().__init__(x, y)
        self.w = w
        self.h = h
        self.actualArea = "None"

    def __add__(self, other):
        other.x = self.x + self.w
        other.y = self.y

        newR = Rectangle(self.x, self.y, self.w + other.w, self.h if self.h > other.h else other.h)
        newR.actualArea = self.area() + other.area()
        return newR

    def __repr__(self):
        return f"X = {self.x}, Y = {self.y}, Width = {self.w}, Height = {self.h}, Area = {self.area()}, ActualArea = {self.actualArea}"

    def area(self):
        return self.w * self.h
