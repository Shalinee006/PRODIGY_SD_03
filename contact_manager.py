
import os

FILE_NAME = "contacts.txt"


def load_contacts():
    contacts = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                name, phone, email = line.strip().split(",")
                contacts.append({
                    "name": name,
                    "phone": phone,
                    "email": email
                })
    return contacts


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        for contact in contacts:
            file.write(f"{contact['name']},{contact['phone']},{contact['email']}\n")


def add_contact(contacts):
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    save_contacts(contacts)
    print(" Contact added successfully!")


def view_contacts(contacts):
    if not contacts:
        print(" No contacts found.")
        return

    print("\n Contact List:")
    for idx, contact in enumerate(contacts, start=1):
        print(f"{idx}. {contact['name']} | {contact['phone']} | {contact['email']}")


def edit_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return

    choice = int(input("Enter contact number to edit: ")) - 1

    if 0 <= choice < len(contacts):
        print("Leave blank to keep existing value")

        name = input("New Name: ")
        phone = input("New Phone Number: ")
        email = input("New Email: ")

        if name:
            contacts[choice]["name"] = name
        if phone:
            contacts[choice]["phone"] = phone
        if email:
            contacts[choice]["email"] = email

        save_contacts(contacts)
        print("Contact updated successfully!")
    else:
        print("Invalid choice.")


def delete_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return

    choice = int(input("Enter contact number to delete: ")) - 1

    if 0 <= choice < len(contacts):
        deleted = contacts.pop(choice)
        save_contacts(contacts)
        print(f" Contact '{deleted['name']}' deleted successfully!")
    else:
        print(" Invalid choice.")


def main():
    contacts = load_contacts()

    while True:
        print("\n=== Contact Management System ===")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Edit Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            edit_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print(" Exiting... Goodbye!")
            break
        else:
            print(" Invalid choice. Please try again.")


if __name__ == "__main__":
    main()