secret = "1900"
attempts = 0
user_input = input("Enter password: ")

while user_input != secret:
    attempts += 1
    if attempts >= 3:
        print("Too many incorrect attempts. Access denied.")
        break
    print("Incorrect password. Please try again.")
    user_input = input("Enter password: ")
if user_input == secret:
    print("Access granted.")