import calendar

year = int(input("Entre year : "))
month = int(input("entre month : "))

cal = calendar.month(year, month)
print(cal)