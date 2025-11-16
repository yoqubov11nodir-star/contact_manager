import time
import os
import re

class Contact:
    def __init__(self, name, phone_number, email):
        self.name = name
        self.phone_number = phone_number
        self.email = email

contact1 = Contact("Vali", "+998935268547", "vali01ali@gmail.com")

baza = [contact1]

def clear_screen():
    time.sleep(0.3)
    os.system('cls')

def show_contact(s:list):
    for item in s:
        print(f"Name: {item.name}, Phone number: {item.phone_number}, Email: {item.email}")

def add_contact(s:list):
    name = input("Name: ")

    if not re.fullmatch("^[A-Za-z0-9_-]{3,15}$", name):
        print("Name is incorrect")
        return
    
    phone_number = input("Phone number: ")

    if not re.findall("^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$", phone_number):
        print("Phone number incorrect!")
        return

    email = input("Email: ")

    if not re.fullmatch("[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+", email):
        print("Email incorrect!")
        return

    overall = Contact(name, phone_number, email)

    s.append(overall)
    print("Your contact is add")

def delete_contact(s):
    delete = input("Delete user name: ")

    for item in s:
        if item.name == delete:
            s.remove(item)
            print("Your contact is delete")
            return
        
    print("User not found")

def contact_management(s:list):
    while True:
        clear_screen()
        choise = input(" 1. Show contact \n 2. Add contact \n 3. Delete contact \n 0. Exit \n Choose: ")
        if choise == "1":
            show_contact(s)
        elif choise == "2":
            add_contact(s)
        elif choise == "3":
            delete_contact(s)
        elif choise == "0":
            print("Program is finished")
            break
        else:
            print("Mistake")

        input("\nEnter to continue")
        clear_screen()

contact_management(baza)