def multiplizierer_bauen(n):
    def multiplizieren(x):
        return x * n
    return multiplizieren

verdoppeln = multiplizierer_bauen(2)
verdreifachen = multiplizierer_bauen(3)
print(verdoppeln(21), verdreifachen(5))
