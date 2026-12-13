import sqlite3
from tinydb import tinydb,Query


def main():
    print("menu")
    choice = 1
    while choice != 0:
        print()
        if choice == 1:
            print()
        elif choice == 2:
            print()
        elif choice == 3:
            print()
        elif choice == 4:
            print()


def printsql():
    order = input("Transaction?:")
    with sqlite3.connect("sqldb.db") as conn:
        cursor = conn.execute("SELECT * FROM Sales_transactions_2022_2025 WHERE Transaction_ID = ?", (order,))
        print(cursor.fetchone())

def printjson():
    order = input("Transaction?:")
    with tinyDB("jsondb.json") as db:
        transaction = Query()
        res = db.search(transaction.Transaction_ID==order)
        print(res)