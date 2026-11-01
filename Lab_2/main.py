import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent / "lab_python_oop"))

from Rectangle import Rectangle
from Circle import Circle
from Square import Square

from colorama import Fore, Style, init

N = 23

def main():
    init(autoreset=True)
    rectangle = Rectangle(N, N, "синий")
    circle = Circle(N, "зелёный")
    square = Square(N, "красный")

    print(Fore.BLUE + "-" * 60)
    print(Fore.BLUE + f"Вариант N = {N}")
    print(Fore.BLUE + "-" * 60 + Style.RESET_ALL)

    for figure in (rectangle, circle, square):
        print(repr(figure))
        print(f"  Имя класса:      {figure.get_name()}")
        print(f"  Поле класса:     {figure.name}")
        print(f"  Цвет:            {figure.color}")
        print(f"  Площадь:         {figure.area():.2f}")
        print("-" * 60)

    print(Fore.GREEN + "Проверка пакета colorama:")
    print(Fore.YELLOW + "  Этот текст выведен с помощью Fore.YELLOW")
    print(Style.BRIGHT + Fore.RED + "  Этот текст — ярко-красный")

    return 0


if __name__ == "__main__":
    sys.exit(main())
