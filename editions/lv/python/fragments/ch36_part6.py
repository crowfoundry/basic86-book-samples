assert nobidit("abc", 3) == "def"
assert nobidit("xyz", 3) == "abc"
assert nobidit("a b", 1) == "b c"
for vards in ["opcija", "zm801", ""]:
    for k in range(-30, 30):
        atpakal = nobidit(nobidit(vards, k), -k)
        assert atpakal == vards, vards
