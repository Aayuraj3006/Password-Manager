# README – Password Manager (Python)

## Project Title

**Password Manager Using Python**

## Project Description

This project is a simple **Password Manager** built using Python. It allows users to securely store, generate, and retrieve passwords for different websites. Passwords are saved in a text file so they remain available even after the program is closed.

The project demonstrates the use of **Python dictionaries, loops, conditional statements, file handling, and random password generation**, making it a practical real-world application for beginners.

---

## Features

### 1. Add Password

* Enter a website name.
* Automatically generate a secure random password.
* Store the website and password in a dictionary.
* Save the data to `passwords.txt`.

### 2. View All Passwords

* Display all stored website names and passwords.

### 3. Generate Password

* Create a strong random password without saving it.

### 4. View Specific Password

* Search for a website.
* Display its stored password if available.

### 5. Exit

* Close the application safely.

---

## Python Concepts Used

### 1. Dictionary

A dictionary is used to store website names as **keys** and passwords as **values**.

Example:

```python
passwords = {
    "gmail": "Ab@12Xy9",
    "facebook": "Qw#89Lm2"
}
```

---

### 2. Loops

A `while True` loop keeps the menu running until the user selects **Exit**.

Example:

```python
while True:
    # Display menu
```

---

### 3. Conditional Statements

`if`, `elif`, and `else` are used to process the user's menu choice.

Example:

```python
if choice == '1':
    # Add Password
elif choice == '2':
    # View Passwords
else:
    print("Invalid Choice")
```

---

### 4. Random Module

The `random` module generates secure passwords by selecting random characters.

Modules used:

```python
import random
import string
```

Password characters include:

* Uppercase letters
* Lowercase letters
* Numbers
* Special symbols

---

### 5. File Handling

Passwords are permanently stored in **passwords.txt**.

Reading data:

```python
with open("passwords.txt", "r") as file:
```

Writing data:

```python
with open("passwords.txt", "a") as file:
```

This ensures that saved passwords are available every time the program starts.

---

## Files Used

| File Name             | Purpose                       |
| --------------------- | ----------------------------- |
| `password_manager.py` | Main Python program           |
| `passwords.txt`       | Stores website-password pairs |

---

## Menu

```text
Password Manager

1. Add Password
2. View Passwords
3. Generate Password
4. View Specific Password
5. Exit
```

---

## Sample Output

```text
Password Manager

1. Add Password
2. View Passwords
3. Generate Password
4. View Specific Password
5. Exit

Enter your choice: 1

Enter Website Name: gmail

Password for gmail added successfully!
Generated Password: Ab@12Xy9

Enter your choice: 2

Stored Passwords:
Website: gmail, Password: Ab@12Xy9

Enter your choice: 4

Enter Website Name: gmail
Password for gmail: Ab@12Xy9

Enter your choice: 5
Exiting the password manager.
```

---

## Advantages

* Automatically generates strong passwords.
* Stores passwords permanently using file handling.
* Easy to use with a menu-driven interface.
* Demonstrates multiple Python concepts in one project.
* Useful as a beginner-friendly real-world application.

---

## Learning Outcomes

After completing this project, you will understand:

* How to use **Python dictionaries** for data storage.
* How to implement **menu-driven programs** using loops.
* How to use **conditional statements** for decision making.
* How to generate random passwords using the **random** and **string** modules.
* How to read from and write to files using **file handling**.
* How to build a simple real-world password management application using Python.
