import drawLib as lib
from svgwrite import Drawing


def show_choices() -> None:
    print("Options:\n1 - Draw square\n2 - Draw circle\n3 - Save svg\n0 - Exit")
    return None


def ask_choice() -> int:
    try:
        return int(input("Your choice: "))
    except ValueError:
        return -1


def main() -> None:
    print("Program starting.")
    dwg = Drawing()
    while True:
        show_choices()
        choice = ask_choice()
        if choice == 1:
            lib.drawSquare(dwg)
        elif choice == 2:
            lib.drawCircle(dwg)
        elif choice == 3:
            lib.saveSvg(dwg)
        elif choice == 0:
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown choice!")
        print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
