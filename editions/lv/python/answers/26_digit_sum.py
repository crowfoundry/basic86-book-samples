# Skaitļa ciparu summa ar % un //,
# nevis ar tekstu.
def ciparu_summa(n):
    kopsumma = 0
    while n > 0:
        kopsumma += n % 10  # pēdējais cipars
        n = n // 10         # to nomet
    return kopsumma


print("1986:", ciparu_summa(1986))
print("2026:", ciparu_summa(2026))
print("99999:", ciparu_summa(99999))
