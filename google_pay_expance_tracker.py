import numpy as np
from prettytable import PrettyTable


class ExpenseSharing:
    def __init__(self):
        self.users = []
        self.transactions = {}
        self.balances = {}

    def add_user(self, name):
        if name not in self.users:
            self.users.append(name)
            self.transactions[name] = []
            self.balances[name] = 0.0

    def equal_split(self, paid_by, amount, participants):
        share = np.divide(amount, len(participants))

        for user in participants:
            if user != paid_by:
                self.balances[user] -= share
                self.balances[paid_by] += share

                msg = f"{user} owes ₹{share:.2f} to {paid_by}"
                self.transactions[user].append(msg)
                self.transactions[paid_by].append(msg)

    def custom_split(self, paid_by, amount, shares):
        total = np.sum(list(shares.values()))

        if not np.isclose(total, amount):
            print("Error: Shares do not match total amount!")
            return

        for user, share in shares.items():
            if user != paid_by:
                self.balances[user] -= share
                self.balances[paid_by] += share

                msg = f"{user} owes ₹{share:.2f} to {paid_by}"
                self.transactions[user].append(msg)
                self.transactions[paid_by].append(msg)

    def show_balances(self):
        table = PrettyTable()
        table.field_names = ["User", "Balance (₹)"]

        for user, balance in self.balances.items():
            table.add_row([user, f"{balance:.2f}"])

        print("\nBALANCE SHEET")
        print(table)

    def show_history(self, user):
        table = PrettyTable()
        table.field_names = ["Transaction History"]

        if len(self.transactions[user]) == 0:
            table.add_row(["No Transactions"])
        else:
            for transaction in self.transactions[user]:
                table.add_row([transaction])

        print(f"\n{user.upper()} HISTORY")
        print(table)
expense = ExpenseSharing()
expense.add_user("Suresh")
expense.add_user("Ram")
expense.add_user("Babu")
expense.equal_split(
    paid_by="Suresh",
    amount=900,
    participants=["Suresh", "Ram", "Babu"]
)
expense.custom_split(
    paid_by="Babu",
    amount=1000,
    shares={
        "Suresh": 200,
        "Ram": 500,
        "Babu": 300
    }
)
expense.show_balances()

expense.show_history("Suresh")
expense.show_history("Ram")
expense.show_history("Babu")