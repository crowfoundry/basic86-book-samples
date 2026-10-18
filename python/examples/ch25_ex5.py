votes = ["apples", "pretzels", "apples",
         "carrots", "apples", "pretzels"]
count = {}
for snack in votes:
    count[snack] = count.get(snack, 0) + 1
print(count)
