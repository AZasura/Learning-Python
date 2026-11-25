age = int(input("Enter your age: "))
gender  = input("Gender: ")
if age >= 25 and age <= 50:
    print("Adult.")
    print("True.")
elif age >= 51:
    print("Old.")
else:
    print("Not Adult.")
if gender == "male" or "female":
    print("Welcome.")

age = int(input("Enter your age: "))
if age < 5 or age > 50:
    print(f"Free to Pass since you are {age}.")
else:
    print(f"Pay up since you are {age}.")
x = int(input("Your fav number: "))
if x >= 1 and x <= 20:
    print("In Ranges from 1 to 20.")
else:
    print("No access.")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
if not a > b:
    print("b is greater than a ")
    print(f"{b}is much greater compared to {a}")