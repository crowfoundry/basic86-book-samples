balsis = ["āboli", "kliņģeri", "āboli",
          "burkāni", "āboli", "kliņģeri"]
skaits = {}
for uzkoda in balsis:
    skaits[uzkoda] = skaits.get(uzkoda, 0) + 1
print(skaits)
