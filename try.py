score = int(input("Scores: "))
attendance = int(input("Attendancy: "))
print("""Submissions done:
           1.False
           2.True""")
submissions = input("Submissions: ")
if submissions == 1:
  submissions = False
elif submissions == 2:
  submissions = True
  
if score >= 50:
  if attendance >= 90:
    if submissions:
      print("Pass with good standing")
    else:
      print("Pass but missing assignment")
  else:
    print("Pass but low attendance")
else:
  print("Fail")