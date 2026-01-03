from collections import defaultdict


def show_summary(expenses):
    if not expenses:
        print("\nNo expenses to summarize.")
        return

    print("\n===== Expense Summary =====")

  
    total_spent = sum(expense["amount"] for expense in expenses)


    unique_dates = set(expense["date"] for expense in expenses)
    average_per_day = total_spent / len(unique_dates)

    
    category_totals = defaultdict(float)
    for expense in expenses:
        category_totals[expense["category"]] += expense["amount"]

    top_category = max(category_totals, key=category_totals.get)
    top_amount = category_totals[top_category]


    print(f"Total Spent: ${total_spent:.2f}")
    print(f"Average per Day: ${average_per_day:.2f}")
    print(f"Top Category: {top_category} (${top_amount:.2f})")

    print("\nCategory Breakdown:")
    for category, amount in category_totals.items():
        print(f"- {category}: ${amount:.2f}")

    try:
        budget = float(input("\nEnter your monthly budget: "))
    except ValueError:
        print("Invalid budget input.")
        return

    if total_spent <= budget:
        remaining = budget - total_spent
        print(f"\n✅ You are within budget. Remaining: ${remaining:.2f}")
    else:
        exceeded = total_spent - budget
        print(f"\n⚠️ You exceeded your budget by ${exceeded:.2f}!")