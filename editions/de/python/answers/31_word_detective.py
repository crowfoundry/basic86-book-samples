# Wortdetektiv: Wörter, das längste Wort,
# Wörter, die rückwärts gleich sind, Vokale.
satz = ("Pia strickt nun stets am Fenster "
        + "und Option liegt neben ihr")
woerter = satz.split()
print("Wörter:", len(woerter))

laengstes = ""
for wort in woerter:
    if len(wort) > len(laengstes):
        laengstes = wort
print("Längstes:", laengstes)

gleich = []
for wort in woerter:
    # [::-1] liest das Wort rückwärts
    if len(wort) > 1 and wort == wort[::-1]:
        gleich.append(wort)
print("Rückwärts gleich:", " ".join(gleich))

vokale = 0
for z in satz.lower():
    if z in "aeiou":
        vokale = vokale + 1
print("Vokale:", vokale)
