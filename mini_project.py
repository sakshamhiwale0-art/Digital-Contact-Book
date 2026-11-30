contacts = []

# Function to Add Contact
def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)

    print("Contact Added Successfully!")


# Function to Search Contact
def search_contact():
    name = input("Enter Name to Search: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("\nContact Found!")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            return

    print("Contact Not Found!")


# Function to Update Contact
def update_contact():
    name = input("Enter Name to Update: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():

            print("Enter New Details")

            contact["name"] = input("Enter New Name: ")
            contact["phone"] = input("Enter New Phone: ")
            contact["email"] = input("Enter New Email: ")

            print("Contact Updated Successfully!")
            return

    print("Contact Not Found!")


# Function to Delete Contact
def delete_contact():
    name = input("Enter Name to Delete: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():

            contacts.remove(contact)

            print("Contact Deleted Successfully!")
            return

    print("Contact Not Found!")


# Function to Display All Contacts
def view_contacts():

    if len(contacts) == 0:
        print("No Contacts Available!")

    else:
        print("\n===== CONTACT LIST =====")

        for contact in contacts:
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("------------------------")


# Main Menu
while True:

    print("\n===== DIGITAL CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. View All Contacts")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        search_contact()

    elif choice == "3":
        update_contact()

    elif choice == "4":
        delete_contact()

    elif choice == "5":
        view_contacts()

    elif choice == "6":
        print("Thank You for Using Digital Contact Book!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
