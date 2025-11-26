user_name = input("Enter your username: ")
if(user_name == "Azam"):
    print("username is valid")
    password = input("Enter your password: ")
    if(password == "1234"):
        print("login successful")
    else:
        print("password is invalid")
else:
    print("username not valid")