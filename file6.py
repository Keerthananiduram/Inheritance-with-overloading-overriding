class Rectangle:

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Square(Rectangle):

    def __init__(self, side):
        super().__init__(side, side)


my_square = Square(10)

print("Length:", my_square.length)
print("Width :", my_square.width)
print("Area  :", my_square.area())
