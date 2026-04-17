import math


def distance_3d(p1: tuple[int, int, int], p2: tuple[int, int, int]) -> float:
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    return math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)


def parse_coordinates(coord_string: str) -> tuple[int, int, int]:
    try:
        parts = coord_string.split(",")
        if len(parts) != 3:
            raise ValueError("Must provide exactly 3 values")
        x, y, z = int(parts[0]), int(parts[1]), int(parts[2])
        return (x, y, z)
    except ValueError as e:
        unpacking, = e.args
        print(f"Error parsing coordinates: {unpacking}")
        print(f"Error details - Type: {e.__class__.__name__}, Args: {e.args}")
        return None


def main() -> None:
    print("=== Game Coordinate System ===\n")

    position = (10, 20, 5)
    print("Position created:", position)
    origin = (0, 0, 0)
    print(f"Distance from {origin} to {position}: "
          f"{distance_3d(origin, position):.2f}")
    print()

    coord_str = "3,4,0"
    print(f"Parsing coordinates: '{coord_str}")
    parsed = parse_coordinates(coord_str)
    if parsed:
        print("Parsed position:", parsed)
        print(f"Distance from {origin} to {parsed}:"
              f" {distance_3d(origin, parsed)}")
        print()

    invalid_str = "abc,def,ghi"
    print(f"Parsing invalid coordinates: '{invalid_str}'")
    parse_coordinates(invalid_str)
    print()

    if parsed:
        x, y, z = parsed
        print("Unpacking demonstration:")
        print(f"Player at x={x}, y={y}, z={z}")
        print(f"Coordinates: X={x}, Y={y}, Z={z}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
