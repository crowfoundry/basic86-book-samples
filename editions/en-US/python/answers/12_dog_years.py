# Dog years: input always gives text,
# so the age becomes a number with int().
name = input("Dog's name? ")
age = int(input("Age? "))

print(name, "is", age, "in people years and",
      age * 7, "in dog years.")
print("Next year:", (age + 1) * 7)
