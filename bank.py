from datetime import datetime
from database import load_db, save_db, initialize_db
class Bank:

    def __init__(self):
        initialize_db()
        self.current_user = None


    def open_account(self, name, password):
        data = load_db()

        account_number = str(data["next_account_number"])
        data["next_account_number"] += 1

        data["accounts"][account_number] = {
            "name": name,
            "password": password,
            "balance": 0.0,
            "transactions": [],
            "loan": None
        }

        save_db(data)

        print("Account created successfully!")
        print("Your Account Number:", account_number)

    def login(self, account_number, password):
        data = load_db()

        if (account_number in data["accounts"] and
                data["accounts"][account_number]["password"] == password):
            self.current_user = account_number
            print("Login successful!")
        else:
            print("Invalid account number or password!")

    def logout(self):
        if not self.current_user:
            print("Login required")
            return
        
        self.current_user = None
        print("Logged out successfully!")

    def close_account(self):
        if not self.current_user:
            print("Login required!")
            return

        data = load_db()
        acc = data["accounts"][self.current_user]

        if acc["loan"] is not None:
            print("Clear loan before closing account!")
            return

        data["bank_total_balance"] -= acc["balance"]
        del data["accounts"][self.current_user]

        save_db(data)
        self.current_user = None

        print("Account closed successfully!")


    def deposit(self, amount):
        if not self.current_user:
            print("Login required!")
            return

        if amount <= 0:
            print("Invalid amount!")
            return

        data = load_db()
        acc = data["accounts"][self.current_user]

        acc["balance"] += amount
        data["bank_total_balance"] += amount

        acc["transactions"].append(
            f"{datetime.now()} - Deposited {amount}"
        )

        save_db(data)
        print("Deposit successful!")

    def withdraw(self, amount):
        if not self.current_user:
            print("Login required!")
            return

        if amount <= 0:
            print("Invalid amount!")
            return

        data = load_db()
        acc = data["accounts"][self.current_user]

        if acc["balance"] >= amount:
            acc["balance"] -= amount
            data["bank_total_balance"] -= amount

            acc["transactions"].append(
                f"{datetime.now()} - Withdrawn {amount}"
            )

            save_db(data)
            print("Withdrawal successful!")
        else:
            print("Insufficient balance!")

    def transfer(self, to_account, amount):
        if not self.current_user:
            print("Login required!")
            return

        if amount <= 0:
            print("Invalid amount!")
            return

        if to_account == self.current_user:
            print("Cannot transfer to same account!")
            return

        data = load_db()

        if to_account not in data["accounts"]:
            print("Recipient account not found!")
            return

        sender = data["accounts"][self.current_user]
        receiver = data["accounts"][to_account]

        if sender["balance"] >= amount:
            sender["balance"] -= amount
            receiver["balance"] += amount

            sender["transactions"].append(
                f"{datetime.now()} - Transferred {amount} to {to_account}"
            )

            receiver["transactions"].append(
                f"{datetime.now()} - Received {amount} from {self.current_user}"
            )

            save_db(data)
            print("Transfer successful!")
        else:
            print("Insufficient balance!")

    def show_transactions(self):
        if not self.current_user:
            print("Login required!")
            return

        data = load_db()
        transactions = data["accounts"][self.current_user]["transactions"]

        if not transactions:
            print("No transactions found.")
        else:
            for t in transactions:
                print(t)


    def take_loan(self, amount, years):
        if not self.current_user:
            print("Login required!")
            return

        if amount <= 0 or years <= 0:
            print("Invalid loan details!")
            return

        data = load_db()
        acc = data["accounts"][self.current_user]

        if acc["loan"] is not None:
            print("Existing loan must be cleared first!")
            return

        interest_rate = 0.07
        total_amount = amount * (1 + interest_rate * years)
        months = years * 12
        emi = total_amount / months

        acc["loan"] = {
            "principal": amount,
            "total_payable": total_amount,
            "emi": emi,
            "remaining_amount": total_amount
        }

        acc["balance"] += amount
        data["bank_total_balance"] += amount

        acc["transactions"].append(
            f"{datetime.now()} - Loan taken {amount}"
        )

        save_db(data)

        print("Loan approved!")
        print(f"Total payable: {total_amount:.2f}")
        print(f"Monthly EMI: {emi:.2f}")

    def pay_emi(self):
        if not self.current_user:
            print("Login required!")
            return

        data = load_db()
        acc = data["accounts"][self.current_user]

        if acc["loan"] is None:
            print("No active loan!")
            return

        emi = acc["loan"]["emi"]

        if acc["balance"] >= emi:
            acc["balance"] -= emi
            acc["loan"]["remaining_amount"] -= emi

            acc["transactions"].append(
                f"{datetime.now()} - EMI paid {emi}"
            )

            if acc["loan"]["remaining_amount"] <= 0:
                acc["loan"] = None
                print("Loan fully repaid!")

            save_db(data)
            print("EMI payment successful!")
        else:
            print("Insufficient balance!")


    def show_bank_total(self):
        data = load_db()
        print(f"Total money in bank: {data['bank_total_balance']}")