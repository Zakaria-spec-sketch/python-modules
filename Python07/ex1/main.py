import random
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck


def main():
    print("=== DataDeck Deck Builder ===")
    print("Building deck with different card types...")

    dragon = CreatureCard(name="Fire Dragon", cost=5, rarity="Legendary",
                          attack=7, health=5)
    bolt = SpellCard(name="Lightning Bolt", cost=3, rarity="Common",
                     effect_type="damage")
    crystal = ArtifactCard(name="Mana Crystal", cost=2, rarity="Uncommon",
                           durability=5, effect="+1 mana per turn")

    deck = Deck()
    deck.add_card(dragon)
    deck.add_card(bolt)
    deck.add_card(crystal)

    print(f"Deck stats: {deck.get_deck_stats()}")

    random.seed(42)
    deck.shuffle()

    deck_ordered = Deck()
    deck_ordered.add_card(bolt)
    deck_ordered.add_card(crystal)
    deck_ordered.add_card(dragon)

    print("\nDrawing and playing cards:")
    for _ in range(3):
        card = deck_ordered.draw_card()
        print(f"Drew: {card.name} ({card.type})")
        print(f"Play result: {card.play({})}\n")

    print("Polymorphism in action: Same interface, "
          "different card behaviors!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
