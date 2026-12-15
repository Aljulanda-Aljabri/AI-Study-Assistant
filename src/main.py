def display_menu():
    print("===== AI Study Assistant =====")
    print("1. Add study task")
    print("2. View study tasks")
    print("3. Complete study task")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        print("Add study task selected.")
    elif choice == "2":
        print("View study tasks selected")
    elif choice == "3": 
        print("Complete study task selected.")
    elif choice == "4":
        return choice
    else:
        print("Invalid input. Please try again.")

def main():

    while True:
        choice = display_menu()
        
        if choice == "4":
            print("Goodbye!")
            break
        

        

if __name__ == "__main__":
    main()


