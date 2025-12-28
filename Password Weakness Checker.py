#Welcome to my Password Weakness Checker

while True:
     #password for our User
    password = input("Make a password: ")

#if loops
    if len(password) >=6 and ("*" in password or "%" in password or "&" in password) and any (char.isdigit() for char in password):
        print("Hey, your Password is saved, good Job!")
        break
    else:
            print("Try again,here is one hint try to use those in you Password(*,%,&) and use Numbers")