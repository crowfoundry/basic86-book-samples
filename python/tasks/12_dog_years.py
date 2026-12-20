# TASK: Dog years
# POINTS: 10
# BOOK: 12
# GOAL: Ask for a dog’s name and age. For this exercise, count seven dog years
# for each calendar year. Print the result for this year and next year.
# TEST supplies its own answers to your questions, so keep the prompts
# as shown.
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
