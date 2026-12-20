def darbs(vards, ko_dara):
    skaits = 0
    while True:
        skaits += 1
        yield f"{vards} {ko_dara} {skaits}"

darbi = [darbs("Pija", "ada rindu"),
         darbs("Edgars", "zīmē pikseli"),
         darbs("Līna", "saka vēlreiz")]
for karta in range(1, 3):
    print("Kārta", karta)
    for darbs in darbi:
        print("  " + next(darbs))
