# ================================
# Contact Book Application
# ================================

FILE_NAME = "contacts.txt"


# Function to Add Contact
def add_contact():
    print("\n----- Add New Contact -----")

    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{name},{phone},{email}\n")

    print("✅ Contact Added Successfully!\n")


# Function to View Contacts
def view_contacts():
    print("\n----- Contact List -----")

    try:
        with open(FILE_NAME, "r") as file:
            contacts = file.readlines()

            if len(contacts) == 0:
                print("No Contacts Found.\n")
                return

            for i, contact in enumerate(contacts, start=1):
                name, phone, email = contact.strip().split(",")

                print(f"\nContact {i}")
                print(f"Name  : {name}")
                print(f"Phone : {phone}")
                print(f"Email : {email}")

    except FileNotFoundError:
        print("No Contact File Found.\n")


# Function to Search Contact
def search_contact():
    search = input("\nEnter Name to Search: ").lower()

    found = False

    try:
        with open(FILE_NAME, "r") as file:
            for contact in file:
                name, phone, email = contact.strip().split(",")

                if search == name.lower():
                    print("\n✅ Contact Found")
                    print("Name :", name)
                    print("Phone:", phone)
                    print("Email:", email)
                    found = True
                    break

        if not found:
            print("❌ Contact Not Found.")

    except FileNotFoundError:
        print("No Contact File Found.")


# Main Menu
while True:
    print("\n==============================")
    print(" CONTACT BOOK APPLICATION")
    print("==============================")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        print("\nThank You for Using Contact Book!")
        break

    else:
        print("Invalid Choice! Please Try Again.")