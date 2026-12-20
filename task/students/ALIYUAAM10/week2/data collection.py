# list
names = []

#before
print(f"Before adding names: {names}")

names.append(input("Enter student name: "))
choice = int(input("Do you want to add another name\n 1.yes/2.no): ").lower()) 
while choice != 2:
   if choice == 2:
            break
   else:
        names.append(input("Enter student name: "))
        choice = int(input("Do you want to add another name\n 1.yes/2.no): ").lower())
    