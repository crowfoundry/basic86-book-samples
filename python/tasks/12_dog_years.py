# TASK: Dog years
# POINTS: 10
# BOOK: 12
# GOAL: Ask for a dog's name and age, then print the age in dog years (times
# 7) and what it will be next year. TEST brings its own input.
# INPUT:
# Option
# 4
# END
# EXPECT:
# Dog's name? Age? Option is 4 in people years and 28 in dog years.
# Next year: 35
# END
# Dog years
name = input("Dog's name? ")
age = input("Age? ")
# TODO: why is 4 times 7 not 28 here? Fix it,
# then print next year's dog age too.
print(name, "is", age, "in people years and",
      age * 7, "in dog years.")
