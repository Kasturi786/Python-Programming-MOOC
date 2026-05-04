# Write your solution to exercise 1 here
from math import sqrt

class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def distance_from_origo(self):
        return sqrt(self.x ** 2 + self.y ** 2)

    def __str__(self):
        return f"Point(x={self.x}, y={self.y})"
    

class ComparablePoint(Point):
    
    def __init__(self, x: int, y: int):
        super().__init__(x,y)

    def __add__(self, other):
        return ComparablePoint(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    
    def __gt__(self, other):
        return self.distance_from_origo() > other.distance_from_origo()

if __name__ == "__main__":
    p1 = ComparablePoint(1,2)
    p2 = ComparablePoint(2,4)
    p3 = ComparablePoint(1,2)

    p4 = p1+p2
    print(p4)

    print(p1>p2)
    print(p1==p3)
    print(p1<p2)