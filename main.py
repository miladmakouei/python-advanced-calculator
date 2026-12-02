
def show_menu():
    print("\n" + "=" * 35)
    print("       ADVANCED CALCULATOR")
    print("=" * 35)
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (**)")
    print("6. Square Root")
    print("7. Percentage")
    print("8. Average")
    print("0. Exit")
    print("=" * 35)


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a number.")


def calculate():
    while True:
        show_menu()

        choice = input("Select an operation: ").strip()

        if choice == "0":
            print("Calculator closed.")
            break

        if choice not in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            print("Invalid option. Try again.")
            continue

        if choice == "6":
            number = get_number("Enter a number: ")

            if number < 0:
                print("Square root of a negative number is not supported.")
                continue

            result = number ** 0.5
            print(f"Result: {result:g}")
            continue

        if choice == "8":
            numbers = input(
                "Enter numbers separated by spaces: "
            ).split()

            try:
                values = [float(number) for number in numbers]

                if not values:
                    print("Please enter at least one number.")
                    continue

                result = sum(values) / len(values)
                print(f"Average: {result:g}")

            except ValueError:
                print("Invalid input. Enter numbers only.")

            continue

        first = get_number("Enter the first number: ")

        if choice == "7":
            second = get_number("Enter the percentage: ")
            result = first * second / 100
            print(f"Result: {result:g}")
            continue

        second = get_number("Enter the second number: ")

        if choice == "1":
            result = first + second

        elif choice == "2":
            result = first - second

        elif choice == "3":
            result = first * second

        elif choice == "4":
            if second == 0:
                print("Error: Division by zero is not allowed.")
                continue
            result = first / second

        elif choice == "5":
            result = first ** second

        print(f"Result: {result:g}")


if __name__ == "__main__":
    calculate()
