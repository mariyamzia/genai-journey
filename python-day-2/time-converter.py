# time converter

time = float(input(("Enter time in minutes: ")))
hour = int(time//60)
minutes = int(time%60)
sec = int((time*60)%60)
print(f"{hour} hours {minutes} minutes {sec} seconds")