# UPPGIFT: Livets spel
# POÄNG: 20
# BOK: 40
# MÅL: På ett rutnät med 40 gånger 25 celler (4 gånger 4 pixlar var): börja
# med glidaren, blinkaren och blocket från startkoden. Varje generation:
# en levande cell med 2 eller 3 levande grannar lever, en död cell med
# exakt 3 föds, och allt annat dör eller förblir dött (celler utanför
# rutnätet är döda). Visa generationerna 0 till och med 40 som 41
# bildrutor (gröna celler, vit ram runt skärmen) och skriv ut antalet
# levande celler var tionde generation.
# FÖRVÄNTAT:
# Generation 0: 12 levande
# Generation 10: 12 levande
# Generation 20: 12 levande
# Generation 30: 14 levande
# Generation 40: 7 levande
# SLUT
# Livets spel
import zm801

BREDD = 40
HOJD = 25

rutnat = [[False] * BREDD for y in range(HOJD)]
# en glidare (den kryper nedåt och åt höger),
# en blinkare och ett block
start = [(3, 2), (4, 3), (2, 4), (3, 4),
         (4, 4), (31, 5), (32, 5), (33, 5),
         (7, 13), (8, 13), (7, 14), (8, 14)]
for x, y in start:
    rutnat[y][x] = True


def grannar(rutnat, x, y):
    """Levande celler runt (x, y)."""
    # TODO: räkna de åtta cellerna runt omkring,
    # och hoppa över cellerna utanför rutnätet.
    return 0


def steg(rutnat):
    """Nästa generation, som ett nytt rutnät."""
    # TODO: bygg ett nytt rutnät enligt de tre
    # reglerna.
    return rutnat


zm801.screen()
for generation in range(41):
    if generation > 0:
        rutnat = steg(rutnat)
    # TODO: rita cellerna och ramen, show().
    if generation % 10 == 0:
        levande = sum(rad.count(True) for rad in rutnat)
        print(f"Generation {generation}: {levande} levande")
