# UZDEVUMS: Apsveikuma kartītes
# PUNKTI: 10
# GRĀMATA: 22
# MĒRĶIS: Uzraksti `kartite(vards, sutitajs="pulciņš", platums=24)`, kas izvada
# kartīti rāmī ar trim rindām vidū. Izsauc to trīs veidos: tikai ar
# vārdu, ar `sutitajs=` un ar `platums=`.
# SAGAIDĀMS:
# +----------------------+
# |     Daudz laimes     |
# |        Līna!         |
# |    sveic pulciņš     |
# +----------------------+
# +----------------------+
# |     Daudz laimes     |
# |       Opcija!        |
# |     sveic Edgars     |
# +----------------------+
# +--------------+
# | Daudz laimes |
# |    Pija!     |
# |sveic pulciņš |
# +--------------+
# BEIGAS
# Apsveikuma kartītes
def kartite(vards):
    # TODO: pieliec sutitajs un platums ar
    # noklusējuma vērtībām un centrē visas trīs rindas.
    print("+----------------------+")
    print("|" + "Daudz laimes" + "|")
    print("|" + vards + "!" + "|")
    print("|" + "sveic pulciņš" + "|")
    print("+----------------------+")


kartite("Līna")
# TODO: kartīte Opcijai no Edgara un kartīte
# Pijai, 16 rakstzīmes plata.
