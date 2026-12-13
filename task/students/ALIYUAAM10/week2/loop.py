#"Student subject  grade calculator"
name = input("Enter your name: ")
score = input("Enter your score: ")
if score.isdigit():
    score = int(score)
    if score >= 70:
        grade = ("A", "Keep up the good work!")
    elif score >= 60:
        grade = ("B", "Good job!")
    elif score >= 50:
        grade = ("C", "You can do better!")
    elif score >= 40:
        grade = ("D", "Keep trying!")
    else:
        grade = ("F", "You need to improve.")
    print(f"{name}, your grade is: {grade[0]} - {grade[1]}")