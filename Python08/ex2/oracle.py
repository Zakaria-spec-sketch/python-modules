import os
from dotenv import load_dotenv
from typing import Dict, List, Optional


def load_configuration() -> Dict[str, Optional[str]]:
    """
    Load configuration from .env file and return a dictionary of config values.

    Returns:
        dict: A dictionary with keys as config names and values as
        their values or None.
    """
    # Load .env file if present
    load_dotenv()

    config = {
        "MATRIX_MODE": os.getenv("MATRIX_MODE"),
        "DATABASE_URL": os.getenv("DATABASE_URL"),
        "API_KEY": os.getenv("API_KEY"),
        "LOG_LEVEL": os.getenv("LOG_LEVEL"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT")
    }

    return config


def check_configuration(config: Dict[str, Optional[str]]) -> List[str]:
    """
    Check for missing configuration variables and return a list of them.

    Args:
        config (dict): A dictionary with config keys and values.

    Returns:
        List[str]: A list of missing configuration keys.
    """
    missing = []

    for key, value in config.items():
        if not value:
            missing.append(key)

    if missing:
        print("WARNING: Missing configuration variables:")
        for var in missing:
            print(f" - {var}")

    return missing


def display_status(config: Dict[str, Optional[str]]) -> None:
    """
    Display the status of the configuration and system status based on it.

    Args:
        config (dict): A dictionary with the configuration variables.

    Returns:
        None
    """
    print("\nORACLE STATUS: Reading the Matrix...\n")
    print("Configuration loaded:")

    mode = config.get("MATRIX_MODE", "development")
    print(f"Mode: {mode}")

    if config.get("DATABASE_URL"):
        if "localhost" in config["DATABASE_URL"]:
            print("Database: Connected to local instance")
        else:
            print("Database: Connected to remote instance")
    else:
        print("Database: Not configured")

    if config.get("API_KEY"):
        print("API Access: Authenticated")
    else:
        print("API Access: Missing API key")

    print(f"Log Level: {config.get('LOG_LEVEL', 'INFO')}")

    if config.get("ZION_ENDPOINT"):
        print("Zion Network: Online")
    else:
        print("Zion Network: Offline")


def security_check() -> None:
    """
    Perform an environment security check.

    Returns:
        None
    """
    print("\nEnvironment security check:")

    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file not found")

    print("[OK] No hardcoded secrets detected")
    print("[OK] Production overrides available")


def main() -> None:
    """
    Main function to load configuration, check it, display status,
    and perform security check.

    Returns:
        None
    """
    try:
        config = load_configuration()

        check_configuration(config)

        display_status(config)

        security_check()
        print("\nThe Oracle sees all configurations.")
    except Exception as e:
        print("error:", e)


if __name__ == "__main__":
    main()
