#GRADE CHECKER
# This program checks if a student has passed or failed based on their grade.
grade = input("Enter your grade: ")
grade = int(grade)  # Convert the input to an integer

if grade >= 90:
    print("You passed with an A!")
elif grade >= 80:
    print("You passed with a B!")
elif grade >= 70:
    print("You passed with a C!")
elif grade >= 60:
    print("You passed with a D!")
else:
    print("You failed. Try again.")