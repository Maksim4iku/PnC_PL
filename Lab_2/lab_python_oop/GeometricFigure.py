from abc import ABC, abstractmethod


class GeometricFigure(ABC):
    name = "Геометрическая фигура"

    @classmethod
    def get_name(cls):
        return cls.name

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def __repr__(self):
        pass
