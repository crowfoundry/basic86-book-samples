# UZDEVUMS: Ciparu summa
# PUNKTI: 10
# GRĀMATA: 21
# MĒRĶIS: Uzraksti `ciparu_summa(n)`, kas ar `%` un `//` (nevis ar tekstu) atdod
# skaitļa `n` ciparu summu. Izvadi to skaitļiem 1986, 2026 un 99999.
# SAGAIDĀMS:
# 1986: 24
# 2026: 10
# 99999: 45
# BEIGAS
# Skaitļa ciparu summa
def ciparu_summa(n):
    kopsumma = 0
    # TODO: saskaiti visus ciparus, ne tikai pēdējo.
    kopsumma = kopsumma + n % 10
    return kopsumma


print("1986:", ciparu_summa(1986))
print("2026:", ciparu_summa(2026))
print("99999:", ciparu_summa(99999))
