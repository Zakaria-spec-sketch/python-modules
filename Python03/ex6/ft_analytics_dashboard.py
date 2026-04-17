def main() -> None:
    print("=== Game Analytics Dashboard ===\n")

    players = ["alice", "bob", "charlie", "diana"]

    scores = {
        "alice": 2300,
        "bob": 1800,
        "charlie": 2150,
        "diana": 2050
    }

    achievements = {
        "alice": ["first_kill", "level_10", "boss_slayer",
                  "explorer", "veteran"],
        "bob": ["first_kill", "explorer", "trader"],
        "charlie": ["first_kill", "boss_slayer",
                    "explorer", "veteran", "arena_master", "collector"],
        "diana": ["first_kill"]
    }

    regions = {
        "alice": "north",
        "bob": "east",
        "charlie": "central",
        "diana": "north"
    }

    print("=== List Comprehension Examples ===")

    high_scorers = [p for p in players if scores[p] > 2000]
    doubled_scores = [scores[p] * 2 for p in players]
    active_players = [p for p in players if len(achievements[p]) >= 3]

    print("High scorers (>2000):", high_scorers)
    print("Scores doubled:", doubled_scores)
    print("Active players:", active_players)

    print("\n=== Dict Comprehension Examples ===")

    player_scores = {p: scores[p] for p in players}

    score_categories = {
        "high": len([p for p in players if scores[p] >= 2100]),
        "medium": len([p for p in players if scores[p] >= 1900
                       and scores[p] < 2100]),
        "low": len([p for p in players if scores[p] < 1900])
    }

    achievement_counts = {p: len(achievements[p]) for p in players}

    print("Player scores:", player_scores)
    print("Score categories:", score_categories)
    print("Achievement counts:", achievement_counts)

    print("\n=== Set Comprehension Examples ===")

    unique_players = {p for p in players}

    unique_achievements = {
        achievement
        for player in players
        for achievement in achievements[player]
    }

    active_regions = {regions[p] for p in players}

    print("Unique players:", unique_players)
    print("Unique achievements:", unique_achievements)
    print("Active regions:", active_regions)

    print("\n=== Combined Analysis ===")

    total_players = len(players)
    total_unique_achievements = len(unique_achievements)

    score_list = [scores[p] for p in players]
    average_score = sum(score_list) / total_players

    highest_score = max(score_list)
    top_player_list = [p for p in players if scores[p] == highest_score]
    top_player = top_player_list[0]

    print("Total players:", total_players)
    print("Total unique achievements:", total_unique_achievements)
    print("Average score:", average_score)
    print(f"Top performer: {top_player} ({scores[top_player]} "
          f"points, {len(achievements[top_player])} achievements)")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
