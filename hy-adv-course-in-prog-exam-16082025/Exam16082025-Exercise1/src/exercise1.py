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

    def __eq__(self, other):
        return (self.x == other.x) and (self.y == other.y)
    
    def __gt__(self, other):
        return self.distance_from_origo() > other.distance_from_origo()

    def __add__(self, other):
        return ComparablePoint(self.x + other.x , self.y + other.y)
    
if __name__ == "__main__":

    p1 = ComparablePoint(1,2)
    p2 = ComparablePoint(0,1)

    print (p1==p2)
    print(p1 > p2)
    print(type(p1 + p2))