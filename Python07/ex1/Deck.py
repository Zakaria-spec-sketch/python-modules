import random
from ex0.Card import Card


class Deck:

    def __init__(self) -> None:
        self._cards: list[Card] = []

    def add_card(self, card: Card) -> None:
        self._cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        for i, card in enumerate(self._cards):
            if card.name == card_name:
                self._cards.pop(i)
                return True
        return False

    def shuffle(self) -> None:
        random.shuffle(self._cards)

    def draw_card(self) -> Card:
        if not self._cards:
            raise IndexError("Cannot draw from an empty deck")
        return self._cards.pop(0)

    def get_deck_stats(self) -> dict:
        total = len(self._cards)
        counts = {"creatures": 0, "spells": 0, "artifacts": 0}
        total_cost = 0

        for card in self._cards:
            card_type = getattr(card, "type", "").lower()
            if card_type == "creature":
                counts["creatures"] += 1
            elif card_type == "spell":
                counts["spells"] += 1
            elif card_type == "artifact":
                counts["artifacts"] += 1
            total_cost += card.cost

        avg_cost = round(total_cost / total, 1) if total > 0 else 0.0

        return {
            "total_cards": total,
            "creatures": counts["creatures"],
            "spells": counts["spells"],
            "artifacts": counts["artifacts"],
            "avg_cost": avg_cost,
        }
