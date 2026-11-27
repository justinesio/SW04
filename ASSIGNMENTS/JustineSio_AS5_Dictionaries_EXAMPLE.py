names = ["Ana", "Ben", "Carla"]
numbers = ["0917-111-1111", "0928-222-2222", "0939-333-3333"]

def show_contacts():
    print("\nPHONEBOOK")
    for i in range(len(names)):
        print(names[i], "-", numbers[i])

def search_contact():
    search_name = input("\nEnter name to search: ")

    if search_name in names:
        index = names.index(search_name)
        print("Number:", numbers[index])
    else:
        print("Contact not found.")

def add_contact():
    new_name = input("\nEnter new contact name: ")
    new_number = input("Enter phone number: ")

    names.append(new_name)
    numbers.append(new_number)
    print("Contact added.")

def update_contact():
    update_name = input("\nEnter contact to update: ")

    if update_name in names:
        index = names.index(update_name)
        new_number = input("Enter new phone number: ")
        numbers[index] = new_number
        print("Contact updated.")
    else:
        print("Contact not found.")

def delete_contact():
    delete_name = input("\nEnter contact to delete: ")

    if delete_name in names:
        index = names.index(delete_name)
        names.pop(index)
        numbers.pop(index)
        print("Contact deleted.")
    else:
        print("Contact not found.")

while True:
    print("\nPHONEBOOK MENU")
    print("1 - View contacts")
    print("2 - Search contact")
    print("3 - Add contact")
    print("4 - Update contact")
    print("5 - Delete contact")
    print("6 - Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_contacts()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        add_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
