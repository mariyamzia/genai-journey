# Practice using string methods

# a = input("Enter any sentence... ")
# print(a.upper(), a.lower(), a.swapcase())

# b = input("Enter a word here... ")
#print(b.startswith("a,e,i,o,u"))   # gives false even the word starts with "e"
# FIX:  use double parantheses ()

# print(b.startswith(("a","e","i","o","u")))

# c = "   heloo world   "
# print(len(c))
# print(len(c.strip()))   # remove space from both sides
# print(c)
# print(c.lstrip())  # remove space from left side
# print(c.rstrip())  # remove space from right side

# d = "$$$50.00"
# print(d.lstrip("$"))   #  remove char from left
# e = "50.00~~~~"
# print(e.rstrip("~"))    #  remove char from right

# f =   "I am what I am,and now this is I am right now"
# print(f.count("I"))
# print(f.count("am"))
# print(f.find("now"))

# first = f.find("now")
# second = f.find("now", first+1)   # find the 2nd occurence
# print(second)
# print(f.rfind("now"))    # find the 2nd occurence

# print(f.index("a"))   # ValueError: substring not found
# print(f.find("a"))   # gives -1 instead of error if the string is empty


# g = "I am Mariyam and i am learning"
# print(g.replace(" ", "_"))

# how .replace() works:  string.replace(old, new, count)

# print(g.replace(" ","_",2))  # replce only two spaces

# h = "python,ai,learn,code"
# sp =  h.split(",")
# print(len(sp))
# print("|".join(sp))

# Practice Challenge: The Messy Tag Cleaner

word = input("Enter a list of tags with comma.. ")
clean_input = word.strip()
cap = clean_input.lower().replace(",","_",2)
key_word = word.find("python")
print(f"The list with spaces: {clean_input}\n Replace space with underscore {cap}\nThe index of python is{key_word}")