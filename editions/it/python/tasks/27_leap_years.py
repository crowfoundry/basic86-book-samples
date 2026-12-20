# MISSIONE: Anni bisestili
# PUNTI: 15
# LIBRO: 21
# OBIETTIVO: Scrivi e_bisestile(anno): divisibile per 4 ma non per 100, oppure
# divisibile per 400. Stampa tutti gli anni bisestili dal 1984 al 2028
# su una riga, poi quanti sono.
# ATTESO:
# 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
# 12 anni bisestili
# FINE
# Anni bisestili
def e_bisestile(anno):
    # TODO: tutta la regola, non solo metà.
    return anno % 4 == 0


numero = 0
for anno in range(1984, 2029):
    if e_bisestile(anno):
        print(anno, end=" ")
        # TODO: conta anche gli anni bisestili.
print()
print(numero, "anni bisestili")
