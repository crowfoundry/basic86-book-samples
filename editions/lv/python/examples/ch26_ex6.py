vardi = ["Pija", "Edgars", "Kriss", "Benijs"]
datumi = ["03-14", "11-02", "11-02", "03-14"]
print([n for n, d in zip(vardi, datumi)
       if [x for x in datumi if x == d][1:]])
