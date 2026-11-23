a = 5    #int
b = 4.5  #float
c = 9j   #complex

#convert int into float
x = float(a)

#convert float into int
y = int(b)

#convert int to complex
z = complex(a)

print(x)
print(y)
print(z)

print(type(x))
print(type(y))
print(type(z))
print("Welcome")

print("===Using if's and comprisons===")
age = int(input("Enter your age: "))
if age >= 13:
    print("Welcome to the teenager's group")
    print("We have been waiting for you")

password = int(input("Enter the passkey: "))
if password == 1810:
    print("YOU ARE WELCOME MASTER.")