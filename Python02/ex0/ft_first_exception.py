def check_temperature(temp_str: str) -> int:
    print("Testing temperature:", temp_str)
    try:
        a = int(temp_str)
    except ValueError:
        raise ValueError(f"'{temp_str}' is not a valid number")
    if a < 0:
        raise ValueError(f"{a}°C is too cold for plants (min 0°C)")
    if a > 40:
        raise ValueError(f"{a}°C is too hot for plants (max 40°C)")
    return a


def test_temperature_input() -> None:
    print("=== Garden Temperature Checker ===\n")
    temps = ["25", "abc", "100", "-50"]

    for temp in temps:
        try:
            result = check_temperature(temp)
            print(f"Temperature {result}°C is perfect for plants!")
        except ValueError as e:
            print(f"Error: {e}")
        print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    try:
        test_temperature_input()
    except Exception as e:
        print("Error has happened :", e)
