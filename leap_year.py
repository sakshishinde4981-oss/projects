year = int(input("Entre a year : "))

#every century year are leap year
#divided by 100 means century year (ending with 00)
# century year divided by 400 is leap year 

if(year % 400 == 0) and (year % 100 == 0):
    print(f"{year} is a leap year".format(year))

#not divided by 100 means not a century year
#year divided by 4 is a leap year
elif (year % 4 == 0) and (year % 100 != 0):
    print(f"{year} is a leap year.")

# if both conditions are false then year is not leap year 
else :
    print(f"{year} are not leap year.")