# Museibiljetter, kontrollerade från den
# yngsta och uppåt: första sanna vägen tas.
alder = int(input())

if alder < 7:
    sort = "gratis"
    pris = 0
elif alder < 16:
    sort = "barn"
    pris = 150
elif alder < 65:
    sort = "vuxen"
    pris = 300
else:
    sort = "pensionär"
    pris = 150

print(f"Ålder {alder}: {sort}, {pris} c")
