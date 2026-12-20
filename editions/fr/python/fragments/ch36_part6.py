assert decaler("abc", 3) == "def"
assert decaler("xyz", 3) == "abc"
assert decaler("a b", 1) == "b c"
for mot in ["option", "zm801", ""]:
    for k in range(-30, 30):
        retour = decaler(decaler(mot, k), -k)
        assert retour == mot, mot
