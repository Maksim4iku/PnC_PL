from Rectangle import Rectangle


class Square(Rectangle):
    name = "Квадрат"

    def __init__(self, side, color="white"):
        if side <= 0:
            raise ValueError("Сторона должна быть положительной")
        super().__init__(side, side, color)

    @property
    def side(self):
        return self.width

    @side.setter
    def side(self, value):
        if value <= 0:
            raise ValueError("Сторона должна быть положительной")
        self.width = value
        self.height = value

    def __repr__(self):
        return "{name} {s}×{s}, цвет: {color}, площадь: {area:.2f}".format(
            name=self.get_name(),
            s=self.side,
            color=self.figure_color.color,
            area=self.area(),
        )
