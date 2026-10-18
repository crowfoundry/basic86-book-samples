shelves = {"Pixel Art": 7, "Knitting": 3,
           "The Lighthouse Cat": 12}
shelves["Dragons"] = 9
shelves["Pixel Art"] = 2
del shelves["The Lighthouse Cat"]
for title, shelf in shelves.items():
    print(f"{title:<12}shelf {shelf}")
