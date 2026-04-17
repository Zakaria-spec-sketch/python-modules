from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> tuple:
        return (spell1(target, power), spell2(target, power))
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def cast(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return cast


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence(target: str, power: int) -> list:
        return [spell(target, power) for spell in spells]
    return sequence


if __name__ == "__main__":
    try:
        def fireball(target: str, power: int) -> str:
            return f"Fireball hits {target}"

        def heal(target: str, power: int) -> str:
            return f"Heals {target}"

        def frostbolt(target: str, power: int) -> str:
            return f"Frostbolt freezes {target} for {power} dmg"

        def power_measure(target: str, power: int) -> str:
            return str(power)

        print("Testing spell combiner...")
        combined = spell_combiner(fireball, heal)
        r1, r2 = combined("Dragon", 10)
        print(f"Combined spell result: {r1}, {r2}")

        print("\nTesting power amplifier...")
        mega = power_amplifier(power_measure, 3)
        print(f"Original: {power_measure('Dragon', 10)}, "
              f"Amplified: {mega('Dragon', 10)}")

        print("\nTesting conditional caster...")
        is_enemy = lambda target, power: target == "Dragon"  # noqa: E731
        guarded = conditional_caster(is_enemy, fireball)
        print(f"Vs enemy: {guarded('Dragon', 20)}")
        print(f"Vs ally:  {guarded('Ally', 20)}")

        print("\nTesting spell sequence...")
        combo = spell_sequence([fireball, heal, frostbolt])
        for result in combo("Dragon", 15):
            print(result)
        print("\nTesting callable() built-in...")
        print(f"fireball is callable: {callable(fireball)}")
        print(f"42 is callable: {callable(42)}")
    except Exception as e:
        print("ERROR:", e)
