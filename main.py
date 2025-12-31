from utils import is_valid_amount
def show_menu():
    print("\n1. Add Expense")
    print("2. Add Income")
    print("3. View Transactions")
    print("4. Monthly Summary")
    print("5. Exit")
    
def get_menu_choice():
    try:
        return int(input("Enter the number: "))
    except ValueError:
        return -1
    

if __name__ == "__main__":
    total = 0
    while True:
        
        show_menu()
        
        choice = get_menu_choice()
        
        if not is_valid_amount(choice):
            print("Invalid Choice")
            continue
        
        if choice == 5:
            print("Exiting....")
            break
        if choice == 1:
            choice1 = int(input("Enter amount: "))
            total = total - choice1
            print(f'Total: {total}')
        if choice == 2:
            choice1 = int(input("Enter amount: "))
            total = total + choice1
            print(f'Total: {total}')