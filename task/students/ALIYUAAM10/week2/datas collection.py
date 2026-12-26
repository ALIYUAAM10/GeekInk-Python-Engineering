# list
date_of_birth = []

#before
print(f"Before adding dates of birth: {date_of_birth}")

date_of_birth.append(input("Enter student date of birth:dd/mm/yyyy: ")).isdigit()
choice = int(input("Do you want to add another date of birth\n 1.yes/2.no): ").lower()) 
while choice != 2:
   if choice == 2:
            break
   else:
        date_of_birth.append(input("Enter student date of birth:dd/mm/yyyy: "))
        choice = int(input("Do you want to add another date of birth\n 1.yes/2.no): ").lower())
    