# UPPGIFT: Födelsedagstvillingar
# POÄNG: 10
# BOK: 26
# MÅL: Från listan med par (namn, födelsedag): skriv ut de datum som mer än
# en medlem delar, med deras namn, sorterade efter datum; och sedan hur
# många olika månader som finns (med ett mängdbygge på en rad).
# FÖRVÄNTAT:
# 03-14: Pia, Benny
# 11-02: Edgar, Lina, Kris
# Olika månader: 6
# SLUT
# Födelsedagstvillingar
medlemmar = [
    ("Pia", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

for namn, datum in medlemmar:
    print(datum + ":", namn)
# TODO: samla namnen för varje datum i en dict,
# skriv bara ut delade datum, sorterade, och
# räkna sedan de olika månaderna med ett
# mängdbygge på en rad.
