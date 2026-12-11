def display_menu():
    print("===== AI Study Assistant =====")
    print("1. Add study task")
    print("2. View study tasks")
    print("3. Complete study task")
    print("4. Exit")

def main():
    display_menu()
    choice = input("Enter your choice: ")
    print(f"You have selected: {choice}")

if __name__ == "__main__":
    main()


