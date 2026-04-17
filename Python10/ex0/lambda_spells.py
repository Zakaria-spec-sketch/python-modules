def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda a: a['power'], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda m: m['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: f"* {s} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    return {
        'max_power': max(mages, key=lambda m: m['power'])['power'],
        'min_power': min(mages, key=lambda m: m['power'])['power'],
        'avg_power': round(
            sum(map(lambda m: m['power'], mages)) / len(mages), 2
        ),
    }


if __name__ == "__main__":
    try:
        artifacts = [
            {'name': 'Crystal Orb', 'power': 85, 'type': 'orb'},
            {'name': 'Fire Staff', 'power': 92, 'type': 'staff'},
            {'name': 'Shadow Blade', 'power': 78, 'type': 'blade'},
        ]
        print("\nTesting artifact sorter...")
        sorted_artifacts = artifact_sorter(artifacts)
        first = sorted_artifacts[0]
        second = sorted_artifacts[1]
        print(
            f"{first['name']} ({first['power']} power)"
            f" comes before"
            f" {second['name']} ({second['power']} power)"
        )

        print("\nTesting spell transformer...")
        spells = ['fireball', 'heal', 'shield']
        print(*spell_transformer(spells))
    except Exception as e:
        print("Error:", e)
