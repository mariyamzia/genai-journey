# Program Eligibility checker

age = int(input("Enter your age: "))
edu = input("Completed 12th? (yes/no): ").strip().lower()

if age<18 or age>30:
    print("Not eligible: age")
elif edu!="yes":
    print("Not eligible: education")
else:
    print("Eligible")
