import math
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pow(self.radius, 2) * math.pi
    def perimeter(self):
        return 2 * self.radius * math.pi

circle1 = Circle(5)
print(f'Area: {circle1.area():.4}')
print(f'Perimeter: {circle1.perimeter():.4}')