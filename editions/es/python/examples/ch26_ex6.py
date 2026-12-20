nombres = ["Pía", "Edgar", "Kris", "Benny"]
fechas = ["03-14", "11-02", "11-02", "03-14"]
print([n for n, d in zip(nombres, fechas)
       if [x for x in fechas if x == d][1:]])
