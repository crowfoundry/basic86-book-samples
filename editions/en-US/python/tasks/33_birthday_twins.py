# TASK: Birthday twins
# POINTS: 10
# BOOK: 26
# GOAL: From the list of (name, birthday) pairs, print the dates that more
# than one member shares, with their names, sorted by date; then how
# many different months appear (with a set comprehension).
# EXPECT:
# 03-14: Pia, Benny
# 11-02: Edgar, Lina, Kris
# Different months: 6
# END
# Birthday twins
members = [
    ("Pia", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

for name, date in members:
    print(date + ":", name)
# TODO: collect the names for each date in a dict,
# print only shared dates, sorted, then count the
# different months with a set comprehension.
