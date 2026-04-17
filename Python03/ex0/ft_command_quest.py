import sys


def main() -> None:
    argc = len(sys.argv)
    argv = sys.argv
    print("=== Command Quest ===")
    if argc == 1:
        print("No arguments provided!")
    print("Program name:", argv[0])
    if argc >= 2:
        print("Arguments received:", argc - 1)
        i = 1
        while (i < argc):
            print("Argument", i, ":", argv[i])
            i = i + 1

    print("Total arguments:", argc)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
