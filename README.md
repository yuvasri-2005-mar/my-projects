"""
EXPENSE SHARING SYSTEM
======================

A Python program that splits shared expenses among users, tracks who owes
whom, and shows balances and transaction history as tables.

FEATURES
--------
- Add users
- Split an expense equally
- Split an expense by custom amounts (the total is checked)
- View the balance sheet
- View each user's transaction history

REQUIREMENTS
------------
Python 3, NumPy and PrettyTable:

    pip install numpy prettytable

HOW TO RUN
----------
    python expense_sharing.py    # runs the program
    python readme.py             # shows this documentation

METHODS (class ExpenseSharing)
------------------------------
add_user(name)                           Adds a new user
equal_split(paid_by, amount, participants)  Divides the amount equally
custom_split(paid_by, amount, shares)    Splits using given shares
show_balances()                          Prints the balance sheet
show_history(user)                       Prints a user's transactions

EXAMPLE
-------
1. Suresh pays ₹900, split equally among Suresh, Ram and Babu.
2. Babu pays ₹1000: Suresh ₹200, Ram ₹500, Babu ₹300.

Final balances:

    Suresh    400.00
    Ram      -800.00
    Babu      400.00

A positive balance means the user should receive money.
A negative balance means the user owes money.

LIMITATIONS
-----------
- Data is kept in memory only and is lost when the program ends.
- Every user must be added with add_user() before being used in a split.
- History lists each debt separately; debts are not netted between pairs.

AUTHOR
------
Yuvasri B
"""

print(__doc__)
