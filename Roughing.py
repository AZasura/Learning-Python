age = int(input("Enter your age: "))
if age >= 18:
    print("Adult")
else:
    print("Child")

password = int(input("Enter the passcode: "))
if password == 9410:
    print("You may access this service")
else:
    print("You are not welcomed")

Scores = int(input("Grade: "))
if Scores >= 75:
    print("Grade A")
elif Scores >= 65:
    print("Grade B")
elif Scores >= 45:
    print("Grade C")
else:
    Scores <= 44
    print("Failure")      

day = int(input("What day is it?"))

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")
else:
    print("Never Exists.")