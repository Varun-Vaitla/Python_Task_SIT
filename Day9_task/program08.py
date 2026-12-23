import datetime

birth_year = int(input("Enter your birth year: "))

current_year = datetime.datetime.now().year

age = current_year - birth_year

print("Your age:", age)

if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible")