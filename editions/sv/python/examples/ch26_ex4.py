namnen = ["Pia", "Edgar", "Kris", "Benny"]
datumen = ["03-14", "11-02", "11-02", "03-14"]
sedda = set()
for namn, datum in zip(namnen, datumen):
    if datum in sedda:
        print("Tvilling:", namn, datum)
    sedda.add(datum)
print(len(sedda), "olika födelsedagar")
