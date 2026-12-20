# UZDEVUMS: Šaha galdiņš
# PUNKTI: 10
# GRĀMATA: 19
# MĒRĶIS: Uzzīmē šaha galdiņu 8 reiz 8 no 10 pikseļu rūtiņām, sākot pie (40,
# 10): baltas, kur (rinda + kolonna) % 2 == 0, citādi melnas, un apkārt
# oranžu rāmi. Izvadi, cik balto rūtiņu uzzīmēji.
# SAGAIDĀMS:
# Baltās rūtiņas: 32
# BEIGAS
# Šaha galdiņš
import zm801

zm801.screen()
baltas = 0
for rinda in range(8):
    # TODO: cikls kolonnām un balta rūtiņa,
    # kur (rinda + kolonna) % 2 == 0.
    zm801.rect(40, 10 + rinda * 10, 10, 10, 15, fill=True)
zm801.rect(39, 9, 82, 82, 6)
print("Baltās rūtiņas:", baltas)
