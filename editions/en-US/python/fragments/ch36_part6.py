assert shift("abc", 3) == "def"
assert shift("xyz", 3) == "abc"
assert shift("a b", 1) == "b c"
for word in ["option", "zm801", ""]:
    for k in range(-30, 30):
        back = shift(shift(word, k), -k)
        assert back == word, word
