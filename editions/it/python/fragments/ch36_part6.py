assert sposta("abc", 3) == "def"
assert sposta("xyz", 3) == "abc"
assert sposta("a b", 1) == "b c"
for parola in ["option", "zm801", ""]:
    for k in range(-30, 30):
        indietro = sposta(sposta(parola, k), -k)
        assert indietro == parola, parola
