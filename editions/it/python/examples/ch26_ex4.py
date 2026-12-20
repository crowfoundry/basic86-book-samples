nomi = ["Pia", "Edgar", "Kris", "Benny"]
date = ["03-14", "11-02", "11-02", "03-14"]
visti = set()
for nome, data in zip(nomi, date):
    if data in visti:
        print("Gemello:", nome, data)
    visti.add(data)
print(len(visti), "compleanni diversi")
