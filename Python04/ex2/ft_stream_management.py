import sys


def main() -> None:
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")

    archivist_id: str = input("Input Stream active. Enter archivist ID: ")
    status_report: str = input("Input Stream active. Enter status report: ")

    print(
        f"\n[STANDARD] Archive status from {archivist_id}: {status_report}",
        file=sys.stdout
    )

    print(
        "[ALERT] System diagnostic: Communication channels verified",
        file=sys.stderr
    )

    print("[STANDARD] Data transmission complete", file=sys.stdout)

    print("\nThree-channel communication test successful.", file=sys.stdout)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[ALERT] Transmission interrupted by user.")
    except Exception as e:
        print("Error:", e)
