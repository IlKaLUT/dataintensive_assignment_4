import csv
from tinydb import TinyDB
import sqlite3

with open("data/Sales_transactions_2022_2025.csv", "r", encoding="UTF-8") as file:
    lines = file.readlines()
    reader = csv.reader(lines, delimiter=",", quotechar='"')
    rows = len(lines)
    lengths = rows // 3
    cols = next(reader)
    with sqlite3.connect("sqldb.db") as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS "Sales_transactions_2022_2025" (
                        "Transaction_ID"	TEXT,
                        "Order_ID"	TEXT,
                        "Customer_ID"	TEXT,
                        "Customer_Name"	TEXT,
                        "Customer_Age"	REAL,
                        "Customer_Gender"	TEXT,
                        "Customer_Segment"	TEXT,
                        "Order_Date"	TEXT,
                        "Order_Time"	TEXT,
                        "Sales_Channel"	TEXT,
                        "Store_ID"	TEXT,
                        "Store_Name"	TEXT,
                        "Country"	TEXT,
                        "Region"	TEXT,
                        "City"	TEXT,
                        "Product_ID"	TEXT,
                        "Product_Name"	TEXT,
                        "Product_Category"	TEXT,
                        "Product_Subcategory"	TEXT,
                        "Quantity"	INTEGER,
                        "Unit_Price"	REAL,
                        "Discount_Percentage"	REAL,
                        "Sales_Amount"	REAL,
                        "Cost_Amount"	REAL,
                        "Profit"	REAL,
                        "Payment_Method"	TEXT,
                        "Order_Status"	TEXT,
                        "Shipping_Method"	TEXT,
                        "Delivery_Days"	REAL,
                        "Return_Flag"	TEXT,
                        "Return_Reason"	TEXT,
                        "Sales_Representative"	TEXT,
                        "Promotion_Code"	TEXT,
                        "Customer_Rating"	TEXT,
                        "Inventory_Level"	TEXT,
                        "Order_Year"	INTEGER
                        )""")
        with TinyDB("jsondb.json") as jsondb:
            for i in range(0,lengths):
                values = next(reader)
                conn.execute("INSERT INTO Sales_transactions_2022_2025 VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",values)
                conn.commit()
            for i in range(0,lengths):
                values = next(reader)
                conn.execute("INSERT INTO Sales_transactions_2022_2025 VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",values)
                conn.commit()
                jsondb.insert(dict(zip(cols,values)))
            for i in range(0,lengths):
                values = next(reader)
                jsondb.insert(dict(zip(cols,values)))
