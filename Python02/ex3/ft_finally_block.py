def water_plants(plant_list: list[str]) -> None:
    try:
        a = 1
        print("Opening watering system")
        if plant_list.__class__.__name__ != "list":
            a = 0
            raise TypeError("Plant_list must be a list")

        for plant in plant_list:
            if (plant is None
               or plant == "" or plant.__class__.__name__ != "str"):
                a = 0
                raise TypeError(f"Error: Cannot water {plant}"
                                f" - invalid plant!")
            print(f"Watering {plant}")
    except TypeError as e:
        print(e)
    finally:
        print("Closing watering system (cleanup)")
        if (a == 1):
            print("Watering completed successfully!")


def test_watering_system() -> None:
    print("=== Garden Watering System ===\n")
    print("Testing normal watering...")
    T = ["tomato", "lettuce", "carrots"]
    water_plants(T)
    print()
    print("Testing with error...")
    L = ["tomato", None]
    water_plants(L)
    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    try:
        test_watering_system()
    except Exception as e:
        print("Error has happened :", e)
