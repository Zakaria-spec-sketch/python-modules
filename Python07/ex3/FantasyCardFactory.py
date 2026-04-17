import random
from enum import Enum
from typing import Dict
from .CardFactory import CardFactory


class CardType(Enum):
    CREATURE = "creature"
    SPELL = "spell"
    ARTIFACT = "artifact"


class SimpleCard:
    def __init__(self, name: str, power: int):
        self.name = name
        self.power = power

    def __repr__(self):
        return f"{self.name} ({self.power})"


class FantasyCardFactory(CardFactory):

    def __init__(self):
        self.creatures = ["Fire Dragon", "Goblin Warrior"]
        self.spells = ["Lightning Bolt", "Fireball"]
        self.artifacts = ["Mana Ring", "Crystal Staff"]

    def create_creature(self, name_or_power=None):
        name = name_or_power if isinstance(
            name_or_power, str) else random.choice(self.creatures)
        power = random.randint(2, 6)
        return SimpleCard(name, power)

    def create_spell(self, name_or_power=None):
        name = name_or_power if isinstance(name_or_power,
                                           str) else random.choice(self.spells)
        power = random.randint(2, 5)
        return SimpleCard(name, power)

    def create_artifact(self, name_or_power=None):
        name = name_or_power if isinstance(
            name_or_power, str) else random.choice(self.artifacts)
        power = random.randint(1, 3)
        return SimpleCard(name, power)

    def create_themed_deck(self, size: int) -> Dict:
        deck = []

        for _ in range(size):
            card_type = random.choice(list(CardType))

            if card_type == CardType.CREATURE:
                deck.append(self.create_creature())
            elif card_type == CardType.SPELL:
                deck.append(self.create_spell())
            else:
                deck.append(self.create_artifact())

        return {"deck": deck}

    def get_supported_types(self) -> Dict:
        return {
            "creatures": ["dragon", "goblin"],
            "spells": ["fireball"],
            "artifacts": ["mana_ring"]
        }
