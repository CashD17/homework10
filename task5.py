# task 5:

while True:
    print(" ")
    print("Welcome to the Program! ")
    print(" 1. Registration")
    print(" 2. Login")
    print(" 3. Stop Program")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        user_name = input("Enter your user name: ")
        email = input("Enter your email: ")
        password = input("Enter your password: ")
        print("Registration was Successful!")
    elif choice == 2:
        email2 = input("Enter your email: ")
        password2 = input("Enter your password: ")

        if email2 == email:
            print("Login was Successful! ")
        elif password2 == password:
            print("Login was Successful! ")
        else:
            print("Incorrect email or password")    
    elif choice == 3:
        print("The program has ended!")
        break