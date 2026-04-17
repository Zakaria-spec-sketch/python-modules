class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def check_plant(name: str, age: int) -> None:
    if age > 20:
        raise PlantError(f"The {name} plant is wilting!")


def check_water(waterlevel: int) -> None:
    if waterlevel < 2:
        raise WaterError("Not enough water in the tank!")


def test_custom_errors(var: str, name: str, age: int, waterlevel: int) -> None:
    try:
        try:
            if var == "Plant":
                print("Testing PlantError...")
                check_plant(name, age)
        except PlantError as e:
            print(f"Caught PlantError: {e}")

        try:
            if var == "Water":
                print("Testing WaterError...")
                check_water(waterlevel)
        except WaterError as e:
            print(f"Caught WaterError: {e}")

        if var == "all":
            print("Testing catching all garden errors...")

            try:
                check_plant(name, age)
            except GardenError as e:
                print(f"Caught a garden error: {e}")

            try:
                check_water(waterlevel)
            except GardenError as e:
                print(f"Caught a garden error: {e}")
    except Exception as e:
        print(f"Caught exception: {e}")


if __name__ == "__main__":
    try:
        print("=== Custom Garden Errors Demo ===\n")

        test_custom_errors("Plant", "tomato", 25, 0)
        print()

        test_custom_errors("Water", "tomato", 10, 1)
        print()

        test_custom_errors("all", "tomato", 25, 1)
        print()

        print("All custom error types work correctly!")
    except Exception as e:
        print("Error has happened :", e)
