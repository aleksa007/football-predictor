import os
from dotenv import load_dotenv

load_dotenv()


def main():
    """Main entry point for the hello CLI command."""
    print("Football Odds Lab: OK")
    db_path = os.getenv("DB_PATH")
    if db_path:
        print(f"DB_PATH={db_path}")


if __name__ == "__main__":
    main()

