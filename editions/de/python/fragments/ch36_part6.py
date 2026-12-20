assert verschiebung("abc", 3) == "def"
assert verschiebung("xyz", 3) == "abc"
assert verschiebung("a b", 1) == "b c"
for wort in ["option", "zm801", ""]:
    for k in range(-30, 30):
        zurueck = verschiebung(
            verschiebung(wort, k), -k)
        assert zurueck == wort, wort
