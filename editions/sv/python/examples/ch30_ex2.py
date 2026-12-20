def skapa_gangare(n):
    def ganga(x):
        return x * n
    return ganga

dubbla = skapa_gangare(2)
tredubbla = skapa_gangare(3)
print(dubbla(21), tredubbla(5))
