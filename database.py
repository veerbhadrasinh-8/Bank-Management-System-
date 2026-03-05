import json
import os

DATABASE = os.path.join(os.path.dirname(__file__), "bank_db.json")


def initialize_db():
    if not os.path.exists(DATABASE):
        data = {
            "accounts": {},
            "bank_total_balance": 0,
            "next_account_number": 100001
        }
        save_db(data)


def load_db():
    try:
        with open(DATABASE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        initialize_db()
        return load_db()
    except json.JSONDecodeError:
        print("Database corrupted. Resetting database.")
        initialize_db()
        return load_db()


def save_db(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)