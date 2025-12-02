
import sqlite3

def create_database():
    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT,
            amount REAL,
            category TEXT,
            date TEXT
        )
    """)
    conn.commit()
    conn.close()


def add_expense():
    description = input("Enter description: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food, Bills, Travel, etc.): ")
    date = input("Enter date (YYYY-MM-DD): ")

    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses (description, amount, category, date)
        VALUES (?, ?, ?, ?)
    """, (description, amount, category, date))

    conn.commit()
    conn.close()
    print("Expense added successfully!\n")


def view_expenses():
    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No expenses found.\n")
        return

    print("\n All Expenses ")
    for row in rows:
        print(f"ID: {row[0]}, Description: {row[1]}, Amount: {row[2]}, "
              f"Category: {row[3]}, Date: {row[4]}")
    print()



def filter_by_category():
    category = input("Enter category to filter: ")

    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses WHERE category = ?", (category,))
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print(f"No expenses found in category '{category}'.\n")
        return

    print(f"\n Expenses in Category: {category} ")
    for row in rows:
        print(f"ID: {row[0]}, Description: {row[1]}, Amount: {row[2]}, "
              f"Category: {row[3]}, Date: {row[4]}")
    print()


def total_by_date_range():
    start = input("Enter start date (YYYY-MM-DD): ")
    end = input("Enter end date (YYYY-MM-DD): ")

    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount) FROM expenses
        WHERE date BETWEEN ? AND ?
    """, (start, end))

    total = cursor.fetchone()[0]
    conn.close()

    print(f"Total expenses from {start} to {end}: ₹{total if total else 0}\n")



def total_by_category():
    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
    """)

    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No expenses found.\n")
        return

    print("\n Total Amount Spent by Category")
    for row in rows:
        print(f"Category: {row[0]}, Total Amount: ₹{row[1]}")
    print()



def delete_expense():
    expense_id = input("Enter expense ID to delete: ")

    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses WHERE expense_id = ?", (expense_id,))
    conn.commit()
    conn.close()

    print("Expense deleted successfully!\n")


def menu():
    create_database()

    while True:
        print("\n EXPENSE TRACKER ")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter by Category")
        print("4. Total Expenses (Date Range)")
        print("5. Total Spent by Category")
        print("6. Delete Expense")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_by_category()
        elif choice == "4":
            total_by_date_range()
        elif choice == "5":
            total_by_category()
        elif choice == "6":
            delete_expense()
        elif choice == "7":
            print(" Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")


menu()
