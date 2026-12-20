def anzeige(bus, minuten, jetzt):
    if minuten < 1:
        return f"{bus:>3} jetzt"
    if minuten > 20:
        h, m = divmod(jetzt + minuten, 60)
        return f"{bus:>3} um {h}:{m:02d}"
    return f"{bus:>3} in {minuten} Min"

jetzt = 14 * 60 + 10
busse = [(7, 4), (3, 0), (12, 25)]
for bus, minuten in busse:
    print(anzeige(bus, minuten, jetzt))
