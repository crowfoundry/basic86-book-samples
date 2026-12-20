# UZDEVUMS: Filmas taimeris
# PUNKTI: 10
# GRĀMATA: 10
# MĒRĶIS: Pulciņa filma ilgst 7385 sekundes. Ar `divmod` izvadi to stundās,
# minūtēs un sekundēs, tad to pašu trim filmām pēc kārtas.
# SAGAIDĀMS:
# Viena filma: 7385 s
# Tas ir 2 h 3 min 5 s
# Trīs filmas: 22155 s
# Tas ir 6 h 9 min 15 s
# BEIGAS
# Filmas taimeris
filma = 7385
print("Viena filma:", filma, "s")
stundas, atlikums = divmod(filma, 3600)
# TODO: sadali atlikumu minūtēs un sekundēs,
# izvadi rindu, tad visu to pašu trim filmām.
