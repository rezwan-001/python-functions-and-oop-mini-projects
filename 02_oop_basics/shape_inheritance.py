class Shape:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled

    def describe(self):
        print("This is a shape.")

    def shape_type(self):
        print("General Shape")

    def check_color(self):
        if self.color == "golden":
            print("The shape is golden.")
        else:
            print("The shape is not golden.")


class Circle(Shape):
    def __init__(self, color, is_filled, radius):
        super().__init__(color, is_filled)
        self.radius = radius

    def describe(self):
        print("This is a circle.")
        print("Area:", 3.14 * self.radius ** 2)


class Square(Shape):
    def __init__(self, color, is_filled, width):
        super().__init__(color, is_filled)
        self.width = width

    def describe(self):
        print("This is a square.")
        print("Area:", self.width ** 2)


class Triangle(Shape):
    def __init__(self, color, is_filled, width, height):
        super().__init__(color, is_filled)
        self.width = width
        self.height = height

    def describe(self):
        print("This is a triangle.")
        print("Area:", 0.5 * self.width * self.height)


circle = Circle("golden", True, 5)
square = Square("blue", False, 4)
triangle = Triangle("red", True, 6, 8)


shapes = [circle, square, triangle]

for shape in shapes:
    shape.describe()
    print("Color:", shape.color)
    print("Filled:", shape.is_filled)
    shape.check_color()
    print()
