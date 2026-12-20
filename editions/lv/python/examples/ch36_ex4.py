def nobidit(teksts, k):
    rezultats = ""
    for ch in teksts:
        if "a" <= ch <= "z":
            vieta = ord(ch) - ord("a")
            vieta = (vieta + k) % 26
            ch = chr(vieta + ord("a"))
        rezultats += ch
    return rezultats

noslepums = nobidit("tiekamies ceturtdien", 3)
print(noslepums)
print(nobidit(noslepums, -3))
