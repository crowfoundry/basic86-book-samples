# UZDEVUMS: Kopīgais saraksts
# PUNKTI: 10
# GRĀMATA: 28
# MĒRĶIS: Edgars nokopēja Pijas iepirkumu sarakstu un pievienoja rūtiņu papīru,
# un tagad tas ir arī Pijas sarakstā. Salabo to ar vienu izmaiņu, lai
# katram būtu savs saraksts, un izvadi, vai abi nosaukumi norāda uz
# vienu un to pašu sarakstu.
# SAGAIDĀMS:
# Pija: dzija, adāmadatas
# Edgars: dzija, adāmadatas, rūtiņu papīrs
# Viens saraksts? False
# BEIGAS
# Kopīgais saraksts
pijas_saraksts = ["dzija", "adāmadatas"]
edgara_saraksts = pijas_saraksts
edgara_saraksts.append("rūtiņu papīrs")

print("Pija:", ", ".join(pijas_saraksts))
print("Edgars:", ", ".join(edgara_saraksts))
# TODO: izvadi, vai abi nosaukumi ir uz viena saraksta.
