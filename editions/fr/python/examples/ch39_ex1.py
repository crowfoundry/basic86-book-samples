def afficheur(bus, minutes, maintenant):
    if minutes < 1:
        return f"{bus:>3} à l'approche"
    if minutes > 20:
        h, m = divmod(maintenant + minutes, 60)
        return f"{bus:>3} à {h}h{m:02d}"
    return f"{bus:>3} dans {minutes} min"

maintenant = 14 * 60 + 10
for bus, minutes in [(7, 4), (3, 0), (12, 25)]:
    print(afficheur(bus, minutes, maintenant))
