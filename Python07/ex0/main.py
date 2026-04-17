from ex0.CreatureCard import CreatureCard


def main():
    print("=== DataDeck Card Foundation ===")
    print("Testing Abstract Base Class Design:\n")

    dragon = CreatureCard(name="Fire Dragon", cost=5, rarity="Legendary",
                          attack=7, health=5)
    goblin = CreatureCard(name="Goblin Warrior", cost=2, rarity="Common",
                          attack=2, health=1)

    print("CreatureCard Info:")
    print(dragon.get_card_info())
    available_mana: int = 6
    print(f"\nPlaying {dragon.name} with {available_mana} mana available:")
    print(f"Playable: {dragon.is_playable(available_mana)}")
    print(f"Play result: {dragon.play({})}")

    print(f"\n{dragon.name} attacks {goblin.name}:")
    print(f"Attack result: {dragon.attack_target(goblin)}")
    available_mana = 3
    print(f"\nTesting insufficient mana ({available_mana} available):")
    print(f"Playable: {dragon.is_playable(available_mana)}")

    print("\nAbstract pattern successfully demonstrated!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("ERROR:", e)
