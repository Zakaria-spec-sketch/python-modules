def main() -> None:
    try:
        file_name: str = "new_discovery.txt"
        print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
        print(f"Initializing new storage unit: {file_name}")

        a = (
          "[ENTRY 001] New quantum algorithm discovered\n"
          "[ENTRY 002] Efficiency increased by 347%\n"
          "[ENTRY 003] Archived by Data Archivist trainee"
        )
        file = None
        file = open(file_name, "w")
        print("Storage unit created successfully...\n")

        print("Inscribing preservation data...")

        file.write(a)
        print(a)

        print("\nData inscription complete. Storage unit sealed.")
        print(f"Archive '{file_name}' ready for long-term preservation.")
    except Exception as e:
        print("Error:", e)
    finally:
        if file:
            file.close()


if __name__ == "__main__":
    main()
