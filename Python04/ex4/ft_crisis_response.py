def crisis_handler(filename: str) -> None:
    try:
        with open(filename, "r") as file:
            content = file.read()
            print(
                f"SUCCESS: Archive recovered - \"{content}\""
            )
            print("STATUS: Normal operations resumed\n")

    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable\n")

    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained\n")

    except Exception:
        print("RESPONSE: Unexpected system anomaly detected")
        print("STATUS: Crisis handled with failsafe protocols\n")


def main() -> None:
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    file_name1 = "lost_archive.txt"
    print(f"CRISIS ALERT: Attempting access to '{file_name1}'...")
    crisis_handler(file_name1)
    file_name2 = "classified_vault.txt"
    print(f"CRISIS ALERT: Attempting access to '{file_name2}'...")
    crisis_handler(file_name2)
    file_name3 = "standard_archive.txt"
    print(f"ROUTINE ACCESS: Attempting access to '{file_name3}'...")
    crisis_handler(file_name3)

    print("All crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
