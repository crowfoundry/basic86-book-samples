# UZDEVUMS: Kabatas kalkulators
# PUNKTI: 20
# GRĀMATA: 38
# MĒRĶIS: Lasi izteiksmes, līdz ievade beidzas. Skaitļiem lieto ciparus `0`–`9`.
# Katru izteiksmi sagriez gabalos, tad izrēķini ar vienu funkciju katram
# likumam: izteiksme (+ -), saskaitāmais (* /), reizinātājs (skaitlis,
# mīnuss, iekavas). Kļūdas paziņo ar pašu savu `RekinKluda`. Veselus
# rezultātus izvadi bez `.0`.
# IEVADE:
# 2 + 3 * 4
# (2 + 3) * 4
# -3 + 10 / 4
# 100 - 7 * (2 + 3) / 5
# 7 / (2 - 2)
# 2 * (3 + 4
# 3 $ 4
# BEIGAS
# SAGAIDĀMS:
# 2 + 3 * 4 = 14
# (2 + 3) * 4 = 20
# -3 + 10 / 4 = -0.5
# 100 - 7 * (2 + 3) / 5 = 93
# 7 / (2 - 2) -> Kļūda: dalīšana ar nulli
# 2 * (3 + 4 -> Kļūda: trūkst )
# 3 $ 4 -> Kļūda: negaidīts '$' 3. vietā
# BEIGAS
# Kabatas kalkulators
class RekinKluda(Exception):
    pass


def gabali(teksts):
    """Skaitļi un zīmes, bez atstarpēm."""
    # TODO: skaitļi no cipariem 0–9, + - * / ( ), izlaid atstarpes
    # un uz visu pārējo izmet RekinKluda.
    return teksts.split()


while True:
    try:
        rindina = input()
    except EOFError:
        break
    # TODO: izrēķini ar izteiksme(), saskaitamais()
    # un reizinatajs(), un noķer RekinKluda.
    print(rindina, "->", gabali(rindina))
