name = input("Enter your name")
print(f"Hello {name}")

name = input("Enter your full three names")
print(f"Welcome {name}")
fav1 = input("What is your favourite drink?")
fav2 = input("What is your favourite food?")
fav3 = input("Whom would you like the most?")
fav4 = input("Which colour would you prefer?")
print(f"I will give you a cold {fav1} with {fav2} together  with {fav3} at a {fav4} coloured restaurant")
print(f"You are Warmly Welcome {name}")

import math
x = input("Enter a number")
#find the squre root of the number
y = math.sqrt(float(x))
print(f"The squre root of {x} is {y}")

y = True
while y == True:
   x = input("Enter a number:")
   try:
    x = float(x)
    y = False
   except:
     print("Wrong input, please try again")

print("Thank you!")

a = float(input("First number"))
b = float(input("Second number"))
print(a + b)

name = input("Enter your name:")
age = input("Enter your age:")
print(f"{name},next year you will be {int(age)+1} years old")