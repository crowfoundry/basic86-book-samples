# UZDEVUMS: Līnas viktorīna
# PUNKTI: 15
# GRĀMATA: 23
# MĒRĶIS: Pajautā Līnai četrus sarakstā esošos piemērus, nolasi viņas atbildes,
# pasaki, vai pareizi vai nepareizi (un kāda ir pareizā atbilde), un
# izvadi punktus.
# IEVADE:
# 7
# 10
# 4
# 12
# BEIGAS
# SAGAIDĀMS:
# 3 + 4 = Pareizi!
# 2 x 5 = Pareizi!
# 10 - 7 = Nepareizi, tas ir 3.
# 6 + 6 = Pareizi!
# Punkti: 3 no 4
# BEIGAS
# Līnas viktorīna
jautajumi = ["3 + 4", "2 x 5", "10 - 7", "6 + 6"]
atbildes = [7, 10, 3, 12]

punkti = 0
minejums = int(input(jautajumi[0] + " = "))
if minejums == atbildes[0]:
    print("Pareizi!")
# TODO: ar ciklu uzdod visus četrus jautājumus,
# pasaki, kas nepareizi, un izvadi punktus.
