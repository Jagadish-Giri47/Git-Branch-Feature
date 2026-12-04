#Login Page of Project

print("Welcome to the Login page")

username=input("Enter your username: ")
password=input("Enter Your Password: ")

#Check if the userName and password are correct
if username=="admin" and password=="password":
    print("Login Sucessfull")
else:
    print("Login faild. Please try again.")
    