# TASK: Leap years
# POINTS: 15
# BOOK: 21
# GOAL: Write is_leap(year): divisible by 4 but not by 100, or divisible by
# 400. Print every leap year from 1984 to 2028 on one line, then how
# many.
# EXPECT:
# 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028 
# 12 leap years
# END
# Leap years
def is_leap(year):
    # TODO: the whole rule, not only half of it.
    return year % 4 == 0


count = 0
for year in range(1984, 2029):
    if is_leap(year):
        print(year, end=" ")
        # TODO: count the leap years too.
print()
print(count, "leap years")
