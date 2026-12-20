def tablo(nr, minutes, tagad):
    if minutes < 1:
        return f"{nr:>3} tagad"
    if minutes > 20:
        h, m = divmod(tagad + minutes, 60)
        return f"{nr:>3} plkst. {h}:{m:02d}"
    return f"{nr:>3} pēc {minutes} min"

tagad = 14 * 60 + 10
for nr, minutes in [(7, 4), (3, 0), (12, 25)]:
    print(tablo(nr, minutes, tagad))
