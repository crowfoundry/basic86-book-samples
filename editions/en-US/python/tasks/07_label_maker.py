# TASK: Label maker
# POINTS: 10
# BOOK: 8
# GOAL: Make Option's label: each value with the name of its kind. Then turn
# the age, typed as text, into a number and add one.
# EXPECT:
# Name: Option (str)
# Age: 4 (int)
# Weight: 7.5 (float)
# Good dog: True (bool)
# Age next year: 5
# END
# Option's label
name = "Option"
age = 4
weight = 7.5
good_dog = True

print("Name:", name, "(" + type(name).__name__ + ")")
# TODO: the same for age, weight and good_dog.

age_text = "4"
# TODO: this line stops with a TypeError. Fix it.
print("Age next year:", age_text + 1)
