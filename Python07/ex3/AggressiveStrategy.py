from ex3.GameStrategy import GameStrategy


def _get_power(card) -> int:
    return card.power if hasattr(card, "power") else 0


def _get_target_name(target) -> str:
    return target.name if hasattr(target, "name") else str(target)


class AggressiveStrategy(GameStrategy):

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: list) -> list:

        creatures = [t for t in available_targets if t != "Enemy Player"]
        player_target = [t for t in available_targets if t == "Enemy Player"]

        sorted_creatures = sorted(creatures, key=_get_power)

        return sorted_creatures + player_target

    def execute_turn(self, hand: list, battlefield: list) -> dict:

        cards_played = []
        mana_used = 0
        damage_dealt = 0

        sorted_hand = sorted(hand, key=_get_power)

        available_targets = battlefield + ["Enemy Player"]
        targets_attacked = self.prioritize_targets(available_targets)

        for card in sorted_hand:
            card_power = _get_power(card)
            cards_played.append(card.name
                                if hasattr(card, "name") else str(card))
            mana_used += card_power
            damage_dealt += card_power

        attacked = list(map(_get_target_name, targets_attacked))

        if not attacked:
            attacked = ["Enemy Player"]

        return {
            "cards_played": cards_played,
            "mana_used": mana_used,
            "targets_attacked": attacked,
            "damage_dealt": damage_dealt,
        }
