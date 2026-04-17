class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    var: str = "Flower"

    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color

    def display(self) -> None:
        print(
            f"{self.name} (Flower): {self.height}cm, "
            f"{self.age} days, {self.color} color"
        )

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    var: str = "Tree"

    def __init__(self, name: str, height: int, age: int, trunk_diameter: int
                 ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def display(self) -> None:
        print(
            f"{self.name} (Tree): {self.height}cm, "
            f"{self.age} days, {self.trunk_diameter}cm diameter"
        )

    def produce_shade(self) -> None:
        shade = int(self.trunk_diameter * 1.56)
        print(f"{self.name} provides {shade} square meters of shade")


class Vegetable(Plant):
    var: str = "Vegetable"

    def __init__(self, name: str, height: int, age: int, harvest_season: str,
                 nutritional_value: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def display(self) -> None:
        print(
            f"{self.name} (Vegetable): {self.height}cm, "
            f"{self.age} days, {self.harvest_season} harvest"
        )

    def nutrition(self) -> None:
        print(f"{self.name} is {self.nutritional_value}")


def handle_plant(plant: Plant) -> None:

    plant.display()

    if plant.var == "Flower":
        plant.bloom()
    elif plant.var == "Tree":
        plant.produce_shade()
    elif plant.var == "Vegetable":
        plant.nutrition()


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    plants = [
        Flower("Rose", 25, 30, "red"),
        Flower("Lily", 32, 27, "pink"),
        Tree("Oak", 500, 1825, 50),
        Tree("Pine", 600, 2000, 60),
        Vegetable("Tomato", 80, 90, "summer", "rich in vitamin C"),
        Vegetable("Carrot", 30, 70, "winter", "rich in vitamine A")
    ]

    for plant in plants:
        print()
        handle_plant(plant)
