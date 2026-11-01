from GeometricFigure import GeometricFigure
from FigureColor import FigureColor


class Rectangle(GeometricFigure):
    name = "Прямоугольник"

    def __init__(self, width, height, color="white"):
        if width <= 0 or height <= 0:
            raise ValueError("Ширина и высота должны быть положительными")

        self.width = width
        self.height = height
        self.figure_color = FigureColor(color)

    def area(self):
        return self.width * self.height

    @property
    def color(self):
        return self.figure_color.color

    @color.setter
    def color(self, value):
        self.figure_color.color = value

    def __repr__(self):
        return "{name} {w}×{h}, цвет: {color}, площадь: {area:.2f}".format(
            name=self.get_name(),
            w=self.width,
            h=self.height,
            color=self.figure_color.color,
            area=self.area(),
        )
