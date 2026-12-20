voti = ["mele", "salatini", "mele",
        "carote", "mele", "salatini"]
conteggio = {}
for merenda in voti:
    voti_finora = conteggio.get(merenda, 0)
    conteggio[merenda] = voti_finora + 1
print(conteggio)
