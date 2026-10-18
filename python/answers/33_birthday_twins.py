# Birthday twins: which dates are shared?
members = [
    ("Pia", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

# a dict from each date to a list of names
by_date = {}
for name, date in members:
    if date not in by_date:
        by_date[date] = []
    by_date[date].append(name)

for date in sorted(by_date):
    names = by_date[date]
    if len(names) > 1:
        print(f"{date}:", ", ".join(names))

# a set keeps every month only once
months = {date[:2] for name, date in members}
print("Different months:", len(months))
