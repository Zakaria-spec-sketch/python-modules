def main() -> None:
    alice_achievements = set(['first_kill', 'level_10', 'treasure_hunter',
                              'speed_demon'])
    bob_achievements = set(['first_kill', 'level_10', 'boss_slayer',
                            'collector'])
    charlie_achievements = set(['level_10', 'treasure_hunter', 'boss_slayer',
                                'speed_demon', 'perfectionist'])

    print("=== Achievement Tracker System ===\n")
    print("Player alice achievements:", alice_achievements)
    print("Player bob achievements:", bob_achievements)
    print("Player charlie achievements:", charlie_achievements)

    all_achievements = (
        alice_achievements
        .union(bob_achievements)
        .union(charlie_achievements)
    )

    common_to_all = (
        alice_achievements
        .intersection(bob_achievements)
        .intersection(charlie_achievements)
    )

    rare_achievements = (
                alice_achievements.difference(
                    bob_achievements.union(charlie_achievements)
                )
                .union(
                    bob_achievements.difference(
                          alice_achievements.union(charlie_achievements)
                    )
                )
                .union(
                    charlie_achievements.difference(
                         alice_achievements.union(bob_achievements)
                    )
                )
    )

    alice_vs_bob_common = alice_achievements.intersection(bob_achievements)
    alice_unique = alice_achievements.difference(
        bob_achievements
    )

    bob_unique = bob_achievements.difference(
        alice_achievements
    )

    print("\n=== Achievement Analytics ===")
    print("All unique achievements:", all_achievements)
    print("Total unique achievements:", len(all_achievements))
    print()
    print("Common to all players:", common_to_all)
    print("Rare achievements (1 player):", rare_achievements)
    print()
    print("Alice vs Bob common:", alice_vs_bob_common)
    print("Alice unique:", alice_unique)
    print("Bob unique:", bob_unique)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Errror:", e)
