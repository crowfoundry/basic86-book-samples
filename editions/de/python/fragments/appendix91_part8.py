try:
    preis = int(zeile)
except ValueError as e:
    print("Kein Preis:", e)
finally:
    print("Immer")
raise ValueError("Kekse nie unter null")
assert durchschnitt([7]) == 7, "eine Note"
