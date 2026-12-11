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
            print("Insert square")
            left = int(input("- Left edge position: "))
            top = int(input("- Top edge position: "))
            side = int(input("- Side length: "))
            color = input("- Fill color: ")
            stroke = input("- Stroke color: ")
            lib.drawSquare(dwg, left, top, side, color, stroke)
        elif choice == 2:
            print("Insert circle")
            x = int(input("- Center X coord: "))
            y = int(input("- Center Y coord: "))
            radius = int(input("- Radius: "))
            color = input("- Fill color: ")
            stroke = input("- Stroke color: ")
            lib.drawCircle(dwg, x, y, radius, color, stroke)
        elif choice == 3:
            filename = input("Insert filename: ")
            print('Saving file to "{}"'.format(filename))
            proceed = input("Proceed (y/n)?: ").lower()
            if proceed == "y":
                lib.saveSvg(dwg, filename)
                print("Vector saved successfully!")
            elif proceed == "n":
                print("Vector saving cancelled!")
            else:
                print("Unknown choice!")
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
