if __name__ == "__main__":
    file_name: str = "ancient_fragment.txt"
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    print(f"Accessing Storage Vault: {file_name}")
    try:
        f = None
        f = open(file_name, "r")

        print("Connection established...")
        content = f.read()
        print()

        print("RECOVERED DATA:")
        print(content)

        print()
        print("Data recovery complete. Storage unit disconnected.")
    except FileNotFoundError:
        print("ERROR: Storage vault not found.")
    except PermissionError:
        print("ERROR: Access denied.")
    except Exception as e:
        print("Error:", e)
    finally:
        if f:
            f.close()
