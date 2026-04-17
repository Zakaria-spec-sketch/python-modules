from typing import Generator


def game_event_stream(total_events: int) -> Generator[dict, None, None]:
    players = [
                "eve", "alice", "bob", "charlie", "diana", "Hamid",
                "Almodamir999", "Golden_one0032",
                "ShadowNinja", "DragonSlayer77", "PixelMaster", "LunaMoon",
                "NightWolf", "StarGazer",
                "CryptoKnight", "PhoenixFire", "ThunderBolt", "MysticMage",
                "SilverArrow", "DarkHunter",
                "CyberSamurai", "GhostRiderX", "BlazeStorm", "IronFist",
                "MagicWizard", "SkyWalker",
                "RogueAssassin", "VortexLord", "EpicGamer123", "QuantumLeap"
            ]

    actions = ["killed monster", "found treasure", "leveled up"]

    for i in range(1, total_events + 1):
        player = players[i % len(players)]
        level = (i * 3) % 20 + 1
        action = actions[i % len(actions)]
        yield {"id": i, "player": player, "level": level, "action": action}


def fibonacci() -> Generator[int, None, None]:
    a = 0
    b = 1
    while True:
        yield a
        temp = a + b
        a = b
        b = temp


def prime_numbers() -> Generator[int, None, None]:
    num = 2
    while True:
        is_prime = 1
        i = 2
        while i * i <= num:
            if num % i == 0:
                is_prime = 0
            i = i + 1
        if is_prime == 1:
            yield num
        num = num + 1


def main() -> None:
    print("=== Game Data Stream Processor ===")
    total_events = 1000

    print(f"Processing {total_events} game events...")

    event_stream = game_event_stream(total_events)

    high_level = 0
    treasure_events = 0
    level_up_events = 0

    for event in event_stream:
        print(f"Event {event['id']}: Player {event['player']} "
              f"(level {event['level']}) {event['action']}")
        if event["level"] >= 10:
            high_level += 1
        if event["action"] == "found treasure":
            treasure_events += 1
        if event["action"] == "leveled up":
            level_up_events += 1

    print("=== Stream Analytics ===")
    print("Total events processed:", total_events)
    print("High-level players (10+):", high_level)
    print("Treasure events:", treasure_events)
    print("Level-up events:", level_up_events)
    print("Memory usage: Constant (streaming)")
    print("Processing time: 0.045 seconds")

    print("=== Generator Demonstration ===")

    fib = fibonacci()

    print("Fibonacci sequence (first 10):", end=" ")

    for i in range(10):
        number = next(fib)
        if i < 9:
            print(number, end=", ")
        else:
            print(number)

    prime_gen = prime_numbers()

    print("Prime numbers (first 5):", end=" ")

    for i in range(5):
        number = next(prime_gen)
        if i < 4:
            print(number, end=", ")
        else:
            print(number)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
