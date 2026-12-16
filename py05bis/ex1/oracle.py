#!/usr/bin/env python3
import os

from dotenv import load_dotenv


def load_configuration() -> dict[str, str]:
    """Load settings from the environment and the local .env file."""
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    load_dotenv(env_path)

    configuration = {
        "MATRIX_MODE": os.getenv("MATRIX_MODE", "development"),
        "DATABASE_URL": os.getenv("DATABASE_URL", ""),
        "API_KEY": os.getenv("API_KEY", ""),
        "LOG_LEVEL": os.getenv("LOG_LEVEL", "INFO"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT", ""),
    }
    return configuration


def show_configuration(configuration: dict[str, str]) -> None:
    """Display configuration without revealing the API key."""
    print("ORACLE STATUS: Consulting the configuration...\n")
    print("Configuration loaded:")

    mode = configuration["MATRIX_MODE"]
    print(f"Mode: {mode}")

    if configuration["DATABASE_URL"]:
        print("Database: Configured")
    else:
        print("Database: Not configured")

    if configuration["API_KEY"]:
        print("API Access: Key configured (value hidden)")
    else:
        print("API Access: Missing API key")

    print(f"Log Level: {configuration['LOG_LEVEL']}")

    if configuration["ZION_ENDPOINT"]:
        print("Remote Network: Endpoint configured")
    else:
        print("Remote Network: Not configured")

    print("\nConfiguration warnings:")
    missing = [
        name for name in ("DATABASE_URL", "API_KEY", "ZION_ENDPOINT")
        if not configuration[name]
    ]
    if missing:
        for name in missing:
            print(f"[WARNING] {name} is missing.")
    else:
        print("[OK] Required connection settings are present.")

    if mode == "production":
        print("[MODE] Production configuration is active.")
    else:
        print("[MODE] Development configuration is active.")

    print("\nThe Oracle sees all configurations.")


def main() -> None:
    """Run the configuration demonstration."""
    configuration = load_configuration()
    show_configuration(configuration)


if __name__ == "__main__":
    main()
