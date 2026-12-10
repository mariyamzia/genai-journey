# time converter

# time = float(input(("Enter time in minutes: ")))
# hour = int(time//60)
# minutes = int(time%60)
# sec = int((time*60)%60)
# print(f"{hour} hours {minutes} minutes {sec} seconds")

time = float(input("Enter time in seconds: "))
hour = int(time//3600)
minute = (int(time%3600)//60)
secd = time%60
print((f"{hour} hours {minute} minutes {secd:,.2f} seconds in {time} seconds"))