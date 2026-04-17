from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform


def main():
    print("=== DataDeck Tournament Platform ===\n")

    platform = TournamentPlatform()

    print("Registering Tournament Cards...")

    dragon = TournamentCard("Fire Dragon", power=5, rating=1200)
    wizard = TournamentCard("Ice Wizard", power=4, rating=1150)

    dragon_id = platform.register_card(dragon)
    wizard_id = platform.register_card(wizard)

    for card_id, card in [(dragon_id, dragon), (wizard_id, wizard)]:
        stats = card.get_tournament_stats()
        print(f"{card.name} (ID: {card_id}):")
        print(f"  - Interfaces: {stats['interfaces']}")
        print(f"  - Rating: {card.rating}")
        print(f"  - Record: {card.wins}-{card.losses}")

    print("\nCreating tournament match...")
    result = platform.create_match(dragon_id, wizard_id)
    print(f"Match result: {result}")

    print("\nTournament Leaderboard:")
    for entry in platform.get_leaderboard():
        print(f"  {entry['position']}. {entry['name']} - "
              f"Rating: {entry['rating']} ({entry['record']})")

    print("\nPlatform Report:")
    print(platform.generate_tournament_report())

    print("\n=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
