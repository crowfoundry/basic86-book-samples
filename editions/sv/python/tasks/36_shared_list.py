# UPPGIFT: Den delade listan
# POÄNG: 10
# BOK: 28
# MÅL: Edgar kopierade Pias inköpslista och lade till rutpapper, och nu har
# Pias lista det också. Rätta det med en enda ändring så att var och en
# har sin egen lista, och skriv ut om de två namnen pekar på samma
# lista.
# FÖRVÄNTAT:
# Pia: garn, stickor
# Edgar: garn, stickor, rutpapper
# Samma lista? False
# SLUT
# Den delade listan
pias_lista = ["garn", "stickor"]
edgars_lista = pias_lista
edgars_lista.append("rutpapper")

print("Pia:", ", ".join(pias_lista))
print("Edgar:", ", ".join(edgars_lista))
# TODO: skriv ut om båda namnen sitter på samma
# lista.
