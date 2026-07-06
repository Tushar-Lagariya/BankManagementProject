import json
import random
import string
from pathlib import Path


class Bank:
    database = "data.json"

    def __init__(self):
        self.data = self.load_data()

    # ---------------- Database ---------------- #

    def load_data(self):
        if Path(self.database).exists():
            try:
                with open(self.database, "r") as file:
                    return json.load(file)
            except:
                return []
        return []

    def save_data(self):
        with open(self.database, "w") as file:
            json.dump(self.data, file, indent=4)

    # ---------------- Account Number ---------------- #

    def generate_account_number(self):
        while True:
            account = "".join(random.choices(string.ascii_uppercase, k=3))
            account += "".join(random.choices(string.digits, k=3))
            account += random.choice("!@#$%^&*")

            if not any(user["AccNo"] == account for user in self.data):
                return account

    # ---------------- Create Account ---------------- #

    def create_account(self, name, age, email, pin):

        if age < 18:
            return False, "Age must be 18 or above."

        if len(str(pin)) != 4:
            return False, "PIN must contain exactly 4 digits."

        if any(user["Email"] == email for user in self.data):
            return False, "Email already registered."

        account = self.generate_account_number()

        user = {
            "Name": name,
            "Age": age,
            "Email": email,
            "Pin": int(pin),
            "AccNo": account,
            "Balance": 0
        }

        self.data.append(user)
        self.save_data()

        return True, account

    # ---------------- Login ---------------- #

    def verify_user(self, account, pin):

        for user in self.data:
            if user["AccNo"] == account and user["Pin"] == int(pin):
                return user

        return None

    # ---------------- Deposit ---------------- #

    def deposit_money(self, account, pin, amount):

        user = self.verify_user(account, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        if amount <= 0:
            return False, "Amount must be greater than 0."

        if amount > 10000:
            return False, "Maximum deposit limit is ₹10000."

        user["Balance"] += amount

        self.save_data()

        return True, f"₹{amount} deposited successfully."

    # ---------------- Withdraw ---------------- #

    def withdraw_money(self, account, pin, amount):

        user = self.verify_user(account, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        if amount <= 0:
            return False, "Invalid amount."

        if user["Balance"] < amount:
            return False, "Insufficient balance."

        user["Balance"] -= amount

        self.save_data()

        return True, f"₹{amount} withdrawn successfully."

    # ---------------- Show Details ---------------- #

    def show_details(self, account, pin):

        user = self.verify_user(account, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        return True, {
            "Name": user["Name"],
            "Age": user["Age"],
            "Email": user["Email"],
            "Account Number": user["AccNo"],
            "Balance": user["Balance"]
        }

    # ---------------- Update ---------------- #

    def update_details(
        self,
        account,
        pin,
        name=None,
        email=None,
        new_pin=None
    ):

        user = self.verify_user(account, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        if name:
            user["Name"] = name

        if email:
            user["Email"] = email

        if new_pin:

            if len(str(new_pin)) != 4:
                return False, "PIN must contain 4 digits."

            user["Pin"] = int(new_pin)

        self.save_data()

        return True, "Details updated successfully."

    # ---------------- Delete ---------------- #

    def delete_account(self, account, pin):

        user = self.verify_user(account, pin)

        if user is None:
            return False, "Invalid Account Number or PIN."

        self.data.remove(user)

        self.save_data()

        return True, "Account deleted successfully."