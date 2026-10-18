# Leap years from 1984 to 2028.
def is_leap(year):
    if year % 400 == 0:
        return True
    return year % 4 == 0 and year % 100 != 0


count = 0
for year in range(1984, 2029):
    if is_leap(year):
        print(year, end=" ")
        count = count + 1
print()
print(count, "leap years")
