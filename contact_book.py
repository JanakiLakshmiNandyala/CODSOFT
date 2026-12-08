def contact_book():
    contacts = []

    while True:
        print("\n--- CONTACT BOOK MENU ---")
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            name = input("Enter Name: ").strip()
            phone = input("Enter Phone Number: ").strip()
            email = input("Enter Email: ").strip()
            address = input("Enter Address: ").strip()

            contacts.append({
                "name": name,
                "phone": phone,
                "email": email,
                "address": address
            })
            print(f"\nContact '{name}' added successfully!")

        elif choice == '2':
            if not contacts:
                print("\nNo contacts saved yet.")
            else:
                print("\n--- Saved Contacts ---")
                for idx, c in enumerate(contacts, start=1):
                    print(f"{idx}. {c['name']} | Phone: {c['phone']}")

        elif choice == '3':
            query = input("Search by Name or Phone Number: ").lower().strip()
            found = [
                c for c in contacts
                if query in c["name"].lower() or query in c["phone"]
            ]
            if not found:
                print("\nNo matching contacts found.")
            else:
                print("\n--- Search Results ---")
                for c in found:
                    print(f"Name: {c['name']} | Phone: {c['phone']} | Email: {c['email']} | Address: {c['address']}")

        elif choice == '4':
            name_to_update = input("Enter the exact name of the contact to update: ").lower().strip()
            for c in contacts:
                if c["name"].lower() == name_to_update:
                    print("Leave blank to keep current value.")
                    new_phone = input(f"New Phone ({c['phone']}): ").strip()
                    new_email = input(f"New Email ({c['email']}): ").strip()
                    new_address = input(f"New Address ({c['address']}): ").strip()

                    if new_phone:
                        c["phone"] = new_phone
                    if new_email:
                        c["email"] = new_email
                    if new_address:
                        c["address"] = new_address

                    print(f"\nContact '{c['name']}' updated!")
                    break
            else:
                print("\nContact not found.")

        elif choice == '5':
            name_to_delete = input("Enter the exact name of the contact to delete: ").lower().strip()
            for idx, c in enumerate(contacts):
                if c["name"].lower() == name_to_delete:
                    contacts.pop(idx)
                    print(f"\nContact '{c['name']}' deleted!")
                    break
            else:
                print("\nContact not found.")

        elif choice == '6':
            print("Closing Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice! Please select a number between 1 and 6.")

if __name__ == "__main__":
    contact_book()
