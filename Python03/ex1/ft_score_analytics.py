import sys


def main() -> None:
    argc = len(sys.argv)
    argv = sys.argv

    print("=== Player Score Analytics ===")

    if argc == 1:
        print("No scores provided. Usage: python3 "
              "ft_score_analytics.py <score1> <score2> ...")
        return

    L: list[int] = []
    i = 1

    while i < argc:
        try:
            L.append(int(argv[i]))
        except ValueError:
            print(f"oops, I typed '{argv[i]}' instead of '1000'")
        i += 1

    if not L:
        print("No valid scores provided.")
        return

    print("Scores processed:", L)
    print("Total players:", len(L))
    print("Total score:", sum(L))
    print("Average score:", sum(L) / len(L))
    print("High score:", max(L))
    print("Low score:", min(L))
    print("Score range:", max(L) - min(L))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
