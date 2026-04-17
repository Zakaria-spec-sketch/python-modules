from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):

    def __init__(self, name: str, power: int, card_type: str = "creature",
                 rating: int = 1200):

        self.name = name
        self.power = power
        self.card_type = card_type
        self.wins = 0
        self.losses = 0
        self.rating = rating

    # --- Card interface ---

    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self.name,
            "power": self.power,
            "game_state": game_state
        }

    def get_card_info(self) -> dict:
        return {
            "name": self.name,
            "power": self.power,
            "type": self.card_type
        }

    # --- Combatable interface ---

    def attack(self, target) -> dict:
        damage = self.power
        return {
            "attacker": self.name,
            "target": target.name,
            "damage": damage,
            "attacker_power": self.power,
            "target_power": target.power
        }

    def defend(self, incoming_damage: int) -> dict:
        survived = self.power >= incoming_damage
        return {
            "defender": self.name,
            "incoming_damage": incoming_damage,
            "survived": survived
        }

    def get_combat_stats(self) -> dict:
        return {
            "name": self.name,
            "power": self.power,
            "wins": self.wins,
            "losses": self.losses
        }

    # --- Rankable interface ---

    def calculate_rating(self) -> int:
        self.rating = self.rating + (self.wins * 16) - (self.losses * 16)
        return self.rating

    def update_wins(self, wins: int) -> None:
        self.wins += wins
        self.calculate_rating()

    def update_losses(self, losses: int) -> None:
        self.losses += losses
        self.calculate_rating()

    def get_rank_info(self) -> dict:
        return {
            "name": self.name,
            "rating": self.rating,
            "wins": self.wins,
            "losses": self.losses,
            "record": f"{self.wins}-{self.losses}"
        }

    # --- Tournament ---

    def get_tournament_stats(self) -> dict:
        return {
            "name": self.name,
            "power": self.power,
            "rating": self.rating,
            "wins": self.wins,
            "losses": self.losses,
            "interfaces": ["Card", "Combatable", "Rankable"]
        }

    def __repr__(self):
        return f"{self.name} (power={self.power}, rating={self.rating})"
