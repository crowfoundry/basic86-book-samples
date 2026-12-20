# Biglietti del museo, dal più giovane in su:
# si prende la prima strada vera.
eta = int(input())

if eta < 7:
    tipo = "gratis"
    prezzo = 0
elif eta < 16:
    tipo = "ragazzi"
    prezzo = 150
elif eta < 65:
    tipo = "adulti"
    prezzo = 300
else:
    tipo = "anziani"
    prezzo = 150

print(f"Età {eta}: {tipo}, {prezzo} cent")
