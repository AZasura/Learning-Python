day = int(input("What day is it?: "))

if day >= 1:
    print("Monday")
    if day >= 2:
        print("Tuesday")
    if day >= 3:
        print("Wednesday")
    if day == 4:
        print("Thursday")
""" if day == 5:
    print("Friday")
if day == 6:
    print("Saturday")
if day == 7:
    print("Sunday")
se:
    print("Never Exists.")"""

username = input("Username: ")
password  = input("Password: ")
if username == "admin":
    if password == "9410":
        print("Welcome to  the Estate,admin.")
    else:
        print("Wrong password.")

age = int(input("Enter age: "))
print( """Licence choice:
       1. False 
       2. True""")
has_license = input("License Choice: ")
if has_license == "1":
   has_license = False
elif has_license == "2":
   has_license = True

if age >= 18:
  if has_license == True:
    print("You can drive")
  elif has_license == False:
    print("You need a license")
else:
  print("You are too young to drive")

