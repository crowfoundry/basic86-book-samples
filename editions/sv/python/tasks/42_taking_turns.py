# UPPGIFT: Turas om
# POÄNG: 15
# BOK: 34
# MÅL: Pia ska sticka tre varv, Edgar rita två pixlar och Lina vill säga ”En
# gång till!” fyra gånger. Låt generatorerna turas om och skriv ut vad
# var och en gör. När en generator signalerar StopIteration tar du bort
# den ur kön. Hur många turer tog de tillsammans?
# FÖRVÄNTAT:
# Pia stickar varv 1
# Edgar ritar pixel 1
# Lina säger igen 1
# Pia stickar varv 2
# Edgar ritar pixel 2
# Lina säger igen 2
# Pia stickar varv 3
# Lina säger igen 3
# Lina säger igen 4
# Allt klart efter 9 turer
# SLUT
# Tre jobb turas om
def sticka(varv):
    for v in range(1, varv + 1):
        yield f"Pia stickar varv {v}"


# TODO: rita(pixlar) och igen(ganger), som sticka.

ko = [sticka(3)]
turer = 0
# TODO: ta det första jobbet, ge det en tur med
# next(), och ställ det sist i kön igen, om det
# inte är klart (StopIteration).
print(f"Allt klart efter {turer} turer")
