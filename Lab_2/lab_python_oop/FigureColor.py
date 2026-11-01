class FigureColor:
    def __init__(self, color="white"):
        self._color = color

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Цвет должен быть непустой строкой")
        self._color = value

    @color.deleter
    def color(self):
        del self._color
