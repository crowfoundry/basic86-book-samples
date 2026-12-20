# Uzmanīgā kase: par nederīgām rindām paziņo,
# derīgās cenas saskaita.
cenas = []
for nr in range(1, 7):
    rindina = input()
    try:
        cena = int(rindina)
        if cena < 0:
            raise ValueError(
                "cena nevar būt negatīva")
    except ValueError as e:
        print(f"{nr}. rinda: {repr(rindina)}",
              f"nav cena ({e})")
    else:
        cenas.append(cena)

print(f"{len(cenas)} cenas,",
      f"kopā {sum(cenas)} c")
print(f"Dārgākā: {max(cenas)} c")
