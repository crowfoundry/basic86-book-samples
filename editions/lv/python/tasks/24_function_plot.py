# UZDEVUMS: Līknes zīmēšana
# PUNKTI: 15
# GRĀMATA: 19
# MĒRĶIS: Uzzīmē baltas asis pa y = 90 un x = 80, tad zaļu līkni y = 90 - (x -
# 80) ** 2 // 80 un oranžu taisni y = 90 - x // 2, katram x vienu
# pikseli. Izvadi, kur uz ekrāna tās satiekas.
# SAGAIDĀMS:
# Tās satiekas punktā (40, 70)
# BEIGAS
# Līkne un taisne
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)
zm801.line(80, 0, 80, 99, 15)
for x in range(160):
    likne = 90 - (x - 80) ** 2 // 80
    zm801.plot(x, likne, 2)
    # TODO: oranžā taisne, un atceries,
    # kur abas satiekas.
print("Tās satiekas punktā (?, ?)")
