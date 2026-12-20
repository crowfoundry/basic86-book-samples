namen = ["Pia", "Edgar", "Kris", "Benny"]
daten = ["03-14", "11-02", "11-02", "03-14"]
print([n for n, d in zip(namen, daten)
       if [x for x in daten if x == d][1:]])
