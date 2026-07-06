"""
Project: Daily Expense Tracker
Author: Aseel Alrobie
Language: Python

Description:
A beginner-friendly command-line application that allows users to
record daily expenses and calculate the total and average spending.
"""

print("Welcome to the Daily Expense Tracker!\n")

print("""
Menu:
1. Add a new expense
2. View all expenses
3. Calculate total and average expense
4. Clear all expenses
5. Exit
""")

expenses = []

while True:
    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        expense = float(input("Enter expense amount: "))
        expenses.append(expense)
        print("Expense added successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
            print("Your expenses:")
            for i in range(len(expenses)):
                print(f"{i + 1}. {expenses[i]:.2f}")

    elif choice == "3":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
            total = 0

            for expense in expenses:
                total += expense

            average = total / len(expenses)

            print(f"Total expense: {total:.2f}")
            print(f"Average expense: {average:.2f}")


    elif choice == "4":
        expenses = []
        print("All expenses cleared.")

    elif choice == "5":
        print("Exiting the Daily Expense Tracker. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
