# 📝 Simple Expense Tracker

# A list to store all expenses
expenses = []

# Add a new expense
def add_expense():
    amount = float(input("Enter amount (₹): "))
    category = input("Enter category (food, travel, bills, etc.): ")
    note = input("Enter note (optional): ")

    # Save expense
    expenses.append({"amount": amount, "category": category, "note": note})
    print("✅ Expense added!\n")

# Show all expenses
def view_expenses():
    if len(expenses) == 0:
        print("No expenses yet.\n")
    else:
        print("\n--- All Expenses ---")
        for i, exp in enumerate(expenses, start=1):
            print(f"{i}. ₹{exp['amount']} - {exp['category']} ({exp['note']})")
        print()

# Show summary (total + by category)
def show_summary():
    if len(expenses) == 0:
        print("No expenses to summarize.\n")
    else:
        # Total spent
        total = sum(exp["amount"] for exp in expenses)
        print(f"\n💰 Total Spent: ₹{total}")

        # Category-wise totals
        categories = {}
        for exp in expenses:
            cat = exp["category"]
            categories[cat] = categories.get(cat, 0) + exp["amount"]

        print("\n📊 Category-wise Summary:")
        for cat, amt in categories.items():
            print(f"- {cat}: ₹{amt}")
        print()

# Main program loop
def main():
    while True:
        print("====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Summary")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            print("👋 Goodbye! Keep tracking your money!")
            break
        else:
            print("❌ Invalid choice, try again!\n")

# Run the program
if __name__ == "__main__":
    main()
