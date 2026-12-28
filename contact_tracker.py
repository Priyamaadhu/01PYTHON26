names = ["Ram", "Gokul", "Lathika"]

phone_numbers = {
    "ram": "9876543210",
    "gokul": "9876543211",
    "lathika": "9876543212"
}

print("CONTACT TRACKER")
print("All Contacts:", names)

print("\nFirst two contacts:")
print(names[:2])


search_name = input("\nEnter contact name: ")



if search_name in phone_numbers:

    print("Contact found!")
    print("Old number:", phone_numbers[search_name])

    new_number = input("Enter new phone number: ")

    phone_numbers[search_name] = new_number

    print("Contact updated successfully!")
    print("New number:", phone_numbers[search_name])

else:
    print("Contact not found!")

print("\nUpdated Contact List:")
print(phone_numbers)