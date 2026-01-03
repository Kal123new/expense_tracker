import matplotlib.pyplot as plt
from collections import defaultdict


def show_bar_chart(expenses, group_by="category"):
    if not expenses:
        print("No expenses to visualize.")
        return

    grouped_data = defaultdict(float)

    if group_by == "category":
        for expense in expenses:
            grouped_data[expense["category"]] += expense["amount"]
        title = "Spending by Category"
        x_label = "Category"

    elif group_by == "date":
        for expense in expenses:
            grouped_data[expense["date"]] += expense["amount"]
        title = "Spending by Date"
        x_label = "Date"

    else:
        print("Invalid grouping option.")
        return

    labels = list(grouped_data.keys())
    values = list(grouped_data.values())

    plt.figure()
    plt.bar(labels, values)
    plt.xlabel(x_label)
    plt.ylabel("Amount Spent")
    plt.title(title)
    plt.tight_layout()
    plt.show()