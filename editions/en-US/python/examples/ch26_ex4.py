names = ["Pia", "Edgar", "Kris", "Benny"]
dates = ["03-14", "11-02", "11-02", "03-14"]
seen = set()
for name, date in zip(names, dates):
    if date in seen:
        print("Birthday twin:", name, date)
    seen.add(date)
print(len(seen), "different birthdays")
