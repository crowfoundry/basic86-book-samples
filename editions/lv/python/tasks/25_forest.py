# UZDEVUMS: Mežs
# PUNKTI: 10
# GRĀMATA: 20
# MĒRĶIS: Uzraksti `zimet_koku(x, augstums)`: oranžu stumbru 4 pikseļus platu no
# zemes (y = 90) uz augšu `augstums` pikseļu, un augšā zaļu aizpildītu
# riņķi ar rādiusu 8. Iestādi piecus kokus pie x = 20, 50, 80, 110 un
# 140 ar augstumu 20, 30, 25, 35 un 15, tad izvadi, cik to ir.
# SAGAIDĀMS:
# Iestādīti 5 koki
# BEIGAS
# Edgara mežs
import zm801

zm801.screen()
# viens koks, uzrakstīts ar roku
zm801.rect(18, 70, 4, 20, 6, fill=True)
zm801.circle(20, 70, 8, 2, fill=True)
# TODO: pārvērt koku par zimet_koku(x, augstums)
# un ar to iestādi visus piecus kokus.
print("Iestādīts 1 koks")
