from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):#
        return 3.14159*self.radius**2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.w,self.h = width,height
    def area(self):
        return self.w*self.h

c = Circle(5)
r=Rectangle(10,20)
print(c.area())
print(r.area())