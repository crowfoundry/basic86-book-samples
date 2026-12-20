# UZDEVUMS: Cepumu budžets
# PUNKTI: 10
# GRĀMATA: 15
# MĒRĶIS: Opcijai ir 20 cepumu, un dienā viņa apēd 3. Kamēr cepumu pietiek,
# izvadi, cik palicis pēc katras veselas dienas, tad nedēļas nogales
# rindu.
# SAGAIDĀMS:
# 1. diena: palika 17
# 2. diena: palika 14
# 3. diena: palika 11
# 4. diena: palika 8
# 5. diena: palika 5
# 6. diena: palika 2
# 2 paliek nedēļas nogalei
# BEIGAS
# Opcijas cepumi
cepumi = 20
uz_dienu = 3
diena = 0
# TODO: atkārto, kamēr cepumu pietiek.
cepumi = cepumi - uz_dienu
diena = diena + 1
print(f"{diena}. diena: palika {cepumi}")
