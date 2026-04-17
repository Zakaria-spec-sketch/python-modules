from ex0.Card import Card


class ArtifactCard (Card):
    def __init__(self, name: str, cost: int, rarity: str, durability: int,
                 effect: str):
        super().__init__(name, cost, rarity)
        self.type = "Artifact"
        self.durability = durability
        self.effect = effect

    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Permanent: +1 mana per turn",
        }

    def activate_ability(self) -> dict:
        if self.durability <= 0:
            return {
                "artifact": self.name,
                "activated": False,
                "reason": "No durability remaining",
            }
        self.durability -= 1
        return {
            "artifact": self.name,
            "effect": self.effect,
            "activated": True,
            "durability_remaining": self.durability,
        }
