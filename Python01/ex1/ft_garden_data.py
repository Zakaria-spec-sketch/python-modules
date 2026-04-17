class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")

    p1: Plant = Plant("Rose", 25, 30)
    p2: Plant = Plant("Sunflower", 80, 45)
    p3: Plant = Plant("Cactus", 15, 120)

    plants: list[Plant] = [p1, p2, p3]

    for i in range(3):
        print(
            f"{plants[i].name}: {plants[i].height}cm, "
            f"{plants[i].age} days old"
        )
