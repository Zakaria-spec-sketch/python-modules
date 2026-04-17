class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class GardenManager():
    def __init__(self) -> None:
        self.plants: list[str] = []
        self.water: list[int] = []
        self.sun: list[int] = []
        self.water_tank: int = 10

    def add_plant(self, plant: str, water: int, sun: int) -> None:
        try:
            if plant == "":
                raise PlantError("Plant name cannot be empty!")
            if plant.__class__.__name__ != "str":
                raise PlantError("Plant name has a wrong tupe")
            if water.__class__.__name__ != "int":
                raise WaterError(f"Invalid water value for "
                                 f"{plant}: must be a number")
            if sun.__class__.__name__ != "int":
                raise GardenError(f"Invalid sun value for {plant}: "
                                  f"must be a number")
            self.plants += [plant]
            self.water += [water]
            self.sun += [sun]
            print(f"Added {plant} successfully")
        except GardenError as e:
            print(f"Error adding plant: {e}")

    def water_plants(self, verbose=True) -> None:
        if verbose:
            print("Watering plants...")
            print("Opening watering system")
        try:
            if self.water_tank <= 0:
                raise WaterError("Not enough water in tank")
            for plant in self.plants:
                print(f"Watering {plant} - success")
                self.water_tank -= 1
        except GardenError as e:
            print(f"Caught GardenError: {e}")
        finally:
            if verbose:
                print("Closing watering system (cleanup)")

    def check_plant_health(self) -> None:
        print("Checking plant health...")
        for i in range(len(self.plants)):
            try:
                if self.water[i] > 10:
                    raise WaterError(f"Error checking {self.plants[i]}: Water "
                                     f"level {self.water[i]} is too"
                                     f" high (max 10)")
                if self.water[i] < 1:
                    raise WaterError(f"Error checking {self.plants[i]}: Water "
                                     f"level {self.water[i]} is too "
                                     f"low (min 1)")
                if self.sun[i] < 2:
                    raise GardenError(f"Error checking {self.plants[i]}:"
                                      f" Sunlight hours {self.sun[i]} is too "
                                      f"low (min 0)")
                if self.sun[i] > 12:
                    raise GardenError(f"Error checking {self.plants[i]}:"
                                      f" Sunlight hours {self.sun[i]} is too "
                                      f"high (max 12)")
                print(f"{self.plants[i]}: healthy (water: {self.water[i]},"
                      f" sun: {self.sun[i]})")
            except GardenError as e:
                print(e)
            except Exception as e:
                print(f"Unexpected error checking {self.plants[i]}: {e}")


def test_garden_management() -> None:
    print("=== Garden Management System ===\n")
    Garden = GardenManager()
    print("Adding plants to garden...")
    Garden.add_plant("tomato", 5, 8)
    Garden.add_plant("lettuce", 15, 3)
    Garden.add_plant("", 5, 2)
    print()
    Garden.water_plants()
    print()
    Garden.check_plant_health()
    print()
    print("Testing error recovery...")

    Garden.water_tank = 0
    Garden.water_plants(False)

    print("System recovered and continuing...")
    print()
    print("Garden management system test complete!")


if __name__ == "__main__":
    try:
        test_garden_management()
    except Exception as e:
        print("Error has happened :", e)
