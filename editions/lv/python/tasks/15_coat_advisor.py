# UZDEVUMS: Mēteļa padomdevējs
# PUNKTI: 10
# GRĀMATA: 14
# MĒRĶIS: Nolasi temperatūru un to, vai līst (jā vai nē). Zem 5: ziemas mētelis;
# zem 13: jaka; citādi T krekls. Ja līst, pieliec „un lietussargs”.
# Izvadi temperatūru, lietus vai sauss, un padomu.
# IEVADE:
# 12
# jā
# BEIGAS
# SAGAIDĀMS:
# 12 grādi, lietus: jaka un lietussargs.
# BEIGAS
# Mēteļa padomdevējs
temperatura = int(input())
lij = input() == "jā"

if temperatura < 5:
    padoms = "ziemas mētelis"
else:
    padoms = "T krekls"
# TODO: jaka zem 13, un lietussargs,
# ja līst.

laiks = "lietus" if lij else "sauss"
print(f"{temperatura} grādi, {laiks}:", padoms + ".")
