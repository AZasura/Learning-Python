total = 0
while True:
    n = int(input("Number (0 to stop): "))
    if n == 0:
        break
    total = total + n
    print(total)
print("Total:", total)

print("python".upper())
print("BIGSHOT".lower())
print("amani zelote lukumay".title())
print("hello".strip())
print("Bingo uni nini".replace("i","o"))

word = input("Word: ").lower()
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
print(len(word))


score = 0
region1 = input("The commercial city of Tanzania?: ")
if region1.lower() == "dar es salaam":
    print("Great.")
    score = score + 1
else:
    print("Wrong approach of the qn.")
region2 = input("The most famous city for accommodation?: ")
if region2.lower() == "arusha":
    print("Wonderful.")
    score = score + 1
else:
    print("Which World do you come from!!!!!")
print(f"You got {score}/2")