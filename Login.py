#Simple login sistem.

#creat a dictionary to usernames and passwords

user_credentials = {
    "Nailon":   "njp302008"
}

#creat a function

def login():
    username = input("Enter your username:")
    password = input("Enter your password:")
    
    # check if the username exists and the password matches
    
    if username in user_credentials and user_credentials [username] == password:
       print(f"login sucessfull, welcome, {username}!")
    else:
        print("invalid username or password, please try again")
#call the function 
login()