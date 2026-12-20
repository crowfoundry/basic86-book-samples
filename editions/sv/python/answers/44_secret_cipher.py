# Det hemliga chiffret, bevisat med assert.
def forskjut(text, k):
    """Flyttar varje liten bokstav k steg."""
    resultat = ""
    for tecken in text:
        if "a" <= tecken <= "z":
            plats = ord(tecken) - ord("a")
            plats = (plats + k) % 26  # 0..25
            resultat += chr(plats + ord("a"))
        else:
            resultat += tecken  # oförändrat
    return resultat


assert forskjut("abc", 1) == "bcd", "känt ord"
assert forskjut("xyz", 3) == "abc", "rundgång"
assert forskjut("a b", 1) == "b c", "glapp"
hemligt = forskjut("option", 5)
assert forskjut(hemligt, -5) == "option", "tbx"
print("Alla 4 kontroller gick igenom.")

lapp = ("ydwwhqnrnduhq äu iruwidudqgh "
        + "lqwh wlooåwhq")
print(forskjut(lapp, -3))
