vardi = ["Pija", "Edgars", "Kriss", "Benijs"]
datumi = ["03-14", "11-02", "11-02", "03-14"]
for nr, vards in enumerate(vardi, 1):
    print(nr, vards, end="  ")
print()
for vards, datums in zip(vardi, datumi):
    print(f"{vards}:{datums}", end=" ")
