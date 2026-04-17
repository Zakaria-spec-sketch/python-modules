def garden_operations(var: str) -> None:
    if var == "ValueError":
        a = int("abc")

    if var == "ZeroDivisionError":
        a = 1
        a = a / 0

    if var == "FileNotFoundError":
        f = open("missing.txt", "r")
        f.close()

    if var == "KeyError":
        empty = {}
        empty['missing\\_plant'] += 1


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")

    try:
        print("Testing ValueError...")
        garden_operations("ValueError")
    except ValueError as e:
        print(f"Caught ValueError: {e}")
    print()

    try:
        print("Testing ZeroDivisionError...")
        garden_operations("ZeroDivisionError")
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}")
    print()

    try:
        print("Testing FileNotFoundError...")
        garden_operations("FileNotFoundError")
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: {e}")
    print()

    try:
        print("Testing KeyError...")
        garden_operations("KeyError")
    except KeyError as e:
        k = e.args[0]
        print(f"Caught KeyError: '{k}'")
    print()

    try:
        print("Testing multiple errors together...")
        garden_operations("ValueError")
        garden_operations("ZeroDivisionError")
        garden_operations("KeyError")
    except (ValueError, ZeroDivisionError, KeyError):
        print("Caught an error, but program continues!")

    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    try:
        test_error_types()
    except Exception as e:
        print("Error has happened :", e)
