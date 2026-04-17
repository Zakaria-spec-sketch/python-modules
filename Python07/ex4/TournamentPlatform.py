from ex4.TournamentCard import TournamentCard


class TournamentPlatform:

    def __init__(self):
        self.cards = {}
        self.matches = []

    def register_card(self, card: TournamentCard) -> str:
        card_id = card.name.lower().replace(" ", "_") + "_001"
        self.cards[card_id] = card
        return card_id

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        card1 = self.cards[card1_id]
        card2 = self.cards[card2_id]

        if card1.power >= card2.power:
            winner_id = card1_id
            loser_id = card2_id
            winner = card1
            loser = card2
        else:
            winner_id = card2_id
            loser_id = card1_id
            winner = card2
            loser = card1

        winner.update_wins(1)
        loser.update_losses(1)

        result = {
            "winner": winner_id,
            "loser": loser_id,
            "winner_rating": winner.rating,
            "loser_rating": loser.rating
        }

        self.matches.append(result)
        return result

    def get_leaderboard(self) -> list:
        ranked = sorted(
            self.cards.items(),
            key=_by_rating,
            reverse=True
        )

        leaderboard = []
        for position, (card_id, card) in enumerate(ranked, start=1):
            leaderboard.append({
                "position": position,
                "card_id": card_id,
                "name": card.name,
                "rating": card.rating,
                "record": f"{card.wins}-{card.losses}"
            })

        return leaderboard

    def generate_tournament_report(self) -> dict:
        total_cards = len(self.cards)
        matches_played = len(self.matches)

        if total_cards == 0:
            avg_rating = 0
        else:
            total_rating = sum(card.rating for card in self.cards.values())
            avg_rating = total_rating // total_cards

        return {
            "total_cards": total_cards,
            "matches_played": matches_played,
            "avg_rating": avg_rating,
            "platform_status": "active"
        }


def _by_rating(item) -> int:
    card_id, card = item
    return card.rating
