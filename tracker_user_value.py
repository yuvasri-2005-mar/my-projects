import numpy as np
from prettytable import PrettyTable


class ExpenseSharing:
    def __init__(self):
        self.users = []
        self.transactions = {}
        self.balances = {}

    def add_user(self, name):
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

        print("Expense added successfully!")

    def custom_split(self, paid_by, amount, participants):
        shares = {}

        print("\nEnter share amount for each participant:")
        total = 0

        for user in participants:
            share = float(input(f"{user}: ₹"))
            shares[user] = share
            total += share

        if not np.isclose(total, amount):
            print("Error! Total shares must equal expense amount.")
            return

        for user, share in shares.items():
            if user != paid_by:
                self.balances[user] -= share
                self.balances[paid_by] += share

                msg = f"{user} owes ₹{share:.2f} to {paid_by}"
                self.transactions[user].append(msg)
                self.transactions[paid_by].append(msg)

        print("Expense added successfully!")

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

        if not self.transactions[user]:
            table.add_row(["No Transactions"])
        else:
            for t in self.transactions[user]:
                table.add_row([t])

        print(f"\n{user}'s Transaction History")
        print(table)



expense = ExpenseSharing()

# Add Users
n = int(input("Enter number of users: "))

for i in range(n):
    name = input(f"Enter User {i+1} Name: ")
    expense.add_user(name)

while True:
    print("\n===== Expense Sharing Menu =====")
    print("1. Add Equal Split Expense")
    print("2. Add Custom Split Expense")
    print("3. Show Balances")
    print("4. Show User History")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        paid_by = input("Paid by: ")
        amount = float(input("Enter amount: ₹"))

        count = int(input("Number of participants: "))
        participants = []

        for _ in range(count):
            participants.append(input("Participant name: "))

        expense.equal_split(paid_by, amount, participants)

    elif choice == 2:
        paid_by = input("Paid by: ")
        amount = float(input("Enter amount: ₹"))

        count = int(input("Number of participants: "))
        participants = []

        for _ in range(count):
            participants.append(input("Participant name: "))

        expense.custom_split(paid_by, amount, participants)

    elif choice == 3:
        expense.show_balances()

    elif choice == 4:
        user = input("Enter username: ")
        if user in expense.users:
            expense.show_history(user)
        else:
            print("User not found!")

    elif choice == 5:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")