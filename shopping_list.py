import os
import time

my_list = []

def shopping_list():
    while True:
        entry = input("\n1. Add item  2. Delete item  3. View list  4. Exit\nChoose option: ")

        if entry == '1':
            item = input("Enter item to add: ")
            my_list.append(item)
            print(f"✅ {item} added to list.")

        elif entry == '2':
            item = input("Enter item to delete: ")
            if item in my_list:
                my_list.remove(item)
                print(f"❌ {item} removed from list.")
            else:
                print("Item not found in list.")

        elif entry == '3':
            print("\n📝 My Shopping List:")
            if my_list:
                for i, item in enumerate(my_list, start=1):
                    print(f"{i}. {item}")
            else:
                print("List is empty.")

        elif entry == '4':
            print("👋 Bye!")
            break   # exit the loop

        else:
            print("Invalid option, try again.")

# Run the function
shopping_list()
