from abc import ABC, abstractmethod
import math

# Abstract base class
class Polygon(ABC):
    @abstractmethod
    def area(self):
        pass

# Triangle class
class Triangle(Polygon):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

# Rectangle class
class Rectangle(Polygon):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

# Regular Polygon (e.g., Pentagon, Hexagon, etc.)
class RegularPolygon(Polygon):
    def __init__(self, sides, side_length):
        self.sides = sides
        self.side_length = side_length

    def area(self):
        # Formula: (n * s^2) / (4 * tan(pi/n))
        return (self.sides * self.side_length**2) / (4 * math.tan(math.pi / self.sides))
    

def main():
    print("Polygon Area Calculator")
    print("1. Triangle")
    print("2. Rectangle")
    print("3. Regular Polygon")
    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        base = float(input("Enter the base of the triangle: "))
        height = float(input("Enter the height of the triangle: "))
        tri = Triangle(base, height)
        print("Area of Triangle:", round(tri.area(), 2))
    elif choice == "2":
        length = float(input("Enter the length of the rectangle: "))
        width = float(input("Enter the width of the rectangle: "))
        rec = Rectangle(length, width)
        print("Area of Rectangle:", round(rec.area(), 2))
    elif choice == "3":
        sides = int(input("Enter the number of sides: "))
        side_length = float(input("Enter the length of each side: "))
        reg = RegularPolygon(sides, side_length)
        print("Area of Regular Polygon:", round(reg.area(), 2))
    else:
        print("Invalid input.")

if __name__ == "__main__":
    main()
