name = input("Enter your name: ")
birth = input("Date of birth: ")
level = input("Class: ")
physics = int(input("Physics: ")) 
math = int(input("Math: "))
computer = int(input("Computer: "))
total = physics + math + computer
average = total // 3

print("=======REPORT CARD=======")
print("Full Name:", name)
print("Date of birth:", birth)
print("Class:", level)
print("   ======SCORES======   ")
print("Physics:", physics)
print("Math:", math)
print("Computer:", computer)
print("Total:", total)
print("Average:", average)
if average >= 75:
    print("Grade: A")
elif average >= 65 and average <= 74:
    print("Grade: B")
elif average >= 45 and average <= 64:
    print("Grade: C")
else:
    print("Grade: D")
if average >= 65:
    print("Results: Promoted.")
else:
    print("Results: Repeat.")
print("      'THANK YOU'      ")
print("=========================")
print("I am pleased with this work.")