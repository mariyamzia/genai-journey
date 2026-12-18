# Number checker:

# num = float(input("Enter a number: "))
# if num<0:
#     print("Number is negative.")
# elif num==0:
#     print("Number is zero.")
# else:
#     print("Number is positive.")

# Age checker:

# age = int(input("Enter your age: "))
# if age<10:
#     print("Child.")
# elif age<19:
#     print("Teen.")
# elif age>=19 and age<=30:
#     print("Adult.")
# else:
#     print("Senior.")


# Age teller:

# age = int(input("What is your age? "))
# print("Next year your age will be", age+1)

# Even odd checker and  divide by 5 or not

# num = float(input("Enter a number: "))
# if num%2==0:
#     print("Number is even.")
# else:
#     print("Number is odd.")


# if num%5==0:
#     print("Divisible by 5.")
# else:
#     print("Not divivsible by 5.")

# Largest number checker:


print("Enter three numbers to check the largest... ")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))


if num1>=num2 and num1>=num3:
    print(num1, "is the largest.")
elif num2>=num1 and num2>=num3:
    print(num2, "is the largest.")
else:
    print(num3, "is the largest.")
