from math import pi
from GeometricFigure import GeometricFigure
from FigureColor import FigureColor


class Circle(GeometricFigure):
    name = "Круг"

    def __init__(self, radius, color="white"):
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным")

        self.radius = radius
        self.figure_color = FigureColor(color)

    def area(self):
        return pi * self.radius ** 2

    @property
    def circumference(self):
        return 2 * pi * self.radius

    @property
    def color(self):
        return self.figure_color.color

    @color.setter
    def color(self, value):
        self.figure_color.color = value

    def __repr__(self):
        return "{name} R={r}, цвет: {color}, площадь: {area:.2f}".format(
            name=self.get_name(),
            r=self.radius,
            color=self.figure_color.color,
            area=self.area(),
        )