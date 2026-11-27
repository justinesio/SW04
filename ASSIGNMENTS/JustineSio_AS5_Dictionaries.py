phonebook = {
    "Ana": "0917-111-1111",
    "Ben": "0928-222-2222",
    "Carla": "0939-333-3333"
}

print(phonebook)

print("\nPHONEBOOK")

for name, number in phonebook.items():
    print(name, "-", number)

search_name = input("\nEnter name to search: ")

if search_name in phonebook:
    print("Number:", phonebook[search_name])
else:
    print("Contact not found.")

new_name = input("\nEnter new contact name: ")
new_number = input("Enter phone number: ")

phonebook[new_name] = new_number

print("Contact added.")

update_name = input("\nEnter contact to update: ")

if update_name in phonebook:
    new_number = input("Enter new phone number: ")
    phonebook[update_name] = new_number
    print("Contact updated.")
else:
    print("Contact not found.")

delete_name = input("\nEnter contact to delete: ")

if delete_name in phonebook:
    del phonebook[delete_name]
    print("Contact deleted.")
else:
    print("Contact not found.")

print("\nFINAL PHONEBOOK")

for name, number in phonebook.items():
    print(name, "-", number)

print("Total contacts:", len(phonebook))
