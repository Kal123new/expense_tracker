import json
import os
import csv
DATA_FILE = "data/expenses.json"
def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, 'r') as file:
            data = json.load(file)
            return data
    except json.JSONDecodeError:
        return[]

def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)

def backup_to_csv(expenses):
    with open("data/backup.csv", "w", newline="") as file:
        fieldnames = ["id", "date", "category", "amount", "note"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        for expense in expenses:
            writer.writerow(expense)