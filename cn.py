

contacts = {}

def addcontact():
    name = input('Enter name: ').strip()
    if name in contacts:
        print("Contact already exists!")
    else:
        phone = input("Enter phone number: ").strip()
        email = input("Enter email: ").strip()
        contacts[name] = {'phone': phone, 'email': email}
        print("Contact added successfully!")

def viewcontact():
    if contacts:
        print('\n--- Contact List ---')
        for name, info in contacts.items():
            # Fixed outer quotes to double quotes to avoid syntax conflict
            print(f"Name: {name} | Phone: {info['phone']} | Email: {info['email']}")
    else:
        print("No contacts found.")

def updatecontact():
    name = input('Enter name to update: ').strip()
    if name in contacts:
        print("Leave blank to keep old value.")
        # Added quotes around 'phone' and 'email' keys
        phone = input(f"New phone ({contacts[name]['phone']}): ").strip()
        email = input(f"New email ({contacts[name]['email']}): ").strip()
        
        # Moved inside the 'if' block to prevent logic errors
        if phone:
            contacts[name]['phone'] = phone
        if email:
            contacts[name]['email'] = email
        print("Contact updated successfully!")
    else:
        print("Contact not found.")

def deletecontact():
    name = input('Enter name to delete: ').strip()
    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found.")

def searchcontact():
    name = input('Enter name to search: ').strip()
    if name in contacts:
        info = contacts[name]
        print(f"\n--- Found Contact ---")
        print(f"Name: {name} | Phone: {info['phone']} | Email: {info['email']}")
    else:
        print("Contact not found.")

def countcontact():
    print(f"Total contacts: {len(contacts)}")

def menu():
    while True:
        print("\n=== Contact Book ===")
        print("1. Add contact")
        print("2. View contacts")
        print("3. Update contact")
        print("4. Delete contact")
        print("5. Search contact")
        print("6. Count contacts")
        print("7. Exit")
        
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '1':
            addcontact()
        elif choice == '2':
            viewcontact()
        elif choice == '3':
            updatecontact()
        elif choice == '4':
            deletecontact()
        elif choice == '5':
            searchcontact()
        elif choice == '6':
            countcontact()
        elif choice == '7':
            print("Exiting contact book. Goodbye!")
            break  # Added break to actually exit the while loop
        else:
            print("Invalid choice. Please choose between 1 and 7.")

# Run the application
menu()
