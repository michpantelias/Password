user_info= {"user1": "00000",
            "user2": "00001",
            "user3": "00010",
            "user4": "00011"
}

password= None

def login(password):
    attempt= None
    password= user_info[user]
    number_of_attempts= 0
    while attempt!= password and number_of_attempts< 3:
        attempt= input("Enter your password: ")
        number_of_attempts= number_of_attempts + 1
    if password == attempt:
        print("The password is correct")
    else:
        print("Out of attempts")



user= input("Enter your username: ")
if user in user_info:
    login(password)
else:
    print("User does not exist")
    print("Do you want to create new user?")
    q= input("Press Y/N ")
    if q== "Y" or q== "y" or q== "yes" or q== "Yes":
        new_user= input("Enter new username: ")
        user_info[new_user]= input("Enter new password: ")
        user= input("Enter your username: ")
        login(password)
    elif q== "N" or q== "n" or q== "no" or q== "No":
        print("Try loging in again with existing user")
    else:
        print("Not a yes or no answer")