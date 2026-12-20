aushang = "club am donnerstag um vier"
woerter = aushang.split()
print(woerter, len(woerter))
print("-".join(woerter))
print(aushang.replace("vier", "fünf"))
print(aushang.count("u"), aushang.find("don"))
print(aushang.startswith("club"))
