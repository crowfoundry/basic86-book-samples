nomi = ["Pia", "Edgar", "Kris", "Benny"]
date = ["03-14", "11-02", "11-02", "03-14"]
print([n for n, d in zip(nomi, date)
       if [x for x in date if x == d][1:]])
