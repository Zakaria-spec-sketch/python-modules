def check_plant_health(plant_name: str, water_level: int,
                       sunlight_hours: int) -> str:
    if plant_name == "":
        raise ValueError("Plant name cannot be empty!")

    if water_level > 10:
        raise ValueError(f"Water level {water_level} is too high (max 10)")
    if water_level < 1:
        raise ValueError(f"Water level {water_level} is too low (min 1)")

    if sunlight_hours > 12:
        raise ValueError(f"Sunlight hours {sunlight_hours}"
                         f" is too high (max 12)")
    if sunlight_hours < 2:
        raise ValueError(f"Sunlight hours {sunlight_hours} is too low (min 2)")

    return f"Plant '{plant_name}' is healthy!"


def test_plant_checks() -> None:
    print("=== Garden Plant Health Checker ===\n")

    print("Testing good values...")
    try:
        print(check_plant_health("tomato", 3, 3))
    except ValueError as e:
        print("Error:", e)

    print("\nTesting empty plant name...")
    try:
        print(check_plant_health("", 3, 3))
    except ValueError as e:
        print("Error:", e)

    print("\nTesting bad water level...")
    try:
        print(check_plant_health("tomato", 15, 6))
    except ValueError as e:
        print("Error:", e)

    print("\nTesting bad sunlight hours...")
    try:
        print(check_plant_health("tomato", 6, 0))
    except ValueError as e:
        print("Error:", e)

    print("\nAll error raising tests completed!")


if __name__ == "__main__":
    try:
        test_plant_checks()
    except Exception as e:
        print("Error has happened :", e)
