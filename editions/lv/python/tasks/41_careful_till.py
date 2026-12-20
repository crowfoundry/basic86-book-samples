# UZDEVUMS: Uzmanīgā kase
# PUNKTI: 15
# GRĀMATA: 33
# MĒRĶIS: Nolasi sešas cenu rindas. Katru `try` iekšā pārvērt par `int`;
# negatīvām cenām izmet pašu savu `ValueError("cena nevar būt
# negatīva")`. Par nederīgajām rindām paziņo ar iemeslu, saskaiti
# derīgās un izvadi dārgāko.
# IEVADE:
# 85
# 8O
# 120
#
# -30
# 45
# BEIGAS
# SAGAIDĀMS:
# 2. rinda: '8O' nav cena (invalid literal for int() with base 10: '8O')
# 4. rinda: '' nav cena (invalid literal for int() with base 10: '')
# 5. rinda: '-30' nav cena (cena nevar būt negatīva)
# 3 cenas, kopā 250 c
# Dārgākā: 120 c
# BEIGAS
# Uzmanīgā kase
cenas = []
for nr in range(1, 7):
    rindina = input()
    # TODO: noķer ValueError, atraidi negatīvas
    # cenas un paziņo par nederīgām rindām.
    cenas.append(int(rindina))

print(f"{len(cenas)} cenas, kopā {sum(cenas)} c")
print(f"Dārgākā: {max(cenas)} c")
