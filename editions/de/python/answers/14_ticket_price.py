# Museumskarten, von den Jüngsten aufwärts
# geprüft: Der erste wahre Weg wird genommen.
alter = int(input())

if alter < 7:
    art = "frei"
    preis = 0
elif alter < 16:
    art = "Kind"
    preis = 150
elif alter < 65:
    art = "Erwachsener"
    preis = 300
else:
    art = "Senior"
    preis = 150

print(f"Alter {alter}: {art}, {preis} c")
