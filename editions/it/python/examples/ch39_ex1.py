def tabellone(bus, minuti, adesso):
    if minuti < 1:
        return f"{bus:>3} in arrivo"
    if minuti > 20:
        h, m = divmod(adesso + minuti, 60)
        return f"{bus:>3} alle {h}:{m:02d}"
    return f"{bus:>3} fra {minuti} min"

adesso = 14 * 60 + 10
for bus, minuti in [(7, 4), (3, 0), (12, 25)]:
    print(tabellone(bus, minuti, adesso))
