import random
import string

passwords = {}

#load existing passwords from file
try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, password = line.strip().split(":")
            passwords[website] = password
except FileNotFoundError:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password ="".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("\nPassword Manager")
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Generate Password")
    print("4. View Specific Password")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        website = input("Enter Website Name: ")
        password = generate_password()
        passwords[website] = password
        with open("passwords.txt", "a") as file:
            file.write(f"{website}:{password}\n")
        print(f"Password for {website} added successfully! Generated Password: {password}")

    elif choice == '2':
        if not passwords:
            print("No passwords found.")
        else:
            print("Stored Passwords:")
            for website, password in passwords.items():
                print(f"Website: {website}, Password: {password}")

    elif choice == '3':
        print("Generated Password: ", generate_password())

    elif choice == '4':
        website = input("Enter Website Name: ")
        if website in passwords:
            print(f"Password for {website}: {passwords[website]}")
        else:
            print("Website not found.")

    elif choice == '5':     
        print("Exiting the password manager.")
        break
    else:
        print("Invalid choice. Please try again.")