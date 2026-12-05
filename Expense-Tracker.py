
expenses = {}
choice = 0

while choice != 5:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Show Total")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    # 1. Add Expense
    if choice == 1:
        name = input("Enter expense name: ").strip()

        if not name:
            print("Expense name cannot be empty.")
            continue

        try:
            amount = float(input("Enter amount: $"))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            if name in expenses:
                print("An expense with this name already exists.")
                continue

            expenses[name] = amount
            print(f"{name} added successfully!")

        except ValueError:
            print("Invalid amount. Please enter a number.")

    # 2. View Expenses
    elif choice == 2:
        if not expenses:
            print("No expenses found.")
        else:
            print("\n===== YOUR EXPENSES =====")
            for count, (name, amount) in enumerate(
                expenses.items(), start=1
            ):
                print(f"{count}. {name} - ${amount:.2f}")

    # 3. Delete Expense
    elif choice == 3:
        if not expenses:
            print("No expenses available to delete.")
            continue

        print("\n===== YOUR EXPENSES =====")
        names = list(expenses.keys())

        for count, (name, amount) in enumerate(
            expenses.items(), start=1
        ):
            print(f"{count}. {name} - ${amount:.2f}")

        try:
            target = int(input("Enter expense number to delete: "))

            if target < 1 or target > len(names):
                print("Invalid expense number.")
                continue

            deleted_name = names[target - 1]
            del expenses[deleted_name]
            print(f"{deleted_name} deleted successfully!")

        except ValueError:
            print("Please enter a valid number.")

    # 4. Show Total
    elif choice == 4:
        total = sum(expenses.values())
        print(f"Total expense: ${total:.2f}")

    # 5. Exit
    elif choice == 5:
        print("Thank you for using Expense Tracker!")

    else:
        print("Invalid choice. Please select 1-5.")
