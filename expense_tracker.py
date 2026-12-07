import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"


def init_file():
    """Creates the CSV file with headers if it doesn't exist yet."""
  
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "a", newline="") as data:
            writer = csv.writer(data)
            writer.writerow(["Date", "Category", "Amount", "Note"])       

def add_expense():
    """Prompts the user for expense details and saves them to the CSV."""
  
    today = str(date.today())
  
    category = input("What is the Category? (Food, Entertainment, Travel, Other): ").strip().title()
  
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0 :
                print("Invalid number!! Please Enter valid amount!")
            else: 
                break
            
        except ValueError:
            print("Invalid input!! Please Enter valid amount!")
              
    note = input("Enter Short Note: ").strip()
  
    with open(FILE_NAME, "a", newline="") as data:
        writer = csv.writer(data)
        writer.writerow([today, category, amount, note])
    
    print("Submitted Successfully!!")

def view_summary():
    """Reads the CSV and prints total spending and spending per category."""
    
    if not os.path.exists(FILE_NAME):
        print("File is not exist!! \n")
        return 
    
    total_spent = 0.0
    category_totals = {}
  
    with open(FILE_NAME, "r", newline="") as data:
        reader = csv.reader(data)
        next(reader)
        
        for row in reader:
            category = row[1]
            amount = float(row[2])
            total_spent += amount
            category_totals[category] = category_totals.get(category, 0) + amount

    print(f"Total Spent: ${total_spent:.2f}")
    for category, total in category_totals.items():
        print(f"{category}: ${total:.2f}")

def main():
    """Runs the main menu loop."""
    init_file()
    
    while True:
        print("\n--- EXPENSE TRACKER ---")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")

        try:
            choice = int(input("Choose an option: "))
            
        except ValueError:
            print("Invalid input!! Please Enter valid menu option!")
            continue

        if (choice == 1):
            add_expense()
        elif (choice == 2):
            view_summary()
        elif (choice == 3):
            break
        elif ((choice < 1) or (choice > 3 )):
            print("Invalid input!! Please Enter valid number between (1 to 3)!")

if __name__ == "__main__": 
    main()
