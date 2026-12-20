notice = "club on thursday at four"
words = notice.split()
print(words, len(words))
print("-".join(words))
print(notice.replace("four", "five"))
print(notice.count("o"), notice.find("thu"))
print(notice.startswith("club"))
