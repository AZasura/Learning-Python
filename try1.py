total = 0
while True:
    n = int(input("Number (0 to stop): "))
    if n == 0:
        break
    total = total + n
    print(total)
print("Total:", total)