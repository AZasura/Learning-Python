age = int(input("Enter your age: "))
gender  = input("Gender: ")
if age >= 25 and age <= 50:
    print("Adult")
    print("True")
elif age >= 51:
    print("Old")
else:
    print("Not Adult")
if gender == "male" or "female":
    print("Welcome")

