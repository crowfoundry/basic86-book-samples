vardi = ["Pija", "Edgars", "Kriss", "Benijs"]
datumi = ["03-14", "11-02", "11-02", "03-14"]
redzeti = set()
for vards, datums in zip(vardi, datumi):
    if datums in redzeti:
        print("Dzimšanas dienas dvīnis:",
              vards, datums)
    redzeti.add(datums)
print(len(redzeti), "dažādas dzimšanas dienas")
