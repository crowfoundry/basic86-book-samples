# Option's label: every value and its kind.
name = "Option"
age = 4
weight = 7.5
good_dog = True

print("Name:", name,
      "(" + type(name).__name__ + ")")
print("Age:", age,
      "(" + type(age).__name__ + ")")
print("Weight:", weight,
      "(" + type(weight).__name__ + ")")
print("Good dog:", good_dog,
      "(" + type(good_dog).__name__ + ")")

# typed as text: turn it into a number first
age_text = "4"
print("Age next year:", int(age_text) + 1)
