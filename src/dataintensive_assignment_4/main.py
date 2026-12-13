import sqlite3
from tinydb import TinyDB, Query


def main():
    choice = None
    while choice != "0":
        print("\n--- Menu ---")
        print("1. Search records")
        print("2. Edit record")
        print("3. Move record")
        print("0. Exit")
        choice = input("Choice: ")
        if choice == "1":
            search()
        elif choice == "2":
            edit()
        elif choice == "3":
            move()
        elif choice != "0":
            print("Invalid choice.")


def pick_dbs():
    print("1. SQL  2. JSON  3. Both")
    choice = input("Database: ")
    if choice == "1":
        return ["sql"]
    if choice == "2":
        return ["json"]
    if choice == "3":
        return ["sql", "json"]
    print("Invalid database choice.")
    return []


def print_record(record):
    for field, value in record.items():
        print(f"  {field}: {value}")
    print()


def search():
    dbs = pick_dbs()
    if not dbs:
        return
    field = input("Field to search [Transaction_ID]: ") or "Transaction_ID"
    value = input("Value: ")
    if "sql" in dbs:
        with sqlite3.connect("sqldb.db") as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute(
                f'SELECT * FROM Sales_transactions_2022_2025 WHERE "{field}" = ?',
                (value,),
            ).fetchall()
        print(f"\n--- SQL: {len(rows)} result(s) ---")
        for row in rows:
            print_record(dict(row))
    if "json" in dbs:
        with TinyDB("jsondb.json") as db:
            results = db.search(Query()[field] == value)
        print(f"--- JSON: {len(results)} result(s) ---")
        for record in results:
            print_record(dict(record))


def edit():
    dbs = pick_dbs()
    if not dbs:
        return
    tid = input("Transaction_ID of record to edit: ")
    field = input("Field to change: ")
    new_value = input("New value: ")
    if "sql" in dbs:
        with sqlite3.connect("sqldb.db") as conn:
            cursor = conn.execute(
                f'UPDATE Sales_transactions_2022_2025 SET "{field}" = ? '
                f'WHERE "Transaction_ID" = ?',
                (new_value, tid),
            )
        print(f"SQL: {cursor.rowcount} row(s) updated.")
    if "json" in dbs:
        with TinyDB("jsondb.json") as db:
            updated = db.update({field: new_value}, Query()["Transaction_ID"] == tid)
        print(f"JSON: {len(updated)} record(s) updated.")


def move():
    print("1. SQL -> JSON  2. JSON -> SQL")
    direction = input("Direction: ")
    tid = input("Transaction_ID of record to move: ")
    if direction == "1":
        with sqlite3.connect("sqldb.db") as conn:
            conn.row_factory = sqlite3.Row
            row = conn.execute(
                'SELECT * FROM Sales_transactions_2022_2025 WHERE "Transaction_ID" = ?',
                (tid,),
            ).fetchone()
            if row is None:
                print("Record not found in SQL.")
                return
            record = dict(row)
            conn.execute(
                'DELETE FROM Sales_transactions_2022_2025 WHERE "Transaction_ID" = ?',
                (tid,),
            )
        with TinyDB("jsondb.json") as db:
            db.insert(record)
        print("Record moved SQL -> JSON.")
    elif direction == "2":
        with TinyDB("jsondb.json") as db:
            results = db.search(Query()["Transaction_ID"] == tid)
            if not results:
                print("Record not found in JSON.")
                return
            record = dict(results[0])
            db.remove(Query()["Transaction_ID"] == tid)
        columns = list(record.keys())
        names = ", ".join(f'"{c}"' for c in columns)
        placeholders = ", ".join("?" * len(columns))
        with sqlite3.connect("sqldb.db") as conn:
            conn.execute(
                f"INSERT INTO Sales_transactions_2022_2025 ({names}) "
                f"VALUES ({placeholders})",
                [record[c] for c in columns],
            )
        print("Record moved JSON -> SQL.")
    else:
        print("Invalid direction.")


if __name__ == "__main__":
    main()
