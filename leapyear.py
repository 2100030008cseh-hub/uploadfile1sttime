year=int(input("Enter a year: "))
leapyear=False
if (year/100==0) and (year/400!=0):
    leapyear=False
    print(f"{year} is not a leap year.")
elif (year%4==0):
    leapyear=True
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
    