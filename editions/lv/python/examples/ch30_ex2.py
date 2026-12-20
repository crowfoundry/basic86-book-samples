def izveidot_reizinataju(n):
    def reizinat(x):
        return x * n
    return reizinat

divreiz = izveidot_reizinataju(2)
trisreiz = izveidot_reizinataju(3)
print(divreiz(21), trisreiz(5))
