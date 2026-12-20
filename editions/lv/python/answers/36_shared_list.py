# Divi saraksti, nevis divas birkas uz viena.
pijas_saraksts = ["dzija", "adāmadatas"]
# .copy() uztaisa jaunu sarakstu: Edgara paša
edgara_saraksts = pijas_saraksts.copy()
edgara_saraksts.append("rūtiņu papīrs")

print("Pija:", ", ".join(pijas_saraksts))
print("Edgars:", ", ".join(edgara_saraksts))
print("Viens saraksts?",
      edgara_saraksts is pijas_saraksts)
