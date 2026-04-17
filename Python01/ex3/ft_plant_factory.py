class Plant():
    def __init__(
        self,
        name: str,
        starting_height: int,
        starting_age: int
    ) -> None:
        self.name = name
        self.age = starting_age
        self.height = starting_height

    def afficher(self) -> None:
        print(f"Created: {self.name} ({self.height}cm, {self.age} days)")


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    p1 = Plant("Rose", 25, 30)
    p2 = Plant("Oak", 200, 365)
    p3 = Plant("Cactus", 5, 90)
    p4 = Plant("Sunflower", 80, 45)
    p5 = Plant("Fern", 15, 120)
    plants = [p1, p2, p3, p4, p5]
    i = 0
    for plant in plants:
        plant.afficher()
        i = i + 1
    print()
    print("Total plants crated:", i)
