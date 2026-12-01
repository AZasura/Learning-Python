print("For loops.")
for i in range(3):
    print("Welcome")

x = range(0,10,2)
#display x
print(x)
#in list
print(list(x))

a = int(input("Concept of: "))
for i in range(5,11):
    print(a,"x",i,"=",a*i)

b = int(input("Table of: "))
for i in range(0,51,5):
    print(b,"+",i,"=",b+i)

total = 0
for i in range(1,16):
    total = total + i
print("Sumation:", total)

count = 5
for x in range(0,21):
    if x % 2 == 0:
      count = count + 1
print("Numbers:", count)