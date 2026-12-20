# UPPGIFT: Kexbudgeten
# POÄNG: 10
# BOK: 15
# MÅL: Option har 20 kex och äter 3 om dagen. Skriv ut vad som är kvar efter
# varje hel dag så länge det räcker, och sedan raden om helgen.
# FÖRVÄNTAT:
# Dag 1: 17 kvar
# Dag 2: 14 kvar
# Dag 3: 11 kvar
# Dag 4: 8 kvar
# Dag 5: 5 kvar
# Dag 6: 2 kvar
# 2 kvar till helgen
# SLUT
# Options kex
kex = 20
per_dag = 3
dag = 0
# TODO: upprepa så länge kexen räcker.
kex = kex - per_dag
dag = dag + 1
print(f"Dag {dag}: {kex} kvar")
