namnen = ["Pia", "Edgar", "Kris", "Benny"]
datumen = ["03-14", "11-02", "11-02", "03-14"]
print([n for n, d in zip(namnen, datumen)
       if [x for x in datumen if x == d][1:]])
