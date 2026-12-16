# Excercise 1

# name = input("What is your full name? ")

# # useing .replace() and .strip() to clean the whitespaces
# clean_name = name.replace(" ", "").strip()

# # another method to clean the whitespaces
# clean_name = "".join(name.split())
# print(f"Hey {name}!. Your name in uppercase looks like this: {name.upper()}, and in lowercase {name.lower()}.\nIt has {len(clean_name)} characters. And in title case: {name.title()}")

# Excercise 2

# word = input("Enter any word here... ")

# # string works:  string[start:stop:step]
# print(f"The first character of the word is {word[0]} and the last is {word[-1]} and the reverse word would be {word[::-1]}")

# Exercise 3

# me = "My name is Mariyam Zia and I\"am learning python\nand it is fun to learn\nand sometime frustating😫"
# print(me)

# Exercise 4  prints the part before @ and after @
# ziamariyam38@gamil.com
# email = input("Enter email here... ")
# one = email.find("@")
# two = email[0:one]

# # three = email[:two]  #ERROR!
# # varibale three is an error: because two in an string so it can't concatinate
# three = email[one+1:]
# print(two,three)

# Exercise 5

# int() is invalid for float values: ValueError:
# num = float(input("Enter first number: "))
# num1 = float(input("Enter second number: "))
# print(f"Sum of two numbers is: {num+num1}")

# Exercise 6
# word counter
# sen = input("Enter any sentence.. ")
# total = sen.lower().count("a")
# print(f"{sen.replace(" ", "-")} and there is {total} a in this sentence")

# String methods:
# Important interview question: Strings are immutable, 
# it means if we apply any string method on a string the string itself won't change and it makes another copy of that string.

string = "Mariyam"
print(string.upper())  #makes a copy of original string
print(string)  #prints actual string

s = "Nooraaaaaaaaaaaaaaaaaa"
print(s)


print(s.rstrip("a"))   #this method removes the trailing characters