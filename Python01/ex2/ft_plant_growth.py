class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.myage = age

    def grow(self) -> None:
        self.height = self.height + 1

    def age(self) -> None:
        self.myage = self.myage + 1

    def afficher(self) -> None:
        print(self.name, ":", self.height, "cm,", self.myage, "days old")


if __name__ == "__main__":
    p1: Plant = Plant("Rose", 25, 30)

    print("=== Day 1 ===")
    p1.afficher()

    initial_height = p1.height

    for i in range(6):
        p1.grow()
        p1.age()

    print("=== Day 7 ===")
    p1.afficher()
    print(f"Growth this week: +{p1.height - initial_height}cm")
