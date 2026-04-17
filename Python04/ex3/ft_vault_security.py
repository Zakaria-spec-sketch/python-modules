def main() -> None:
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols\n")

    print("SECURE EXTRACTION:")
    with open("classified_data.txt", "r") as vault:
        content: str = vault.read()
        print(content)
    print("\nSECURE PRESERVATION:")
    with open("secure_vault.txt", "w") as vault:
        a = "[CLASSIFIED] New security protocols archived"
        vault.write(a)
        print(a)

    print("Vault automatically sealed upon completion\n")
    print("All vault operations completed with maximum security.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
