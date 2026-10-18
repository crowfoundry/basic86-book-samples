names = ["Pia", "Edgar", "Kris", "Benny"]
dates = ["03-14", "11-02", "11-02", "03-14"]
print([n for n, d in zip(names, dates)
       if [x for x in dates if x == d][1:]])
