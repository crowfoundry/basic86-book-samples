assert forskjut("abc", 3) == "def"
assert forskjut("xyz", 3) == "abc"
assert forskjut("a b", 1) == "b c"
for o in ["option", "zm801", ""]:
    for k in range(-30, 30):
        tillbaka = forskjut(forskjut(o, k), -k)
        assert tillbaka == o, o
