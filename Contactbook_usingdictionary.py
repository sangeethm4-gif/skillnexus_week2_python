contacts={}

def add_contact():
    name=input("Enter name: ")
    phone=input("Enter phone number: ")
    contacts[name]=phone
    print("Contact added successfully!")

def search_contact():
    name=input("Enter name to search: ")

    if name in contacts:
        print("Phone number: ",contacts[name])
    else:
        print("Contact not found!")

def update_contact():
    name=input("Enter name to update: ")

    if name in contacts:
        phone=input("Enter new phone number: ")
        contacts[name]=phone
        print("Contact updated")
    else:
        print("Contact not found!")

def delete_contact():
    name=input("Enter name to delete: ")

    if name in contacts:
        del contacts[name]
        print("Contact deleted!")
    else:
        print("Contact not found!")

def display_contacts():
    if contacts:
        for name,phone in contacts.items():
            print(name, ":", phone)
    else:
        print("Contact book is empty!")

while True:
    print("\n CONTACT BOOK")
    print("1. Add contact")
    print("2. Search contact")
    print("3. Update contact")
    print("4. Delete contact")
    print("5. Display contacts")
    print("6. Exit")

    choice=input("Enter your choice: ")

    if choice=="1":
        add_contact()
    elif choice=="2":
        search_contact()
    elif choice=="3":
        update_contact
    elif choice=="4":
        delete_contact
    elif choice=="5":
        display_contacts
    elif choice=="6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
        