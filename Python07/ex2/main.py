from ex2.EliteCard import EliteCard


def main():
    print("=== DataDeck Ability System ===")

    warrior = EliteCard(
        name="Arcane Warrior",
        cost=6,
        rarity="Legendary",
        attack_power=5,
        defense=3,
        mana=4,
    )

    print("EliteCard capabilities:")
    print(f"  - Card: {['play', 'get_card_info', 'is_playable']}")
    print(f"  - Combatable: {['attack', 'defend', 'get_combat_stats']}")
    print(f"  - Magical: {['cast_spell', 'channel_mana', 'get_magic_stats']}")

    print(f"\nPlaying {warrior.name} (Elite Card):")

    print("\nCombat phase:")

    class _Target:
        def __init__(self, name):
            self.name = name

    enemy = _Target("Enemy")
    print(f"  Attack result: {warrior.attack(enemy)}")
    print(f"  Defense result: {warrior.defend(5)}")

    print("\nMagic phase:")
    targets = [_Target("Enemy1"), _Target("Enemy2")]
    print(f"  Spell cast: {warrior.cast_spell('Fireball', targets)}")
    print(f"  Mana channel: {warrior.channel_mana(3)}")

    print("\nMultiple interface implementation successful!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
