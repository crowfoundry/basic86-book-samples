# Muzeja biļetes, pārbaudot no jaunākajiem:
# iet pa pirmo patieso ceļu.
vecums = int(input())

if vecums < 7:
    veids = "bezmaksas"
    cena = 0
elif vecums < 16:
    veids = "bērnu"
    cena = 150
elif vecums < 65:
    veids = "pieaugušo"
    cena = 300
else:
    veids = "seniora"
    cena = 150

print(f"{vecums} gadi: {veids} biļete,",
      f"{cena} c")
