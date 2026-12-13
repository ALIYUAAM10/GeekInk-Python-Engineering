secret = "aam00190"
username =input("Enter your username: ")
while username != secret:
    print("Incorrect username. Please try again.")
    username = input("Enter your username: ")
print("Username accepted.")
