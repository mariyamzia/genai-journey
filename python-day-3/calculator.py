# Making a calculator using operators

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"The addition of two numbers is: {a+b}")
print(f"The subtraction of two numbers is: {a-b}")
print(f"The multiplication of two numbers is: {a*b}")
try:
          print(f"The division of two numbers is: {a//b}")
except:
          print("Cannot divide by zero.")
try:
        print(f"The remainder of two numbers is: {a%b}")
except:
         print("Cannot divide by zero.")                

print(f"The exponencial of two numbers is: {a**b}")

# a = input("What is your name? ").title().strip()
# b = input("What is your favorite programming language? ").title().strip()
# print(f"Hey {a}! nice to meet you and the {b} language is really great and fun to learn.")