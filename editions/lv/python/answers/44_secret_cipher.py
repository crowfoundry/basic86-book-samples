# Slepenais šifrs, pierādīts ar assert.
def nobidit(teksts, k):
    """Pārbīda mazos burtus par k vietām."""
    rezultats = ""
    for ch in teksts:
        if "a" <= ch <= "z":
            vieta = ord(ch) - ord("a")  # 0..25
            vieta = (vieta + k) % 26
            rezultats += chr(vieta + ord("a"))
        else:
            rezultats += ch  # nav mazais burts
    return rezultats


assert nobidit("abc", 1) == "bcd", "vārds"
assert nobidit("xyz", 3) == "abc", "loks"
assert nobidit("a b", 1) == "b c", "atstarpe"
noslepums = nobidit("opcija", 5)
atpakal = nobidit(noslepums, -5)
assert atpakal == "opcija", "atpakaļ"
print("Visas 4 pārbaudes izturētas.")

zimite = "udgldwruv dwndo lu dxnvwv"
print(nobidit(zimite, -3))
