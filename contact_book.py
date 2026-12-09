
import json
import os

FILE_NAME = "contacts.json"


# Load contacts from JSON file
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data
        return []

    except (json.JSONDecodeError, OSError):
        return []


# Save contacts to JSON file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# Add contact
def add_contact(contacts):
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    save_contacts(contacts)
    print("Contact added successfully!")


# List contacts
def list_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    for i, contact in enumerate(contacts, start=1):
        print(f"\nContact {i}")
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])


# Search contact
def search_contact(contacts):
    keyword = input("Enter name to search: ").strip().lower()

    matches = [
        c for c in contacts
        if keyword in c["name"].lower()
    ]

    if matches:
        for contact in matches:
            print(contact)
    else:
        print("Contact not found.")


# Edit contact
def edit_contact(contacts):
    name = input("Enter name to edit: ").strip().lower()

    for contact in contacts:
        if name == contact["name"].lower():
            contact["name"] = input("New name: ").strip()
            contact["phone"] = input("New phone: ").strip()
            contact["email"] = input("New email: ").strip()

            save_contacts(contacts)
            print("Contact updated successfully!")
            return

    print("Contact not found.")


# Delete contact
def delete_contact(contacts):
    name = input("Enter name to delete: ").strip().lower()

    for contact in contacts:
        if name == contact["name"].lower():
            contacts.remove(contact)
            save_contacts(contacts)
            print("Contact deleted successfully!")
            return

    print("Contact not found.")


# Main menu
def main():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. List Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            list_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            edit_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Thank you for using Contact Book!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
