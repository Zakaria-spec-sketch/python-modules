class Plant:
    def __init__(self, name: str, height: int) -> None:
        self.name = name
        self.height = height
        self.kind: str = "regular"

    def grow(self, verbose: bool = True) -> int:
        self.height += 1
        if verbose:
            print(self.name, "grew 1cm")
        return 1


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)
        self.color = color
        self.blooming = True
        self.kind: str = "flowering"

    def description(self) -> str:
        return (
            self.name + ": " +
            str(self.height) + "cm, " +
            self.color + " flowers (blooming)"
        )


class PrizeFlower(FloweringPlant):
    def __init__(self, name: str, height: int, color: str, points: int
                 ) -> None:
        super().__init__(name, height, color)
        self.points = points
        self.kind = "prize"

    def description(self) -> str:
        return (
            self.name + ": " +
            str(self.height) + "cm, " +
            self.color + " flowers (blooming), " +
            "Prize points: " + str(self.points)
        )


class Garden:
    def __init__(self, owner: str) -> None:
        self.owner = owner
        self.plants: list[Plant] = []
        self.plant_count: int = 0
        self.total_growth: int = 0
        self.regular: int = 0
        self.flowering: int = 0
        self.prize: int = 0

    def add_plant(self, plant: Plant, verbose: bool = True) -> None:
        self.plants += [plant]
        self.plant_count += 1

        if plant.kind == "regular":
            self.regular += 1
        elif plant.kind == "flowering":
            self.flowering += 1
        else:
            self.prize += 1
        if verbose:
            print("Added", plant.name, "to", self.owner + "'s garden")

    def grow_all(self, verbose: bool = True) -> None:
        if verbose:
            print(self.owner, "is helping all plants grow...")
        for plant in self.plants:
            self.total_growth += plant.grow(verbose)

    def score(self) -> int:
        score: int = 0
        for plant in self.plants:
            score += plant.height
            if plant.kind == "prize":
                score += plant.points
        return score


class GardenManager:
    garden_total: int = 0

    class GardenStats:
        def validate_heights(garden) -> bool:
            for plant in garden.plants:
                if plant.height <= 0:
                    return False
            return True
        validate_heights = staticmethod(validate_heights)

    def __init__(self) -> None:
        self.gardens: dict[str, Garden] = {}

    def add_garden(self, garden: Garden) -> None:
        self.gardens[garden.owner] = garden
        GardenManager.garden_total += 1

    def create_garden_network(cls: "GardenManager") -> "GardenManager":
        return cls()
    create_garden_network = classmethod(create_garden_network)

    def total_gardens() -> int:
        return GardenManager.garden_total
    total_gardens = staticmethod(total_gardens)


def main():
    print("=== Garden Management System Demo ===")
    print()
    manager = GardenManager.create_garden_network()

    alice = Garden("Alice")
    bob = Garden("Bob")

    manager.add_garden(alice)
    manager.add_garden(bob)

    alice.add_plant(Plant("Oak Tree", 100))
    alice.add_plant(FloweringPlant("Rose", 25, "red"))
    alice.add_plant(PrizeFlower("Sunflower", 50, "yellow", 10))
    print()
    alice.grow_all()

    bob.add_plant(Plant("Oak Tree", 30), verbose=False)
    bob.add_plant(FloweringPlant("Rose", 25, "red"), verbose=False)
    bob.add_plant(PrizeFlower("Sunflower", 24, "yellow", 10), verbose=False)

    bob.grow_all(verbose=False)
    print()
    print("=== Alice's Garden Report ===")
    print("Plants in garden:")
    for plant in alice.plants:
        if plant.kind == "regular":
            print("-", plant.name + ":", str(plant.height) + "cm")
        elif plant.kind == "flowering":
            print("-", plant.description())
        else:
            print("-", plant.description())
    print()
    print(
        "Plants added:", alice.plant_count,
        ", Total growth:", str(alice.total_growth) + "cm"
    )

    print(
        "Plant types:",
        alice.regular, "regular,",
        alice.flowering, "flowering,",
        alice.prize, "prize flowers"
    )
    print()
    print(
        "Height validation test:",
        GardenManager.GardenStats.validate_heights(alice)
    )

    print(
        "Garden scores - Alice:",
        alice.score(),
        ", Bob:",
        bob.score()
    )

    print(
        "Total gardens managed:",
        GardenManager.total_gardens()
    )


if __name__ == "__main__":
    main()
