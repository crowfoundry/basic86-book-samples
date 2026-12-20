# MISSIONE: Gemelli di compleanno
# PUNTI: 10
# LIBRO: 26
# OBIETTIVO: Dalla lista di coppie (nome, compleanno), stampa le date che hanno in
# comune più soci, con i loro nomi, in ordine di data; poi quanti mesi
# diversi compaiono (con una comprehension di insieme).
# ATTESO:
# 03-14: Pia, Benny
# 11-02: Edgar, Lina, Kris
# Mesi diversi: 6
# FINE
# Gemelli di compleanno
membri = [
    ("Pia", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

for nome, data in membri:
    print(data + ":", nome)
# TODO: raccogli i nomi di ogni data in un dict,
# stampa solo le date in comune, in ordine, poi
# conta i mesi diversi con una comprehension di
# insieme.
